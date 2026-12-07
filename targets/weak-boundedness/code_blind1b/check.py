"""Numerical sanity checks (evidence only) for blind_reconstruction_1b.md.

E1: antisymmetric kernel K_k = w_k(x-y)(cos_k x1 - cos_k y1); S: symmetric kernel with '+'.
Two/three horizontal lines at heights +-h etc., densities as in the reconstruction (overall factors 1/4, c dropped
where noted).
"""
import numpy as np
from scipy.signal import fftconvolve
from scipy.integrate import quad

M = 4


def g(x):
    x = np.asarray(x, dtype=float)
    out = np.zeros_like(x)
    pos = x > 0
    out[pos] = np.exp(-1.0 / x[pos])
    return out


def chi(r):
    r = np.asarray(r, dtype=float)
    a, b = g(1.0 - r), g(r - 0.5)
    out = np.where(r <= 0.5, 1.0, 0.0)
    mid = (r > 0.5) & (r < 1.0)
    out = np.where(mid, a / np.where(mid, a + b, 1.0), out)
    return out


def coef(k, d, plus):
    b = M**k * d
    f = lambda v: chi(np.sqrt(v * v + b * b)) * ((1 + np.cos(2 * np.pi * v)) if plus else (1 - np.cos(2 * np.pi * v)))
    return quad(lambda v: float(f(v)), -1, 1, limit=200, points=[-0.5, 0.5])[0]


def check_identity():
    rng = np.random.default_rng(0)
    worst = 0.0
    for plus in (False, True):
        for k in (1, 2, 3):
            for h in (1e-3, 1e-2):
                s = rng.uniform(0.3, 0.7)
                sg = 1.0 if plus else -1.0
                f = lambda t: float(M**k * chi(M**k * np.sqrt((s - t) ** 2 + 4 * h * h))
                                    * (np.cos(2 * np.pi * M**k * s) + sg * np.cos(2 * np.pi * M**k * t)))
                lhs = quad(f, s - M**-k, s + M**-k, limit=400)[0]
                rhs = coef(k, 2 * h, plus) * np.cos(2 * np.pi * M**k * s)
                worst = max(worst, abs(lhs - rhs))
    print("identity check, max |lhs-rhs| =", worst)


def line_potential(dens, grid, dx, k, d, weight_cos):
    """int dens(t) w_k(sqrt((s-t)^2+d^2)) [cos_k(t) if weight_cos] dt, evaluated on grid (dens on same grid)."""
    L = M**-k
    u = np.arange(-int(L / dx) - 1, int(L / dx) + 2) * dx
    prof = M**k * chi(M**k * np.sqrt(u * u + d * d))
    src = dens * (np.cos(2 * np.pi * M**k * grid) if weight_cos else 1.0)
    return fftconvolve(src, prof, mode="same") * dx


def e1(n, N):
    h = M**-n / 4
    x = (np.arange(N) + 0.5) / N
    dx = 1.0 / N
    a = np.array([coef(k, 2 * h, False) for k in range(1, n + 1)])
    S = sum(a[k - 1] * np.cos(2 * np.pi * M**k * x) for k in range(1, n + 1))
    G = (S > 0).astype(float)
    one = np.ones_like(x)
    A = np.zeros_like(x)  # A(s) = int_0^1 k_x(s,t) dt
    for k in range(1, n + 1):
        A += np.cos(2 * np.pi * M**k * x) * line_potential(one, x, dx, k, 2 * h, False)
        A -= line_potential(one, x, dx, k, 2 * h, True)
    J16 = np.sum(G * A) * dx  # = 16 J_n
    Spos = np.sum(np.maximum(S, 0)) * dx
    sig2 = np.sum(a * a) / 2
    m2, m4 = np.mean(S**2), np.mean(S**4)
    print(f"E1 n={n}: 16J={J16:.4f}  int S_+={Spos:.4f}  int|E|={np.sum(np.abs(A - S))*dx:.4f}  "
          f"sigma/(2sqrt3)={np.sqrt(sig2)/(2*np.sqrt(3)):.4f}  m2={m2:.4f} sig2={sig2:.4f}  m4/(3sig^4)={m4/(3*sig2**2):.4f}")


def s_case(n, N, aa=2.0):
    """Symmetric case on one piece; densities c=1 (overall c^2 factors dropped). Lines at -h, h, 3h."""
    h = M**-n / 4
    lo, hi = (1 - aa) / 2 - 0.3, (1 + aa) / 2 + 0.3
    x = lo + (np.arange(N) + 0.5) * (hi - lo) / N
    dx = (hi - lo) / N
    beta = np.array([coef(k, 2 * h, True) for k in range(1, n + 1)])
    S = sum(beta[k - 1] * np.cos(2 * np.pi * M**k * x) for k in range(1, n + 1))
    G = (S > 0).astype(float)
    I = ((x >= 0) & (x <= 1)).astype(float)
    Ia = ((x >= (1 - aa) / 2) & (x <= (1 + aa) / 2)).astype(float)
    heights = {1: -h, 2: h, 3: 3 * h}

    def pair(d1, i, d2, j):
        """<K nu1, nu2>, nu1 = d1 on line i, nu2 = d2 on line j (untruncated)."""
        d = abs(heights[i] - heights[j])
        tot = 0.0
        for k in range(1, n + 1):
            ck = np.cos(2 * np.pi * M**k * x)
            P = line_potential(d1, x, dx, k, d, False)   # int d1(t) w dt
            Pc = line_potential(d1, x, dx, k, d, True)   # int d1(t) w cos_k(t) dt
            tot += np.sum(d2 * (ck * P + Pc)) * dx
        return tot

    f = G
    one = np.ones_like(x)
    self12 = pair(I, 1, I, 1) + 2 * pair(I, 1, f * I, 2) + pair(f * I, 2, f * I, 2)
    self3 = pair((one - f) * I, 3, (one - f) * I, 3)
    Spos = np.sum(np.maximum(S, 0) * I) * dx
    w2 = (pair(I, 1, Ia, 1) + pair(I, 1, f * Ia, 2) + pair(I, 1, (one - f) * Ia, 3)
          + pair(f * I, 2, Ia, 1) + pair(f * I, 2, f * Ia, 2) + pair(f * I, 2, (one - f) * Ia, 3))
    selfL1 = pair(I, 1, I, 1)
    print(f"S n={n}: self12={self12:.4f} self3={self3:.4f} diff={self12-self3:.4f} 4*intS+={4*Spos:.4f} "
          f"W2pair={w2:.4f} 2*intS+={2*Spos:.4f} self(const line)={selfL1:.4f}")


if __name__ == "__main__":
    check_identity()
    for n in (3, 4, 5):
        e1(n, 2**17 if n < 5 else 2**19)
    for n in (3, 4):
        s_case(n, 2**17)
