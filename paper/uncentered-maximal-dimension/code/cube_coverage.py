"""Coverage function rho_U of the average of maximal centred cubes, U = (0,1)^n, K = [-1,1]^n.

Coarea formula (delta = l_inf distance to the complement, |grad delta| = 1 a.e., {delta = r} = boundary of [r,1-r]^n):

  rho(y) = int_0^{1/2} (2r)^{-n} sum_i [1(y_i <= 2r) + 1(1-y_i <= 2r)] prod_{j != i} L_j(r) dr,
  L_j(r) = |[r, 1-r] cap [y_j - r, y_j + r]|.

The integrand is smooth between the breakpoints {y_j/2, (1-y_j)/2}; Gauss-Legendre in log r on each piece.
Evidence only. Prints: check at the centre (= kappa_n), check n=1 against 1/2 log(1/(y(1-y))), and Monte Carlo
statistics of rho over uniform y in U: E[rho] (should be 1 = |U|), E[rho^2], E[(rho - L)_+], max.
"""
import sys
import time
import numpy as np

GL_X, GL_W = np.polynomial.legendre.leggauss(24)


def kappa(n):
    from scipy.integrate import quad
    return quad(lambda u: n * u ** (n - 1) / (1 + u), 0, 1)[0]


def rho_cube(y):
    y = np.asarray(y, dtype=float)
    n = y.size
    lo = 0.5 * min(np.min(y), np.min(1 - y))  # below delta(y)/2 the integrand vanishes
    bps = np.concatenate([y / 2, (1 - y) / 2, [lo, 0.5]])
    bps = np.unique(bps[(bps >= lo) & (bps <= 0.5)])
    total = 0.0
    for a, b in zip(bps[:-1], bps[1:]):
        if b - a < 1e-15:
            continue
        la, lb = np.log(a), np.log(b)
        u = 0.5 * (lb - la) * GL_X + 0.5 * (lb + la)
        r = np.exp(u)                      # nodes
        w = 0.5 * (lb - la) * GL_W * r     # dr = r du
        R = r[:, None]
        L = np.minimum(1 - R, y[None, :] + R) - np.maximum(R, y[None, :] - R)
        L = np.clip(L, 0.0, None) / (2 * R)          # ratios in [0,1]
        ind = (y[None, :] <= 2 * R).astype(float) + ((1 - y)[None, :] <= 2 * R).astype(float)
        logL = np.log(np.maximum(L, 1e-300))
        S = logL.sum(axis=1, keepdims=True)
        prod_except = np.exp(S - logL) * (L > 0)    # prod_{j != i} L_j/(2r)
        # if some L_j = 0 exactly, prod_except is 0 except possibly for that i; handle by direct product
        zero = (L <= 0)
        if zero.any():
            for k in np.where(zero.any(axis=1))[0]:
                for i in range(n):
                    prod_except[k, i] = np.prod(np.delete(L[k], i))
        integrand = (ind * prod_except).sum(axis=1) / (2 * r)
        total += np.sum(w * integrand)
    return total


def main():
    rng = np.random.default_rng(12345)
    print("check centre = kappa_n:")
    for n in [1, 2, 3, 5, 10, 20, 40]:
        print(f"  n={n:3d} rho(centre)={rho_cube(np.full(n, 0.5)):.10f} kappa_n={kappa(n):.10f}")
    print("check n=1 vs 1/2 log(1/(y(1-y))):")
    for yy in [0.01, 0.1, 0.3, 0.5]:
        print(f"  y={yy}: {rho_cube(np.array([yy])):.10f} vs {0.5*np.log(1/(yy*(1-yy))):.10f}")
    print("Monte Carlo over uniform y in (0,1)^n")
    print(" n      N    E[rho]  s.e.    E[rho^2]  E[(rho-2)+]  E[(rho-3)+]  E[(rho-5)+]  max rho")
    sizes = {1: 40000, 2: 40000, 3: 30000, 5: 20000, 10: 10000, 20: 6000, 40: 3000}
    for n, N in sizes.items():
        t0 = time.time()
        vals = np.array([rho_cube(rng.random(n)) for _ in range(N)])
        m, se = vals.mean(), vals.std() / np.sqrt(N)
        print(f"{n:3d} {N:6d}  {m:.4f}  {se:.4f}  {np.mean(vals**2):.4f}    {np.mean(np.clip(vals-2,0,None)):.5f}      "
              f"{np.mean(np.clip(vals-3,0,None)):.5f}      {np.mean(np.clip(vals-5,0,None)):.6f}    {vals.max():.3f}"
              f"   ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
