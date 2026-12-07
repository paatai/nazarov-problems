"""Numerical sanity checks (evidence only) for blind reconstruction A.

Run:  python3 checks.py [section ...]   sections: dirichlet coset dilate avoid cone example
Single-threaded.  Output is printed; a copy of the last run is kept in results.txt.
"""
import math
import sys

import numpy as np

from wnorm import set_norm_1d, set_norm_2d, wiener_norm_2d

rng = np.random.default_rng(20261207)


def dirichlet_lebesgue(N, nodes=12):
    """int_0^1 |sin(pi N t)/sin(pi t)| dt by Gauss-Legendre on each [k/N,(k+1)/N] (integrand smooth there)."""
    x, w = np.polynomial.legendre.leggauss(nodes)
    total = 0.0
    for k in range(N):
        a, b = k / N, (k + 1) / N
        t = 0.5 * (b - a) * x + 0.5 * (b + a)
        f = np.abs(np.sin(np.pi * N * t) / np.sin(np.pi * t))
        total += 0.5 * (b - a) * np.dot(w, f)
    return total


def sec_dirichlet():
    print("== ||Q_N|| (1D) versus 1 + ln N ==")
    worst = -1e9
    for N in list(range(1, 60)) + [100, 300, 1000, 3000]:
        L = dirichlet_lebesgue(N)
        worst = max(worst, L - (1 + math.log(N)))
        if N in (1, 2, 3, 10, 100, 1000, 3000):
            print(f"N={N:5d}  ||Q_N||={L:.6f}  1+lnN={1 + math.log(N):.6f}  (4/pi^2)lnN+1={4 / math.pi ** 2 * math.log(N) + 1:.6f}")
    print(f"max over tested N of ||Q_N|| - (1+ln N) = {worst:.6f}  (should be <= 0)")


def sec_coset():
    print("== A3: ||c 1_{a+Gamma}||_W <= ||c||_W, random complex c on a box, random finite-index Gamma = B Z^2 ==")
    worst_ratio = 0.0
    for trial in range(40):
        L = int(rng.integers(5, 25))
        while True:
            B = rng.integers(-4, 5, size=(2, 2))
            d = int(round(abs(np.linalg.det(B))))
            if 2 <= d <= 15:
                break
        Binv = np.linalg.inv(B)
        a = rng.integers(-5, 6, size=2)
        dens = rng.uniform(0.2, 1.0)
        c = {}
        for i in range(L):
            for j in range(L):
                if rng.random() < dens:
                    c[(i, j)] = complex(rng.normal(), rng.normal()) if trial % 2 else 1.0
        restricted = {}
        for k, v in c.items():
            y = Binv @ (np.array(k) - a)
            if np.allclose(y, np.round(y), atol=1e-9):
                restricted[k] = v
        full = wiener_norm_2d(c, oversample=16)
        res = wiener_norm_2d(restricted, oversample=16)
        worst_ratio = max(worst_ratio, res / full)
    print(f"max ratio ||c 1_coset|| / ||c|| over 40 trials = {worst_ratio:.4f}  (should be <= 1)")


