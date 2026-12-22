# Curated by Paata Ivanisvili
# Extremal ratio |c(0)| / max_{[a,1]} |c| for even cosine sums c(x)=sum b_j cos(l_j x), j<=n.
# For fixed frequencies this is a linear program; frequencies are optimized by gradient ascent.
import sys
import numpy as np
from scipy.optimize import linprog

def solve(lams, xs):
    A = np.cos(np.outer(xs, lams))
    n = len(lams)
    # maximize sum b s.t. |A b| <= 1
    res = linprog(-np.ones(n), A_ub=np.vstack([A, -A]), b_ub=np.ones(2 * len(xs)),
                  bounds=[(None, None)] * n, method="highs")
    if res.status != 0:
        return None
    b = res.x
    marg = res.ineqlin.marginals  # <= 0 for minimization
    m = len(xs)
    nu = -(marg[:m] - marg[m:])
    val = -res.fun
    grad = b * (nu @ (xs[:, None] * np.sin(np.outer(xs, lams))))
    return val, grad, b

def poly_value(n, a):
    return np.cosh(2 * (n - 1) * np.arctanh(a))

def optimize(n, a, lams0, iters=60, grid=400):
    xs = a + (1 - a) * (1 - np.cos(np.pi * np.arange(grid) / (grid - 1))) / 2
    lams = np.array(lams0, float)
    out = solve(lams, xs)
    if out is None:
        return None
    best = (out[0], lams.copy())
    step = 1.0
    val, grad = out[0], out[1]
    for it in range(iters):
        g = grad / (np.linalg.norm(grad) + 1e-300)
        improved = False
        for _ in range(8):
            trial = np.abs(lams + step * g * (1 + np.abs(lams)) * 0.2)
            out = solve(trial, xs)
            if out is not None and out[0] > val * (1 + 1e-9):
                lams, val, grad = trial, out[0], out[1]
                improved = True
                step *= 1.5
                break
            step *= 0.4
        if val > best[0]:
            best = (val, lams.copy())
        if not improved:
            break
    return best

if __name__ == "__main__":
    n = int(sys.argv[1]); a = float(sys.argv[2]); seed = int(sys.argv[3]); starts = int(sys.argv[4])
    rng = np.random.default_rng(seed)
    pv = poly_value(n, a)
    results = []
    for s in range(starts):
        kind = s % 5
        if kind == 0:
            l0 = rng.uniform(0, 3, n)
        elif kind == 1:
            l0 = np.sort(rng.uniform(0, 2 * n, n))
        elif kind == 2:
            l0 = np.arange(n) * rng.uniform(1, 4)
        elif kind == 3:
            l0 = np.concatenate([rng.uniform(0, 1, n // 2), rng.uniform(5, 40) + rng.uniform(0, 2, n - n // 2)])
        else:
            l0 = 1.5 ** np.arange(n) * rng.uniform(0.3, 3)
        r = optimize(n, a, l0)
        if r is not None:
            results.append((r[0], kind, r[1]))
    results.sort(key=lambda t: -t[0])
    print(f"n={n} a={a} poly={pv:.4g} rate_poly={np.log(pv)/n:.4f} 2a={2*a:.4f} 6sqrt(a)={6*a**0.5:.3f}")
    for v, k, l in results[:4]:
        print(f"  val={v:.5g} ratio/poly={v/pv:.4f} rate={np.log(v)/n:.4f} kind={k} lams={np.round(np.sort(l),3)}")
