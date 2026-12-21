"""Numerical sanity checks for blind_reconstruction_A.md, section 14.

(A) Tube bound for q(x) = (1+|x|^2)^(-gamma) in m = 3 (claim V4(b)):
    Re w >= (1 - tau^2)(1 + |x|^2) and |q(x+iy)| <= 2^gamma (1-tau^2)^(-gamma) (1+|x|)^(-2 gamma) for |y| < tau.
(B) Polynomial covariance of that field in m = 3: K(R) (1+R)^(2 gamma) stays between positive constants,
    and K(R) R^(2 gamma) -> 2 int q (the regions u ~ 0 and u ~ x both contribute q(R) int q).
(C) Bargmann-Fock covariance identity in m = 3: (2/pi)^(3/2) int e^(-|x-u|^2-|u|^2) du = e^(-|x|^2/2).
(D) Lemma 5.1 series in m = 3: the shell-count series sum_l [(2l+3)^m-(2l-1)^m] l^(-beta) converges iff beta > m,
    while the cruder ball-count series sum_l (2l+3)^m l^(-beta) needs beta > m+1.

Run: nice -n 10 python3 check_examples.py > check_examples_out.txt
"""
import numpy as np
from scipy import integrate

rng = np.random.default_rng(20261221)
M = 3


def tube_check(gamma, tau, n=400000):
    rad = 80.0 * rng.uniform(0, 1, size=(n, 1)) ** 3
    dirs = rng.normal(size=(n, M))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    x = rad * dirs
    v = rng.normal(size=(n, M))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    y = tau * rng.uniform(0, 1, size=(n, 1)) ** (1.0 / M) * v
    # adversarial points: x = 0 and |y| close to tau; x orthogonal to y with |y| close to tau
    t = tau * (1 - 1e-9)
    extra_x = np.array([[0.0, 0.0, 0.0], [5.0, 0.0, 0.0], [50.0, 0.0, 0.0], [1.0, 1.0, 0.0]])
    extra_y = np.array([[t, 0.0, 0.0], [0.0, t, 0.0], [0.0, 0.0, t], [0.0, 0.0, t]])
    x = np.vstack([x, extra_x])
    y = np.vstack([y, extra_y])
    z = x + 1j * y
    w = 1 + np.sum(z * z, axis=1)
    r2 = np.sum(x * x, axis=1)
    re_ratio = (w.real / ((1 - tau ** 2) * (1 + r2))).min()
    q = np.exp(-gamma * np.log(w))
    bound = 2 ** gamma * (1 - tau ** 2) ** (-gamma) * (1 + np.sqrt(r2)) ** (-2 * gamma)
    return re_ratio, (np.abs(q) / bound).max()


def cov_poly(R, gamma):
    # K(R) = pi/(R(gamma-1)) int_0^inf (1+r^2)^-gamma r [(1+(R-r)^2)^(1-gamma) - (1+(R+r)^2)^(1-gamma)] dr
    f = lambda r: (1 + r * r) ** (-gamma) * r * ((1 + (R - r) ** 2) ** (1 - gamma) - (1 + (R + r) ** 2) ** (1 - gamma))
    val = 0.0
    edges = [0.0, max(R - 5, 0.0), R, R + 5, 2 * R + 10, np.inf]
    for a, b in zip(edges[:-1], edges[1:]):
        if b > a:
            val += integrate.quad(f, a, b, limit=400, epsabs=0, epsrel=1e-11)[0]
    return np.pi / (R * (gamma - 1)) * val


def int_q(gamma):
    return 4 * np.pi * integrate.quad(lambda r: r * r * (1 + r * r) ** (-gamma), 0, np.inf, limit=400)[0]


def cov_bf(R):
    # (2/pi)^(3/2) * 2 pi int_0^inf e^(-2r^2-R^2) r^2 (e^(2Rr) - e^(-2Rr)) / (2Rr) dr
    f = lambda r: r * (np.exp(-2 * r * r + 2 * R * r - R * R) - np.exp(-2 * r * r - 2 * R * r - R * R)) / (2 * R)
    val = integrate.quad(f, 0, np.inf, limit=400, epsabs=0, epsrel=1e-12)[0]
    return (2 / np.pi) ** 1.5 * 2 * np.pi * val


def series(beta, L, shell=True):
    l = np.arange(1, L + 1, dtype=float)
    a = ((2 * l + 3) ** M - (2 * l - 1) ** M) if shell else (2 * l + 3) ** M
    return float(np.sum(a * l ** (-beta)))


def main():
    print("(A) tube bound for (1+|x|^2)^-gamma, m=3: min Re-ratio (>=1 expected), max |q|/bound (<=1 expected)")
    for gamma in (1.6, 2.0, 3.0):
        for tau in (0.5, 0.9, 0.99):
            rr, qb = tube_check(gamma, tau)
            print(f"  gamma={gamma:4.1f} tau={tau:4.2f}  min Re w/((1-tau^2)(1+|x|^2)) = {rr:.6f}  max |q|/bound = {qb:.6f}")
    print()
    print("(B) covariance of (1+|x|^2)^-gamma in m=3: K(R)(1+R)^(2g), K(R)R^(2g), and the limit 2 int q")
    for gamma in (1.6, 2.0):
        iq = int_q(gamma)
        print(f"  gamma={gamma}: 2 int q = {2 * iq:.6f}" + ("  (2 pi^2 = %.6f)" % (2 * np.pi ** 2) if gamma == 2.0 else ""))
        for R in (1, 2, 5, 10, 20, 50, 100, 200, 500):
            K = cov_poly(float(R), gamma)
            print(f"    R={R:4d}  K={K:.6e}  K(1+R)^2g={K * (1 + R) ** (2 * gamma):.6f}  K R^2g={K * R ** (2 * gamma):.6f}")
    print()
    print("(C) Bargmann-Fock covariance in m=3 vs exp(-R^2/2): relative error")
    for R in (0.1, 0.5, 1.0, 2.0, 3.0, 4.0, 5.0):
        K = cov_bf(R)
        ex = np.exp(-R * R / 2)
        print(f"  R={R:3.1f}  K={K:.10e}  exp(-R^2/2)={ex:.10e}  rel.err={abs(K - ex) / ex:.2e}")
    print()
    print("(D) Lemma 5.1 series, m=3: partial sums up to L (shell count vs ball count)")
    for beta in (3.0, 3.5, 4.0, 4.5):
        sh = [series(beta, L, True) for L in (10 ** 2, 10 ** 4, 10 ** 6)]
        bl = [series(beta, L, False) for L in (10 ** 2, 10 ** 4, 10 ** 6)]
        print(f"  beta={beta}: shell L=1e2,1e4,1e6: {sh[0]:.4f} {sh[1]:.4f} {sh[2]:.4f} | ball: {bl[0]:.4e} {bl[1]:.4e} {bl[2]:.4e}")
    print("  eps_3(D) = D^-beta * (shell series), beta=4:", ", ".join(f"D={D}: {D ** -4.0 * series(4.0, 10 ** 6):.3e}" for D in (2, 5, 10, 20)))


if __name__ == "__main__":
    main()