def sec_dilate():
    print("== A3 second part: ||A cap (a+qZ^2)|| = ||{k : a+qk in A}|| ==")
    worst = 0.0
    for trial in range(20):
        L = int(rng.integers(10, 40))
        q = int(rng.integers(2, 6))
        a = rng.integers(0, q, size=2)
        A = [(i, j) for i in range(L) for j in range(L) if rng.random() < 0.5]
        Aset = set(A)
        left = [k for k in A if (k[0] - a[0]) % q == 0 and (k[1] - a[1]) % q == 0]
        right = [((k[0] - a[0]) // q, (k[1] - a[1]) // q) for k in left]
        assert all((a[0] + q * r[0], a[1] + q * r[1]) in Aset for r in right)
        nl = set_norm_2d(left, oversample=16)
        nr = set_norm_2d(right, oversample=16 * q)
        worst = max(worst, abs(nl - nr) / max(nr, 1e-12))
    print(f"max relative difference over 20 trials = {worst:.2e}  (quadrature error only)")


def sec_avoid():
    print("== A4 lemma: p affine lines, integer q > p  =>  some residue class mod q misses all of them ==")
    fails = 0
    for trial in range(300):
        p = int(rng.integers(1, 7))
        q = int(rng.integers(p + 1, p + 6))
        hit = set()
        box = 4 * q
        for _ in range(p):
            kind = rng.integers(0, 3)
            if kind == 0:   # rational line through an integer point: u.x = beta with u, beta integer
                u = rng.integers(-5, 6, size=2)
                if not u.any():
                    u = np.array([1, 0])
                k0 = rng.integers(-3, 4, size=2)
                beta = int(u @ k0)
            elif kind == 1:  # rational direction, generic offset (often no integer points)
                u = rng.integers(-5, 6, size=2)
                if not u.any():
                    u = np.array([0, 1])
                beta = float(rng.uniform(-3, 3))
            else:            # irrational normal through an integer point (at most one integer point)
                u = np.array([1.0, math.sqrt(2) * rng.uniform(0.5, 2)])
                k0 = rng.integers(-3, 4, size=2)
                beta = float(u @ k0)
            for x in range(-box, box + 1):
                for y in range(-box, box + 1):
                    if abs(u[0] * x + u[1] * y - beta) < 1e-9:
                        hit.add((x % q, y % q))
        if len(hit) > p * q or len(hit) == q * q:
            fails += 1
    print(f"trials where residues hit > p q, or all q^2 residues hit: {fails} / 300  (should be 0)")


def cone_points(D, rho):
    """Integer points of K = conv({(-D,0)}, closed disc B(0,rho))."""
    P = np.array([-float(D), 0.0])
    pts = []
    if P @ P <= rho * rho:  # apex inside the disc: K is the disc
        r = int(math.floor(rho))
        return [(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1) if x * x + y * y <= rho * rho + 1e-12]
    for x in range(-D, int(math.floor(rho)) + 1):
        for y in range(-int(math.ceil(rho)), int(math.ceil(rho)) + 1):
            X = np.array([x, y], dtype=float)
            if X @ X <= rho * rho + 1e-12:
                pts.append((x, y))
                continue
            V = X - P
            # exists lam in (0,1]: |V + lam P| <= lam rho ; quadratic (|P|^2 - rho^2) lam^2 + 2 (V.P) lam + |V|^2 <= 0
            A2 = P @ P - rho * rho
            B1 = 2 * (V @ P)
            C0 = V @ V
            disc = B1 * B1 - 4 * A2 * C0
            if disc < 0:
                continue
            r1 = (-B1 - math.sqrt(disc)) / (2 * A2)
            r2 = (-B1 + math.sqrt(disc)) / (2 * A2)
            if r2 >= 0 and r1 <= 1 + 1e-12:
                pts.append((x, y))
    return pts


def sec_cone():
    print("== uniform convex lemma: ||Z^2 cap conv((-D,0), B(0,rho))|| does not degrade as D grows ==")
    for rho in (4.0, 8.0, 16.0):
        row = []
        for mult in (1, 4, 16, 64):
            D = int(mult * rho)
            pts = cone_points(D, rho)
            nm = set_norm_2d(pts, oversample=8)
            row.append((D, len(pts), nm))
        s = "  ".join(f"D={D}: |A|={m}, norm={v:.3f}" for D, m, v in row)
        print(f"rho={rho:4.0f}  ln^2 rho={math.log(rho) ** 2:.3f}  {s}")


def sec_example():
    print("== A4 example: disc of radius 1 plus irregular subsets of 3 lines (protrusions up to radius 2) ==")
    # S = {(x,0): x in E} u {(0,y): y in E} u {(x,x): x in E/sqrt2}, E = {1 < |x| <= 2 : frac(1000 x^2) < 1/2}
    def in_E(x):
        return 1 < abs(x) <= 2 and (1000 * x * x) % 1.0 < 0.5

    for N in (8, 12, 16, 24, 32, 48):
        disc = [(i, j) for i in range(-N, N + 1) for j in range(-N, N + 1) if i * i + j * j <= N * N]
        W = set(disc)
        for m in range(-2 * N, 2 * N + 1):
            if in_E(m / N):
                W.add((m, 0))
                W.add((0, m))
            if 1 < abs(m * math.sqrt(2) / N) <= 2 and in_E(m * math.sqrt(2) / N):
                W.add((m, m))
        prot = len(W) - len(disc)
        LW = set_norm_2d(list(W), oversample=8)
        Ld = set_norm_2d(disc, oversample=8)
        q = 5  # prime > 3 lines
        # residue class mod 5 avoiding the three lines x=0, y=0, x=y : a = (1, 2)
        a = (1, 2)
        sub = [((k[0] - a[0]) // q, (k[1] - a[1]) // q) for k in W
               if (k[0] - a[0]) % q == 0 and (k[1] - a[1]) % q == 0]
        Lsub = set_norm_2d(sub, oversample=8)
        print(f"N={N:3d} protrusion pts={prot:4d}  L_N(W)={LW:8.3f}  L_N(disc)={Ld:8.3f}  coset-restricted={Lsub:7.3f}"
              f"  (L_N(W) >= coset value: {LW >= Lsub - 1e-6})")


SECTIONS = {"dirichlet": sec_dirichlet, "coset": sec_coset, "dilate": sec_dilate, "avoid": sec_avoid,
            "cone": sec_cone, "example": sec_example}

if __name__ == "__main__":
    names = sys.argv[1:] or list(SECTIONS)
    for nm in names:
        SECTIONS[nm]()
        sys.stdout.flush()
