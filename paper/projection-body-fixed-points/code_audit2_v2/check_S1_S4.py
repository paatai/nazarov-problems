"""Re-solve S1-S4 with my_scalar_solver (first-kind Chebyshev collocation, Gauss-Legendre in the angle) and
recompute the quantities of Table 2 of the paper, in particular the unchecked S4 values.

Start: the stored solution (blind reconstruction, Chebyshev-Lobatto values) TRUNCATED to a low Chebyshev degree D,
i.e. a start with a large error; then Newton at increasing N with interpolation between levels.
Usage: python3 check_S1_S4.py   (reads ../code/*.npy, writes check_S1_S4.json and prints a summary)
"""
import json
import os
import sys
import time

import numpy as np
from numpy.polynomial import chebyshev as C

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from my_scalar_solver import Ops, cheb_coeffs, psi_eval, WU_eval, integral01, zeros01, interp_to, nodes  # noqa

CODE = os.path.join(HERE, "..", "code")
STORED = {"S1": ("r8_search_N32_seed0_sol2_N256.npy", 30, [96, 128, 160, 192]),
          "S2": ("r8_search_N32_seed0_sol3_N256.npy", 20, [64, 96, 128, 160]),
          "S3": ("r8_search_N32_seed0_sol1_N256.npy", 40, [128, 160, 192, 256]),
          "S4": ("r8_search_osc_N96_seed22_sol1_N320.npy", 70, [160, 192, 256, 320, 384])}


def stored_series(fn):
    p = np.load(os.path.join(CODE, fn))
    N = len(p) - 1
    t = (1 - np.cos(np.arange(N + 1) * np.pi / N)) / 2
    return C.chebfit(2 * t - 1, p, N)


def features(c, label):
    tt = np.linspace(0, 1, 200001)
    v = psi_eval(c, tt)
    i = int(np.argmin(v))
    # refine the minimum by a local parabola on the fine grid
    lo, hi = max(i - 2000, 0), min(i + 2000, len(tt) - 1)
    t2 = np.linspace(tt[lo], tt[hi], 400001)
    v2 = psi_eval(c, t2)
    j = int(np.argmin(v2))
    s = np.linspace(0, 1, 20001)
    W, U = WU_eval(c, s)
    W2, U2 = WU_eval(c, s, M=1200)
    resE = np.abs(psi_eval(c, 1 - s) - U * W)
    # (E'):  s W(s)^2 = int_{1-s}^1 psi
    ci = C.chebint(c, lbnd=-1)                       # antiderivative in x = 2t-1, zero at x=-1 (t=0)
    Psi = lambda t: 0.5 * C.chebval(2 * np.asarray(t) - 1, ci)
    resEp = np.abs(s * W ** 2 - (Psi(1.0) - Psi(1 - s)))
    sgnU = np.where(np.diff(np.sign(U)) != 0)[0]
    sgnW = np.where(np.diff(np.sign(W)) != 0)[0]
    mx = float(np.max(np.abs(v)))
    return {
        "label": label, "degree": len(c) - 1,
        "psi0": float(psi_eval(c, 0.0)), "psi1": float(psi_eval(c, 1.0)),
        "psi1_minus_psi0sq_rel": float((psi_eval(c, 1.0) - psi_eval(c, 0.0) ** 2) / psi_eval(c, 0.0) ** 2),
        "integral": integral01(c),
        "zeros": [float(z) for z in zeros01(c)],
        "min_psi": float(v2[j]), "argmin": float(t2[j]),
        "max_abs_psi": mx,
        "W_min": float(W.min()), "W_max": float(W.max()), "W_sign_changes_at_s": [float(s[k]) for k in sgnW],
        "U_sign_changes_at_s": [float(s[k]) for k in sgnU],
        "one_minus_U_sign_changes": [float(1 - s[k]) for k in sgnU],
        "max_res_E_20001": float(resE.max()), "max_res_E_rel": float(resE.max() / mx ** 2),
        "max_res_Eprime_20001": float(resEp.max()),
        "quadrature_check_W_M600_vs_M1200": float(np.max(np.abs(W - W2))),
        "cheb_tail": float(np.max(np.abs(c[-max(3, len(c) // 10):]))),
    }


def solve(label):
    fn, D, Ns = STORED[label]
    cs = stored_series(fn)
    c0 = cs[:D + 1]                                   # truncated start
    out = {"start_degree": D, "levels": []}
    t, _ = nodes(Ns[0])
    p = psi_eval(c0, t)
    t0 = time.time()
    start_err = float(np.max(np.abs(psi_eval(c0, np.linspace(0, 1, 5001)) - psi_eval(cs, np.linspace(0, 1, 5001)))))
    out["start_max_error_vs_stored"] = start_err
    prev = None
    for k, N in enumerate(Ns):
        if k > 0:
            p = interp_to(p, N)
        ops = Ops(N)
        p, ok, it, hist = ops.newton(p)
        c = cheb_coeffs(p)
        rec = {"N": N, "converged": bool(ok), "iterations": it, "final_max_F": float(hist[-1]),
               "psi0": float(psi_eval(c, 0.0)), "tail": float(np.max(np.abs(c[-max(3, N // 10):]))),
               "sigma_min_J": float(np.linalg.svd(ops.J(p), compute_uv=False)[-1])}
        if prev is not None:
            rec["psi0_change"] = rec["psi0"] - prev
        prev = rec["psi0"]
        out["levels"].append(rec)
        print(label, rec, flush=True)
    out["time_s"] = time.time() - t0
    out["features"] = features(c, label)
    # agreement with the stored (blind) solution
    tt = np.linspace(0, 1, 5001)
    out["max_diff_vs_stored_rel"] = float(np.max(np.abs(psi_eval(c, tt) - psi_eval(cs, tt))) /
                                          np.max(np.abs(psi_eval(cs, tt))))
    np.save(os.path.join(HERE, f"my_{label}_cheb.npy"), c)
    return out


if __name__ == "__main__":
    labels = sys.argv[1:] or ["S1", "S2", "S3", "S4"]
    res = {}
    for lab in labels:
        res[lab] = solve(lab)
        print(json.dumps(res[lab]["features"], indent=1), flush=True)
    path = os.path.join(HERE, "check_S1_S4.json" if len(labels) == 4 else f"check_{'_'.join(labels)}.json")
    with open(path, "w") as f:
        json.dump(res, f, indent=1)
