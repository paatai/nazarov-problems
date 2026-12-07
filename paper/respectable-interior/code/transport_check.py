"""Numerical check of the exact identities of Section 3 (Moebius covariance).  Evidence only.

Test functions are trigonometric polynomials with random coefficients, sampled on a uniform grid of the
unit circle.  The transported functions are real-analytic, so grid means and FFTs are accurate to near
machine precision for the moderate values of r used here.
Run:  python3 transport_check.py > transport_check.txt      (single core, about one second)
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

rng = np.random.default_rng(20261207)
N = 1 << 14
Z = np.exp(2j * np.pi * np.arange(N) / N)


def phi(r, z):
    return (z - r) / (1 - r * z)


def dphi_pow(r, z, s):
    """(phi_r')^s = (1-r^2)^s exp(-2 s Log(1 - r z)), the branch used in the paper."""
    return (1 - r * r) ** s * np.exp(-2 * s * np.log(1 - r * z))


def poisson(r, z):
    return (1 - r * r) / np.abs(1 - r * z) ** 2


def trig(kmin, K, shape=()):
    """A random trigonometric polynomial sum_{j<K} c_j w^(kmin+j) with values of the given shape."""
    c = rng.standard_normal((K,) + shape) + 1j * rng.standard_normal((K,) + shape)

    def F(w):
        out = np.zeros(np.shape(w) + shape, dtype=complex)
        for j in range(K):
            out = out + np.multiply.outer(w ** (kmin + j), c[j])
        return out
    return F, c


def V(F, r, s):
    """(V^s_r F)(w) = F(phi_r(w)) (phi_r')^s(w)."""
    def G(w):
        val = F(phi(r, w))
        fac = dphi_pow(r, w, s)
        return val * fac.reshape(fac.shape + (1,) * (val.ndim - fac.ndim))
    return G


def coeffs(samples):
    return np.fft.fft(samples, axis=0) / samples.shape[0]


def P_minus(samples):
    c = np.fft.fft(samples, axis=0)
    c[: samples.shape[0] // 2] = 0
    return np.fft.ifft(c, axis=0)


def opnorm(M):
    return np.linalg.norm(M, ord=2, axis=(-2, -1))


def nuc(M):
    return np.linalg.norm(M, ord='nuc', axis=(-2, -1))


worst = 0.0


def report(name, err):
    global worst
    worst = max(worst, err)
    print(f"  {name:58s} {err:.1e}")


for p in (2.0, 3.0, 4.0):
    q = np.inf if p == 2 else 2 * p / (p - 2)
    pp = p / (p - 1)
    sq = 0.0 if p == 2 else 1 / q
    for r in (0.35, -0.6, 0.8):
        print(f"p = {p:g}, r = {r:+.2f}")
        z = Z
        report("Lemma 3.1(a): zeta phi'/phi - P_r", np.max(np.abs(z * dphi_pow(r, z, 1) / phi(r, z) - poisson(r, z))))
        report("Lemma 3.1(c): (phi_r')^s(phi_-r) (phi_-r')^s - 1, s = 1/p",
               np.max(np.abs(dphi_pow(r, phi(-r, z), 1 / p) * dphi_pow(-r, z, 1 / p) - 1)))
        report("branch rule (phi')^(1/p) (phi')^(1/p') - phi'",
               np.max(np.abs(dphi_pow(r, z, 1 / p) * dphi_pow(r, z, 1 / pp) - (1 - r * r) / (1 - r * z) ** 2)))
        G, cG = trig(-5, 11)
        report("Lemma 3.1(b): mean G(phi_r) P_r - mean G", abs(np.mean(G(phi(r, z)) * poisson(r, z)) - cG[5]))
        F, _ = trig(-4, 9, (2, 2))
        report("Lemma 3.2(ii): V^(1/p)_-r V^(1/p)_r F - F", np.max(np.abs(V(V(F, r, 1 / p), -r, 1 / p)(z) - F(z))))
        for t in (p, pp):
            lhs = np.mean(opnorm(V(F, r, 1 / t)(z)) ** t)
            rhs = np.mean(opnorm(F(z)) ** t)
            report(f"Lemma 3.2(i): isometry of V^(1/t), t = {t:.3f} (relative)", abs(lhs - rhs) / rhs)
        f_an, _ = trig(0, 6, (2,))
        report("Lemma 3.2(iii): negative coefficients of V^(1/q) f, f analytic",
               np.max(np.abs(coeffs(V(f_an, r, sq)(z))[N // 2:])))
        h, ch = trig(-6, 13)
        h_minus = lambda w: sum(ch[j] * w ** (-6 + j) for j in range(6))
        report("Lemma 3.2(v): P_- V^(1/2) h - V^(1/2) P_- h",
               np.max(np.abs(P_minus(V(h, r, 0.5)(z)) - V(h_minus, r, 0.5)(z))))
        Phi, _ = trig(-4, 9, (2, 2))
        g, _ = trig(0, 5, (2,))
        lhs = P_minus(np.einsum('nij,nj->ni', V(Phi, r, 1 / p)(z), V(g, r, sq)(z)))
        # V^(1/2)_r H_Phi g: H_Phi g is a trigonometric polynomial with negative frequencies only
        M = 64
        zm = np.exp(2j * np.pi * np.arange(M) / M)
        cm = coeffs(P_minus(np.einsum('mij,mj->mi', Phi(zm), g(zm))))
        Hpoly = lambda w: sum(np.multiply.outer(w ** k, cm[k % M]) for k in range(-M // 2, 0))
        rhs = V(Hpoly, r, 0.5)(z)
        report("Prop. 3.3(a): H_{V Phi} V^(1/q) g - V^(1/2) H_Phi g", np.max(np.abs(lhs - rhs)))
        Theta, _ = trig(1, 5, (2, 2))
        VT = z[:, None, None] * V(lambda w: Theta(w) / w[:, None, None], r, 1 / pp)(z)
        report("Prop. 3.3(d): coefficients k <= 0 of V#_r Theta",
               max(np.max(np.abs(coeffs(VT)[N // 2:])), np.max(np.abs(coeffs(VT)[0]))))
        pair_new = np.mean(np.trace(V(Phi, r, 1 / p)(z) @ VT, axis1=1, axis2=2))
        pair_old = np.mean(np.trace(Phi(z) @ Theta(z), axis1=1, axis2=2))
        report("Prop. 3.3(d): <V_r Phi, V#_r Theta> - <Phi, Theta>", abs(pair_new - pair_old))
        lhs = np.mean(nuc(VT) ** pp)
        rhs = np.mean(nuc(Theta(z)) ** pp)
        report("Prop. 3.3(d): isometry of V#_r on L^p'(S_1) (relative)", abs(lhs - rhs) / rhs)
        naive = V(Theta, r, 1 / pp)(z)
        pair_naive = np.mean(np.trace(V(Phi, r, 1 / p)(z) @ naive, axis1=1, axis2=2))
        print(f"  {'(for comparison) naive transform without the factor z/phi_r:':58s} "
              f"|<V Phi, V Theta> - <Phi, Theta>| = {abs(pair_naive - pair_old):.2f}")
print(f"largest error over all exact identities: {worst:.1e}")
