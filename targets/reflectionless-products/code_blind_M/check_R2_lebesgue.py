"""R2(a) for nu = m_1 (k-reflectionless, X = W identically): I(T) >= I(id) for random T in the rearrangement
class with jumps, flat pieces and a singular (Cantor-like) part. Midpoint rule on an N x N grid; V tabulated on [0,1]
from Hurwitz zeta and interpolated. Evidence only."""
import numpy as np
from mpmath import zeta

rng = np.random.default_rng(7)


def V_table(b, n=20001):
    z = np.linspace(0, 1, n)
    vals = np.empty(n)
    for i, t in enumerate(z):
        if t == 0.0 or t == 1.0:
            vals[i] = float(-2 * zeta(b - 1, 1) / (1 - b))
        else:
            vals[i] = float(-(zeta(b - 1, t) + zeta(b - 1, 1 - t)) / (1 - b))
    return z, vals


def cantor(x, depth=12):
    # Cantor function on [0,1)
    out = np.zeros_like(x); scale = 0.5; y = x.copy(); done = np.zeros_like(x, bool)
    for _ in range(depth):
        y3 = 3 * y
        d = np.floor(y3)
        mid = (d == 1) & ~done
        out[mid] += scale
        done |= mid
        out[~done & (d == 2)] += scale
        y = y3 - d
        scale /= 2
    return out


def random_T(x):
    k = rng.integers(1, 5)
    jumps = np.sort(rng.random(k)); sizes = rng.dirichlet(np.ones(k + 2))
    jsz, lin, can = sizes[:k], sizes[k], sizes[k + 1]
    T = lin * x + can * cantor(x)
    for p, s in zip(jumps, jsz):
        T += s * (x > p)
    return T  # nondecreasing on [0,1), total increase 1 per period (T(x+1)=T(x)+1)


def energy(Tx, z, Vt):
    D = (Tx[:, None] - Tx[None, :]) % 1.0
    return 0.5 * np.interp(D, z, Vt).mean()


if __name__ == "__main__":
    N = 1200
    x = (np.arange(N) + 0.5) / N
    for b in (0.3, 0.6, 0.9):
        z, Vt = V_table(b)
        Iid = energy(x, z, Vt)
        diffs = [energy(random_T(x), z, Vt) - Iid for _ in range(40)]
        print(f"beta={b}: I(id)={Iid:.6f}  min over 40 random T of I(T)-I(id) = {min(diffs):.3e} (should be >= 0)")
