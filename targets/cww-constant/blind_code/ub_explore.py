"""Float exploration of the LP design: Q(x,t)=phi''(t)+phi''(-t) for phi=T_ext(X(x,.)), and margins."""
import sys
import numpy as np
from numpy.polynomial import chebyshev as Ch
from ub_design import Design, X, Bt
from explore1 import Phi


def sig_derivs(d, x):
    w = 2.0 * d.v(x) - 1.0
    s0 = Ch.chebval(w, d.coef)
    sc = 2.0 / (d.uE - d.us)
    s1 = Ch.chebval(w, Ch.chebder(d.coef)) * sc
    s2 = Ch.chebval(w, Ch.chebder(d.coef, 2)) * sc * sc
    return s0, s1, s2


def Q(d, x, t):
    out = 0.0
    for tt in (t, -t):
        Xv = X(x, tt)
        Xt = (1 + x * tt) / (1 - tt * tt) ** 1.5
        Xtt = (x + 3 * tt + 2 * x * tt * tt) / (1 - tt * tt) ** 2.5
        _, s1, s2 = sig_derivs(d, Xv)
        out = out + s2 * np.exp(-Xv * Xv) * Xt * Xt + s1 * np.exp(-Xv * Xv / 2) * (Xv * Xt * Xt - Xtt)
    return out


def design(deg, xc, kappa, m, rounds=6, kink=0.02, tau0=0.08):
    d = Design(deg=deg, xc=xc, tau0=tau0)
    d.build(m=m, kappa=kappa, kink=kink)
    extra = []
    for r in range(rounds):
        res = d.solve()
        if res.status != 0:
            print("LP failed", res.message); return None
        F, _, (xw, tw, fw) = d.check(nx=900, nt=1800)
        print(f"  round {r}: C={d.C:.6f} worst F(tau>=tau0)={fw:.3e} at x={xw:.4f} t={tw:.4f}", flush=True)
        if fw >= 0.5 * m:
            break
        # add the 300 worst grid points as constraints
        xs_ = np.linspace(d.xc, d.xs, 900)
        ts = np.concatenate([np.linspace(1e-4, 0.999, 1800), 1 - np.geomspace(1e-3, 1e-9, 200)])
        Xg, Tg = np.meshgrid(xs_, ts, indexing="ij")
        Fm = np.where(Tg >= d.tau0, F, np.inf)
        idx = np.argsort(Fm, axis=None)[:300]
        rows, rhs = [], []
        for k in idx:
            i, j = np.unravel_index(k, Fm.shape)
            x, t = Xg[i, j], Tg[i, j]
            row = -d.basis(x)[0].copy(); rC = 0.0; rr = -m
            for y in (X(x, -t), X(x, t)):
                if y < d.xc:
                    rr -= 0.5 * float(Bt(y))
                elif y <= d.xs:
                    row += 0.5 * d.basis(y)[0]
                else:
                    rC += 0.5 * Phi(y)
            rows.append(np.concatenate([row, [rC]])); rhs.append(rr)
        d.A = np.vstack([d.A, np.array(rows)]); d.b = np.concatenate([d.b, rhs])
    return d


if __name__ == "__main__":
    deg = int(sys.argv[1]); xc = float(sys.argv[2]); kappa = float(sys.argv[3]); m = float(sys.argv[4])
    d = design(deg, xc, kappa, m)
    if d is None:
        sys.exit()
    np.save(f"/tmp/ubd_{deg}_{xc}_{kappa}_{m}.npy", np.concatenate([d.coef, [d.C]]))
    xs_ = np.linspace(d.xc, d.xs, 300)
    ts = np.linspace(0, 0.3, 601)
    Qg = np.array([[Q(d, x, t) for t in ts] for x in xs_])
    pos = Qg >= 0
    t0 = np.array([ts[np.argmax(p)] if p.any() else ts[-1] for p in pos])
    print("Q(x,0) range:", Qg[:, 0].min(), Qg[:, 0].max())
    print("tau0(x) (first t with Q>=0): min", t0.min(), "at x=", xs_[np.argmin(t0)])
    for x, tt in list(zip(xs_, t0))[::30]:
        print(f"   x={x:.3f}  tau0={tt:.3f}")
    # margin of F at tau slightly below tau0(x)
    F, _, (xw, tw, fw) = d.check(nx=900, nt=1800)
    print("worst F(tau>=0.08):", fw, xw, tw)
