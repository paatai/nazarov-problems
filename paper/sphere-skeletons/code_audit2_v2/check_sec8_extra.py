"""Extra spot checks (evidence only): barrier lemma 8.2, Remark 8.7, fold points (Theorem 8.14(b))."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from check_sec8 import (rng, W, Winv, P, rand_sphere, XA, hA, mobius_from_points, mob, c_of,
                        ZETA, Uc, Xc, h0vec, tangent_basis, rand_in_ch)


def check_barrier(n=20000):
    hits = bad = 0
    for _ in range(n):
        N = rng.integers(3, 8)
        A = rand_sphere(N)
        nv = rand_sphere(1)[0]
        kappa = rng.uniform(0.01, 0.99)
        # random boundary point x of the cap {n.y > kappa}
        u = rng.normal(size=3)
        u -= (u @ nv) * nv
        u /= np.linalg.norm(u)
        x = kappa * nv + np.sqrt(1 - kappa ** 2) * u
        y = hA(x, A)
        if nv @ y >= kappa:
            hits += 1
            bad += not (nv @ XA(x, A) > 0)
    print(f"[8.2] barrier: {hits} boundary points with h_A(x) in closed cap; violations {bad}")


def check_walls_remark(n=2000):
    bad = 0
    for _ in range(n):
        which = rng.integers(0, 4)
        c = rng.uniform(-1, 1, size=3)
        if which == 0:
            c[2] = 0
        elif which == 1:
            c[1] = 0
        elif which == 2:   # Pi_60: n60.c = 0, n60 = (-sqrt3/2, 1/2, 0)
            c[1] = np.sqrt(3) * c[0]
        else:              # Pi_120: n120 = (-sqrt3/2, -1/2, 0)
            c[1] = -np.sqrt(3) * c[0]
        if c @ c >= 0.98:
            continue
        # A_c = H_c^{1/2}(zeta_k)
        X0 = 1 / np.sqrt(1 - c @ c)
        X = X0 * c
        H = np.array([[X0 - X[2], -(X[0] + 1j * X[1])], [-(X[0] - 1j * X[1]), X0 + X[2]]])
        ev, V = np.linalg.eigh(H)
        Hs = V @ np.diag(np.sqrt(ev)) @ V.conj().T
        a = [mob(Hs, z) for z in ZETA]
        A = [W(z) for z in a]
        assert np.linalg.norm(c_of(mobius_from_points(a)) - c) < 1e-9
        d12, d13, d23 = (np.linalg.norm(A[0] - A[1]), np.linalg.norm(A[0] - A[2]),
                         np.linalg.norm(A[1] - A[2]))
        if which == 0:
            ok = abs(np.linalg.det(np.array(A))) < 1e-9      # coplanar with 0: great circle
        elif which == 1:
            ok = abs(d12 - d13) < 1e-9
        elif which == 2:
            ok = abs(d13 - d23) < 1e-9
        else:
            ok = abs(d12 - d23) < 1e-9
        bad += not ok
    print(f"[8.7] wall identities (great circle / equal distances): violations {bad}")


def check_fold_nature(n=200):
    """At c = c*(d), d in S0in: check that d is degenerate and not a local maximum (cubic term)."""
    notmax = 0
    for _ in range(n):
        r = rng.uniform(0.05, 0.95)
        th = rng.uniform(0.02, np.pi / 3 - 0.02)
        d = r * np.exp(1j * th)
        xi, eta = W(d), W(1 / d ** 2)
        k = 2 * abs(d) * (1 + abs(d) ** 2) / (1 + abs(d) ** 4)
        c = (k * xi + eta) / (1 + k)
        # Hessian of U_c at xi in a tangent frame via finite differences of the exponential map
        e1, e2 = tangent_basis(xi)
        f = lambda a_, b_: Uc(np.cos(np.hypot(a_, b_)) * xi + (np.sinc(np.hypot(a_, b_) / np.pi)) * (a_ * e1 + b_ * e2), c)
        h = 1e-4
        H = np.zeros((2, 2))
        H[0, 0] = (f(h, 0) - 2 * f(0, 0) + f(-h, 0)) / h ** 2
        H[1, 1] = (f(0, h) - 2 * f(0, 0) + f(0, -h)) / h ** 2
        H[0, 1] = H[1, 0] = (f(h, h) - f(h, -h) - f(-h, h) + f(-h, -h)) / (4 * h ** 2)
        ev, V = np.linalg.eigh(H)
        v = V[:, np.argmax(ev)]  # kernel direction
        # value of U_c along the curve of minima in the transversal direction
        u = np.array([-v[1], v[0]])
        vals = []
        for s in (-3e-3, 3e-3):
            ts = np.linspace(-2e-2, 2e-2, 2001)
            g = [f(*(s * v + t * u)) for t in ts]
            vals.append(max(g) - f(0, 0))
        if max(vals) > 0:
            notmax += 1
    print(f"[8.14b] fold points: {notmax}/{n} are not local maxima (U exceeds U(d) nearby)")


if __name__ == "__main__":
    check_barrier()
    check_walls_remark()
    check_fold_nature()
