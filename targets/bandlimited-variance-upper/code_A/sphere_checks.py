"""Numerical checks for constructor_A.md (bandlimited-variance-upper).

(A) Szego (4.5.3) in the form used in Lemma 6.4:
    sum_{l<=n} d_l G_l(t) = (sum_{l<=n} d_l / binom(n+m/2, n)) * P_n^{(m/2, m/2-1)}(t).
(B) Spherical Lebesgue constants: int_{S^m} |Pi_n(x,y)| dV(y) / (n+1)^{(m-1)/2} stays bounded.
(C) Band kernels on S^m: T^{(m+1)/2} * iint |tilde K_T| stays bounded (alpha = 0 and 0.5).
(D) Two-point canonical correlations on S^2 for band kernels: sigma_2 >= c min((T theta)^2, 1),
    sigma_1 > 0 on (0, pi]  (Propositions 4.5-4.7 in a concrete case).
(E) Flat torus T^2, annular cutoffs: T^{-1/2} * || D_{A_T} ||_{L^1([-pi,pi]^2)} stays bounded.

Run: nice -n 10 python3 sphere_checks.py > sphere_checks_output.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from math import comb, gamma, pi
from scipy.special import eval_gegenbauer, eval_jacobi, gammaln


def dim_harm(m, l):
    # dimension of degree-l spherical harmonics on S^m (m+1 variables)
    return comb(l + m, m) - (comb(l + m - 2, m) if l >= 2 else 0)


def area_sphere(m):
    # |S^m|
    return 2 * pi ** ((m + 1) / 2) / gamma((m + 1) / 2)


def G(m, l, t):
    lam = (m - 1) / 2
    return eval_gegenbauer(l, lam, t) / eval_gegenbauer(l, lam, 1.0)


def binom_real(x, n):
    # binom(n + x, n) for real x
    return np.exp(gammaln(n + x + 1) - gammaln(x + 1) - gammaln(n + 1))


def part_A():
    print("(A) Szego (4.5.3) identity, max relative error over t in [-1,1]")
    t = np.linspace(-1, 1, 41)
    for m in (2, 3, 4, 5):
        worst = 0.0
        for n in range(0, 31):
            lhs = sum(dim_harm(m, l) * G(m, l, t) for l in range(n + 1))
            S = sum(dim_harm(m, l) for l in range(n + 1))
            rhs = S / binom_real(m / 2, n) * eval_jacobi(n, m / 2, m / 2 - 1, t)
            worst = max(worst, np.max(np.abs(lhs - rhs)) / S)
        print(f"  m={m}: max |lhs-rhs|/Pi_n(1) over n<=30: {worst:.2e}")


def Pi_n_theta(m, n, theta):
    # Pi_n(x,y) as a function of theta = d(x,y)
    S = sum(dim_harm(m, l) for l in range(n + 1))
    return S / area_sphere(m) / binom_real(m / 2, n) * eval_jacobi(n, m / 2, m / 2 - 1, np.cos(theta))


def l1_on_sphere(m, kfun, npts):
    # int_{S^m} |k(d(x0,y))| dV(y) = |S^{m-1}| int_0^pi |k(theta)| sin^{m-1} theta dtheta (midpoint rule)
    th = (np.arange(npts) + 0.5) * (pi / npts)
    return area_sphere(m - 1) * np.sum(np.abs(kfun(th)) * np.sin(th) ** (m - 1)) * (pi / npts)


def part_B():
    print("(B) spherical Lebesgue constants  L_n / (n+1)^{(m-1)/2}")
    for m in (2, 3, 4):
        row = []
        for n in (8, 16, 32, 64, 128, 256, 512, 1024):
            L = l1_on_sphere(m, lambda th: Pi_n_theta(m, n, th), 400 * n + 2000)
            row.append(L / (n + 1) ** ((m - 1) / 2))
        print(f"  m={m}: " + " ".join(f"{x:.4f}" for x in row))


def part_C():
    print("(C) band kernels on S^m: T^{(m+1)/2} * iint |tilde K_T| dV dV  (l in [ceil(alpha T), T])")
    for m in (2, 3):
        for alpha in (0.0, 0.5):
            row = []
            for T in (8, 16, 32, 64, 128, 256, 512):
                l0, l1 = int(np.ceil(alpha * T)), T
                def K(th):
                    out = Pi_n_theta(m, l1, th)
                    if l0 >= 1:
                        out = out - Pi_n_theta(m, l0 - 1, th)
                    return out
                Kxx = float(K(np.array([0.0]))[0])
                val = area_sphere(m) * l1_on_sphere(m, K, 400 * T + 2000) / Kxx
                row.append(val * T ** ((m + 1) / 2))
            print(f"  m={m}, alpha={alpha}: " + " ".join(f"{x:.3f}" for x in row))


def legendre_all(L, x):
    # P_l, P_l', P_l'' at scalar x for l = 0..L
    P = np.zeros(L + 1); dP = np.zeros(L + 1); d2P = np.zeros(L + 1)
    P[0] = 1.0
    if L >= 1:
        P[1] = x; dP[1] = 1.0
    for l in range(1, L):
        P[l + 1] = ((2 * l + 1) * x * P[l] - l * P[l - 1]) / (l + 1)
    for l in range(1, L):
        dP[l + 1] = dP[l - 1] + (2 * l + 1) * P[l]
        d2P[l + 1] = d2P[l - 1] + (2 * l + 1) * dP[l]
    return P, dP, d2P


def two_point_sigmas(c, theta):
    """Band kernel on S^2 with weights c_l (k(theta)=sum c_l P_l(cos theta), normalized k(0)=1).
    Returns sorted (sigma_1, sigma_2, sigma_3) for U=(f,d1 f,d2 f) at p, q with d(p,q)=theta."""
    L = len(c) - 1
    x, s = np.cos(theta), np.sin(theta)
    P, dP, d2P = legendre_all(L, x)
    k = c @ P
    S1 = c @ dP
    S2 = c @ d2P
    k1 = -s * S1                  # k'(theta)
    k2 = -x * S1 + s * s * S2     # k''(theta)
    kperp = S1                    # -k'(theta)/sin(theta)
    P0, dP0, _ = legendre_all(L, 1.0)
    a1 = c @ dP0                  # -k''(0) = sum c_l P_l'(1)
    A = np.diag([1.0, a1, a1])
    B = np.array([[k, k1, 0.0], [-k1, -k2, 0.0], [0.0, 0.0, kperp]])
    Ais = np.diag(1 / np.sqrt(np.diag(A)))
    Bt = Ais @ B @ Ais
    rho = np.linalg.svd(Bt, compute_uv=False)
    return np.sort(1 - rho ** 2)


def part_D():
    print("(D) S^2 band kernels: min over theta of sigma_2/min((T theta)^2,1); min sigma_1 on [1/T, pi]; sigma_1/(T theta)^6 near 0")
    for alpha in (0.0, 0.5):
        for T in (10, 20, 40, 80):
            l0 = int(np.ceil(alpha * T))
            c = np.array([(2 * l + 1) if l >= l0 else 0.0 for l in range(T + 1)], dtype=float)
            c /= c.sum()
            ths = np.concatenate([np.linspace(0.05 / T, 1.0 / T, 40), np.linspace(1.0 / T, pi, 4000)])
            r2, s1far, s1near = [], [], []
            for th in ths:
                sg = two_point_sigmas(c, th)
                u = T * th
                r2.append(sg[1] / min(u * u, 1.0))
                if u >= 1.0:
                    s1far.append(sg[0])
                elif u >= 0.2:
                    s1near.append(sg[0] / u ** 6)
            print(f"  alpha={alpha}, T={T}: min sigma2/min((T th)^2,1) = {min(r2):.4f}; "
                  f"min sigma1 (T th>=1) = {min(s1far):.4e}; min sigma1/(T th)^6 (0.2<=T th<1) = {min(s1near):.4e}")


def part_E():
    print("(E) flat torus T^2: T^{-1/2} * ||D_{A_T}||_1 over [-pi,pi]^2, A_T = {alpha T <= |k| <= T}")
    for alpha in (0.0, 0.5):
        row = []
        for T in (16, 32, 64, 128, 256):
            N = 16 * T
            kk = np.fft.fftfreq(N, d=1.0 / N)
            KX, KY = np.meshgrid(kk, kk, indexing="ij")
            R2 = KX ** 2 + KY ** 2
            coef = ((R2 <= T * T) & (R2 >= (alpha * T) ** 2)).astype(float)
            D = np.fft.ifft2(coef) * N * N   # D(x_j) = sum_k e^{i k x_j}
            l1 = np.sum(np.abs(D)) * (2 * pi / N) ** 2
            row.append(l1 / T ** 0.5)
        print(f"  alpha={alpha}: " + " ".join(f"{x:.3f}" for x in row))


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
