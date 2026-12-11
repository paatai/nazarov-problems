"""Evidence only: Theorem H7 in the plane with a brute-force M_lambda.
f = sum_k a_k 1_{B_k} with nested, off-centre, axis-parallel boxes B_1 > B_2 > ... (super-level sets are boxes).
M_lambda f(x) = sup over squares S = c + r[-1,1]^2 with |x - c|_inf <= lambda r of the average of f over S,
computed on a grid: for each half-side r, box-filter averages, then a max filter of half-width lambda r.
Check: int_{theta t}^t D(u) du >= (kappa_1/2) t m(t), kappa_1 = lambda(1-theta)/2 - theta, at several levels t."""
import numpy as np
from scipy.ndimage import maximum_filter, uniform_filter

rng = np.random.default_rng(3)


def max_lambda(f, lam, dx, rmax_cells):
    M = f.copy()
    for j in range(1, rmax_cells + 1):
        A = uniform_filter(f, size=2 * j + 1, mode="constant", cval=0.0)
        w = int(np.floor(lam * j))
        Mj = maximum_filter(A, size=2 * w + 1, mode="constant", cval=0.0) if w > 0 else A
        np.maximum(M, Mj, out=M)
    return M


def random_nested_boxes(K):
    boxes = []
    lo, hi = np.array([-1.0, -1.0]), np.array([1.0, 1.0])
    for k in range(K):
        boxes.append((lo.copy(), hi.copy()))
        span = hi - lo
        new_lo = lo + span * rng.uniform(0.0, 0.45, 2)
        new_hi = hi - span * rng.uniform(0.0, 0.45, 2)
        lo, hi = new_lo, new_hi
    return boxes


def main():
    L, N = 3.0, 301
    dx = 2 * L / (N - 1)
    xs = np.linspace(-L, L, N)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    worst = np.inf
    for trial in range(12):
        lam = rng.choice([0.25, 0.5, 0.8])
        theta = lam / 6
        kap = lam * (1 - theta) / 2 - theta
        K = int(rng.integers(1, 5))
        boxes = random_nested_boxes(K)
        a = rng.uniform(0.2, 1.0, K)
        f = np.zeros_like(X)
        for (lo, hi), ak in zip(boxes, a):
            f += ak * ((X > lo[0]) & (X < hi[0]) & (Y > lo[1]) & (Y < hi[1]))
        M = max_lambda(f, lam, dx, rmax_cells=int(2.0 / dx))
        M = np.maximum(M, f)
        levels = np.cumsum(a)
        for tt in np.concatenate([levels - 1e-6, levels * 0.7]):
            if tt <= 0 or tt >= f.max():
                continue
            m_t = np.sum(f > tt) * dx * dx
            if m_t == 0:
                continue
            us = np.linspace(theta * tt, tt, 200)
            D = np.array([np.sum((M > u) & ~(f > u)) * dx * dx for u in us])
            lhs = np.trapezoid(D, us)
            rhs = kap / 2 * tt * m_t
            worst = min(worst, lhs / rhs)
            print(f"trial {trial:2d} lam={lam:.2f} K={K} t={tt:.3f}: int D = {lhs:.4f}, (kappa1/2) t m(t) = {rhs:.4f}, "
                  f"ratio = {lhs / rhs:.2f}", flush=True)
    print(f"minimum ratio = {worst:.2f} (Theorem H7 claims >= 1)")


if __name__ == "__main__":
    main()
