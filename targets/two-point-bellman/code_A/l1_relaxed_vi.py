"""Exploratory value iteration for the relaxed two-point game with obstacle |x| - Lam*y (constructor A, two-point-bellman).

G(x,y) = least supersolution of (29) above |x| - Lam y; 1-homogeneous, so G(x,y) = y u(x/y), u even, and
  u(r) = max( |r| - Lam,  sup_{a,b} 1/2 [ rho_+ u((r+a)/rho_+) + rho_- u((r-a)/rho_-) ] ),  rho_+- = sqrt(a^2+(1+-b)^2).
From (0,0) the first move reaches ratio a/sqrt(a^2+b^2) in [0,1], so G(0,0) > 0 (i.e. no two-point certificate of
c (E|f| - |E f|) <= E|grad f| with c = 1/Lam) iff sup_{[0,1]} u > 0.  b = 0 only: dyadic game.
Linear interpolation on a grid (over-estimates a convex u), so this is exploration, not a certificate.
Usage: python3 l1_relaxed_vi.py  (single core)
"""
import numpy as np

R, H = 3.0, 0.01
grid = np.arange(0, R + H / 2, H)


def make_interp(u, Lam):
    def ev(t):
        t = np.abs(t)
        out = np.interp(t, grid, u)
        far = t > R
        out[far] = t[far] - Lam
        return out
    return ev


def run(Lam, relaxed=True, iters=3000, amax=3.0, na=61, nb=61):
    A = np.linspace(1e-3, amax, na)
    Bv = np.linspace(-3, 3, nb) if relaxed else np.array([0.0])
    AA, BB = np.meshgrid(A, Bv, indexing="ij")
    AA, BB = AA.ravel(), BB.ravel()
    rp = np.sqrt(AA ** 2 + (1 + BB) ** 2)
    rm = np.sqrt(AA ** 2 + (1 - BB) ** 2)
    rm = np.maximum(rm, 1e-12)
    u = np.abs(grid) - Lam
    obst = u.copy()
    r = grid[:, None]
    tp = (r + AA[None, :]) / rp[None, :]
    tm = (r - AA[None, :]) / rm[None, :]
    for it in range(iters):
        ev = make_interp(u, Lam)
        cont = 0.5 * (rp[None, :] * ev(tp.ravel()).reshape(tp.shape) + rm[None, :] * ev(tm.ravel()).reshape(tm.shape))
        new = np.maximum(obst, cont.max(axis=1))
        if np.max(new[grid <= 1]) > 1e-9:
            return True, it, np.max(new[grid <= 1])
        if np.max(np.abs(new - u)) < 1e-12:
            return False, it, np.max(new[grid <= 1])
        u = new
    return False, iters, np.max(u[grid <= 1])


def threshold(relaxed, lo=1.0, hi=2.0, steps=14):
    # returns approx sup ratio E|f|/E|G|: positive value at Lam < threshold
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        pos, it, val = run(mid, relaxed)
        print(f"  relaxed={relaxed} Lam={mid:.5f}: positive={pos} (iter {it}, max_[0,1] u = {val:.3e})", flush=True)
        if pos:
            lo = mid
        else:
            hi = mid
    return lo, hi


if __name__ == "__main__":
    for relaxed in [False, True]:
        lo, hi = threshold(relaxed)
        print(f"relaxed={relaxed}: threshold Lam* in [{lo:.5f}, {hi:.5f}]  ->  two-point barrier c <= {1/lo:.5f}", flush=True)
