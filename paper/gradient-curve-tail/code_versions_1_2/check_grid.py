"""Grid check of the cone radius in sim_flow.py (Section 7 of the paper; not used in any proof).

sim_flow.py decides the cone condition C(a, rho) of (4.1) on a staggered polar grid of
8 radii x 48 angles, with 192 points for the winding number.  This script regenerates the
first Palm samples of sim_flow.py (same seeds), decides C(0, 2^-j) again on a staggered grid
of 32 radii x 256 angles with 1024 points for the winding number, and compares the two cone
radii and the depths computed from them.  The finer test is still a grid test.

Run as:  python3 check_grid.py 1000000 > check_grid.txt   (about 6 minutes on 8 threads)
"""
import math
import sys
import time

sys.dont_write_bytecode = True

import numba as nb  # noqa: E402
import numpy as np  # noqa: E402

from sim_flow import TWO_PI, U_on_circle, coefficients, feval, rho_dep  # noqa: E402

NR, NTH, NW = 32, 256, 1024


@nb.njit(cache=False)
def cone_fine(c, a, rho):
    for i in range(1, NR + 1):
        r = rho * i / NR
        off = 0.5 * (i % 2)
        for j in range(NTH):
            th = TWO_PI * (j + off) / NTH
            d = r * complex(math.cos(th), math.sin(th))
            z = a + d
            f, fp = feval(c, z)
            if f == 0:
                return False
            G = (fp / f).conjugate() - z
            ip = (G * d.conjugate()).real
            if not (ip > 0.0 and ip >= 0.5 * abs(G) * abs(d)):
                return False
    tot = 0.0
    prev, _ = feval(c, a + rho)
    for j in range(1, NW + 1):
        th = TWO_PI * j / NW
        f, _ = feval(c, a + rho * complex(math.cos(th), math.sin(th)))
        if f == 0:
            return False
        tot += math.atan2((f / prev).imag, (f / prev).real)
        prev = f
    return abs(tot - TWO_PI) < 1.0


@nb.njit(cache=False)
def min_U(c, a, rho):
    m = 128
    best = 1e300
    jb = 0
    for j in range(m):
        u = U_on_circle(c, a, rho, TWO_PI * j / m)
        if u < best:
            best = u
            jb = j
    lo = TWO_PI * (jb - 1) / m
    hi = TWO_PI * (jb + 1) / m
    gr = 0.5 * (math.sqrt(5.0) - 1.0)
    x1 = hi - gr * (hi - lo)
    x2 = lo + gr * (hi - lo)
    f1 = U_on_circle(c, a, rho, x1)
    f2 = U_on_circle(c, a, rho, x2)
    for _ in range(50):
        if f1 < f2:
            hi = x2; x2 = x1; f2 = f1
            x1 = hi - gr * (hi - lo)
            f1 = U_on_circle(c, a, rho, x1)
        else:
            lo = x1; x1 = x2; f1 = f2
            x2 = lo + gr * (hi - lo)
            f2 = U_on_circle(c, a, rho, x2)
    return min(best, f1, f2)


@nb.njit(parallel=True, cache=False)
def run_batch(C, out):
    for i in nb.prange(C.shape[0]):
        c = C[i]
        r1, d1 = rho_dep(c, 0j)
        r2 = 0.0
        for j in range(1, 40):
            r = 0.5 ** j
            if cone_fine(c, 0j, r):
                r2 = r
                break
        out[i, 0] = r1
        out[i, 1] = d1
        out[i, 2] = r2
        out[i, 3] = -min_U(c, 0j, r2) if r2 > 0.0 else np.nan


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200_000
    batch = 20_000
    t0 = time.time()
    rows = []
    for b in range(0, n, batch):
        m = min(batch, n - b)
        C = coefficients(np.random.default_rng(90_000 + b // batch), m, True)
        out = np.empty((m, 4))
        run_batch(C, out)
        rows.append(out)
    P = np.vstack(rows)
    r1, d1, r2, d2 = P.T
    print("check_grid.py: cone radius of the Palm model, 8 x 48 grid (sim_flow.py) "
          f"vs {NR} x {NTH} grid")
    print(f"Palm samples {n} (the first {n} Palm samples of sim_flow.py); "
          f"numba threads {nb.get_num_threads()}; time {time.time() - t0:.0f} s")
    print(f"rho = 1/2: 8 x 48 grid {np.mean(r1 == 0.5):.4f},  {NR} x {NTH} grid {np.mean(r2 == 0.5):.4f}")
    big, small = r1 > r2, r1 < r2
    print(f"coarse radius larger than fine radius: {int(big.sum())} samples "
          f"({100 * big.mean():.3f}%), max ratio {np.max(r1[big] / r2[big]) if big.any() else 1:.0f}")
    print(f"coarse radius smaller than fine radius: {int(small.sum())} samples ({100 * small.mean():.3f}%)")
    if big.any():
        print(f"mean Dep(coarse) - Dep(fine) where the coarse radius is larger: "
              f"{np.mean(d1[big] - d2[big]):+.3f}")
    print(" K     P(Dep>K), 8 x 48   P(Dep>K), fine")
    for K in range(0, 8):
        print(f" {K:<4}  {np.mean(d1 > K):.4e}         {np.mean(d2 > K):.4e}")


if __name__ == "__main__":
    main()
