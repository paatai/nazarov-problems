"""Design (LP, floats) + freeze into ub_design.json.  Float64 values are later read as exact dyadics.

LP: minimise C subject to sampled constraints (see ub_design.Design.build) plus
    Q(x,t) <= -QMIN on the small-tau strip [xc-1e-4, xs+1e-3] x [0, TAU0]
(Q is linear in the Chebyshev coefficients), with constraint generation on a fine (x,tau) grid.
"""
import json
import sys
import numpy as np
from ub_design import Design, X, Bt
from explore1 import Phi

MARGIN = float(sys.argv[1]) if len(sys.argv) > 1 else 3e-5
DEG = int(sys.argv[2]) if len(sys.argv) > 2 else 10
XC = float(sys.argv[3]) if len(sys.argv) > 3 else 1.02
KAPPA = float(sys.argv[4]) if len(sys.argv) > 4 else 0.1
OUT = sys.argv[5] if len(sys.argv) > 5 else "ub_design.json"
QMIN = float(sys.argv[6]) if len(sys.argv) > 6 else 0.002
TAU0 = 0.085


def q_row(d, x, t):
    row = np.zeros(d.deg + 1)
    for r in (t, -t):
        Xs = X(x, r)
        Xr = (1 + x * r) / (1 - r * r) ** 1.5
        Xrr = (x + 3 * r + 2 * x * r * r) / (1 - r * r) ** 2.5
        row += d.basis(Xs, 2)[0] * np.exp(-Xs * Xs) * Xr * Xr
        row += d.basis(Xs, 1)[0] * np.exp(-Xs * Xs / 2) * (Xs * Xr * Xr - Xrr)
    return row


def bell_row(d, x, t, m):
    row = -d.basis(x)[0].copy(); rC = 0.0; rr = -m
    for y in (X(x, -t), X(x, t)):
        if y < d.xc:
            rr -= 0.5 * float(Bt(y))
        elif y <= d.xs:
            row += 0.5 * d.basis(y)[0]
        else:
            rC += 0.5 * Phi(y)
    return np.concatenate([row, [rC]]), rr


def main():
    d = Design(deg=DEG, xc=XC, tau0=0.08)
    d.build(m=MARGIN, kappa=KAPPA, kink=0.02)
    rows, rhs = [], []
    for x in np.linspace(XC - 1e-4, d.xs + 1e-3, 140):
        for t in np.linspace(0.0, TAU0, 18):
            rows.append(np.concatenate([q_row(d, x, t), [0.0]])); rhs.append(-QMIN)
    d.A = np.vstack([d.A, np.array(rows)]); d.b = np.concatenate([d.b, rhs])
    xs_ = np.linspace(d.xc, d.xs, 900)
    ts = np.concatenate([np.linspace(1e-4, 0.999, 1800), 1 - np.geomspace(1e-3, 1e-9, 200)])
    Xg, Tg = np.meshgrid(xs_, ts, indexing="ij")
    for r in range(10):
        res = d.solve()
        assert res.status == 0, res.message
        F, _, (xw, tw, fw) = d.check(nx=900, nt=1800)
        print(f"  round {r}: C={d.C:.7f} worst F(tau>=0.08)={fw:.3e} at x={xw:.4f} t={tw:.4f}", flush=True)
        if fw >= 0.6 * MARGIN:
            break
        Fm = np.where(Tg >= d.tau0, F, np.inf)
        new = [bell_row(d, Xg.flat[k], Tg.flat[k], MARGIN) for k in np.argsort(Fm, axis=None)[:400]]
        d.A = np.vstack([d.A, np.array([a for a, _ in new])]); d.b = np.concatenate([d.b, [b for _, b in new]])
    out = {"deg": DEG, "xc": d.xc, "xE": d.xE, "xs": d.xs, "kappa": KAPPA, "margin": MARGIN,
           "tau0": TAU0, "qmin": QMIN, "US": float(d.us), "UE": float(d.uE),
           "coef": [float(c) for c in d.coef], "C": float(d.C)}
    json.dump(out, open(OUT, "w"), indent=1)
    print("frozen: C =", repr(float(d.C)))


if __name__ == "__main__":
    main()
