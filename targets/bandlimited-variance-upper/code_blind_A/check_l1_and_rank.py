"""Evidence only (not used in any proof) for blind_reconstruction_A.md, sections 4 and 2.

A. Round sphere S^m (m=2,3): the identity S_n = c_n P_n^{(m/2,(m-2)/2)}, the growth
   Lambda_n / n^{(m-1)/2}, and T^{(m+1)/2} * iint |K~_T| for the band [alpha T, T].
B. Flat torus R^2/2piZ^2 (V=0): T^{3/2} * iint |K~_T| for the annulus band.
C. Flat torus R^2/2piZ^2: two-point spectral quantities sigma~_1, sigma~_2 of
   ((f, grad f)(0), (f, grad f)(w)) for the annulus band (Lemma B / P4 evidence).
Run: OMP_NUM_THREADS=2 nice -n 10 python3 check_l1_and_rank.py
"""
import math

import numpy as np
from scipy.special import eval_gegenbauer, eval_jacobi, gammaln

ALPHA = 0.5


def sphere_area(m):
    return 2 * math.pi ** ((m + 1) / 2) / math.gamma((m + 1) / 2)


def dim_harm(l, m):
    def binom(x, k):
        return math.comb(x, k) if x >= k >= 0 else 0
    return binom(l + m, m) - binom(l + m - 2, m)


def S_direct(n, m, t):
    lam = (m - 1) / 2
    out = np.zeros_like(t)
    for l in range(n + 1):
        out += dim_harm(l, m) * eval_gegenbauer(l, lam, t) / eval_gegenbauer(l, lam, 1.0)
    return out


def S_jacobi(n, m, t):
    if n < 0:
        return np.zeros_like(t)
    a, b = m / 2, (m - 2) / 2
    Sn1 = sum(dim_harm(l, m) for l in range(n + 1))
    Pn1 = math.exp(gammaln(n + a + 1) - gammaln(n + 1) - gammaln(a + 1))
    return (Sn1 / Pn1) * eval_jacobi(n, a, b, t)


def theta_integral(vals, theta, m):
    return np.trapezoid(np.abs(vals) * np.sin(theta) ** (m - 1), theta)


def part_A():
    print("A. sphere")
    rng = np.random.default_rng(0)
    for m in (2, 3):
        t = rng.uniform(-1, 1, 7)
        err = max(np.max(np.abs(S_direct(n, m, t) - S_jacobi(n, m, t))) / S_jacobi(n, m, np.array([1.0]))[0]
                  for n in (3, 8, 20))
        print(f"  m={m}: max rel. error of S_n = c_n P_n^(a,b) (n=3,8,20): {err:.1e}")
        for n in (16, 32, 64, 128, 256, 512):
            theta = np.linspace(0, math.pi, 400 * n + 1)
            lam_n = sphere_area(m - 1) * theta_integral(S_jacobi(n, m, np.cos(theta)), theta, m)
            print(f"    n={n:4d}  Lambda_n / n^((m-1)/2) = {lam_n / n ** ((m - 1) / 2):.4f}")
        for T in (16, 32, 64, 128, 256, 512):
            ls = [l for l in range(0, 2 * T + 2) if ALPHA ** 2 * T ** 2 <= l * (l + m - 1) <= T ** 2]
            l0, l1 = ls[0], ls[-1]
            D = sum(dim_harm(l, m) for l in ls)
            theta = np.linspace(0, math.pi, 400 * l1 + 1)
            x = np.cos(theta)
            band = S_jacobi(l1, m, x) - S_jacobi(l0 - 1, m, x)
            l1norm = sphere_area(m) * sphere_area(m - 1) * theta_integral(band, theta, m) / D
            print(f"    T={T:4d} band l={l0}..{l1}:  T^((m+1)/2) * iint|K~| = {T ** ((m + 1) / 2) * l1norm:.4f}")


def band_torus(T, m=2):
    r = int(T) + 1
    g = np.arange(-r, r + 1)
    k = np.array(np.meshgrid(*([g] * m), indexing="ij")).reshape(m, -1).T
    n2 = (k ** 2).sum(1)
    return k[(n2 >= ALPHA ** 2 * T ** 2) & (n2 <= T ** 2)]


def part_B():
    print("B. torus T^2, annulus band")
    for T in (8, 16, 32, 64, 128):
        k = band_torus(T)
        G = 16 * T
        arr = np.zeros((G, G))
        arr[k[:, 0] % G, k[:, 1] % G] = 1.0
        vals = np.fft.ifft2(arr).real * G * G
        integral = (2 * math.pi / G) ** 2 * np.abs(vals).sum()
        l1norm = (2 * math.pi) ** 2 * integral / len(k)
        print(f"    T={T:4d}  D={len(k):6d}  T^(3/2) * iint|K~| = {T ** 1.5 * l1norm:.4f}")


def two_point(k, w):
    D = len(k)
    kw = w @ k.T
    c, s = np.cos(kw), np.sin(kw)
    A = np.zeros((3, 3))
    A[0, 0] = 1.0
    A[1:, 1:] = (k.T @ k) / D
    nw = len(w)
    B = np.zeros((nw, 3, 3))
    B[:, 0, 0] = c.sum(1) / D
    for j in range(2):
        B[:, 0, 1 + j] = -(s * k[:, j]).sum(1) / D
        B[:, 1 + j, 0] = (s * k[:, j]).sum(1) / D
        for i in range(2):
            B[:, 1 + i, 1 + j] = (c * k[:, i] * k[:, j]).sum(1) / D
    ev, U = np.linalg.eigh(A)
    Aih = U @ np.diag(ev ** -0.5) @ U.T
    Bt = Aih @ B @ Aih
    S = np.eye(3) - np.transpose(Bt, (0, 2, 1)) @ Bt
    return np.linalg.eigvalsh(S)


def part_C():
    print("C. torus T^2 annulus band: two-point spectral gap (normalized covariance)")
    for T in (8, 16, 32):
        k = band_torus(T).astype(float)
        radii = np.concatenate([np.logspace(-3, 0, 40) / T, np.linspace(1.0 / T, math.pi * math.sqrt(2), 400)])
        angles = np.linspace(0, math.pi / 4, 9)
        w = np.array([(r * math.cos(a), r * math.sin(a)) for r in radii for a in angles])
        w = w[(np.abs(w) <= math.pi).all(1)]
        sig = two_point(k, w)
        d = np.linalg.norm(w, axis=1) * T
        near = d <= 1
        far_d, far_s1 = d[~near], sig[~near, 0]
        i = np.argmin(far_s1)
        j = np.argmin(np.where(far_d >= 3, far_s1, np.inf))
        print(f"    T={T:3d}: min sigma2/(T|w|)^2 on T|w|<=1: {np.min(sig[near, 1] / d[near] ** 2):.4f};"
              f" min sigma2 on T|w|>=1: {np.min(sig[~near, 1]):.4f};"
              f" min sigma1 on T|w|>=1: {far_s1[i]:.2e} (at T|w|={far_d[i]:.2f});"
              f" min sigma1 on T|w|>=3: {far_s1[j]:.3f}")


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
