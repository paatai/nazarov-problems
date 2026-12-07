"""Numerical sanity checks of the Moebius transport identities in constructor_A.md, Sections 2-3.

Evidence only.  All test functions are trigonometric polynomials with random coefficients, sampled on a
uniform grid of the unit circle; the transported functions are real-analytic, so grid means and FFTs are
accurate to near machine precision for moderate r.
Run:  OMP_NUM_THREADS=1 python3 check_transport.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

rng = np.random.default_rng(20261207)


def grid(N):
    return np.exp(2j * np.pi * np.arange(N) / N)


def phi(r, z):
    return (z - r) / (1 - r * z)


def dphi_pow(r, z, s):
    """phi_r'(z)^s with the branch of Section 2: (1-r^2)^s exp(-2 s Log(1 - r z))."""
    return (1 - r * r) ** s * np.exp(-2 * s * np.log(1 - r * z))


def poisson(r, z):
    return (1 - r * r) / np.abs(1 - r * z) ** 2


def rand_coef(K, shape=()):
    return rng.standard_normal((K,) + shape) + 1j * rng.standard_normal((K,) + shape)


def trig(coef, kmin):
    """F(w) = sum_j coef[j] w^(kmin+j); coef has shape (K, *shape); returns shape (len(w), *shape)."""
    def F(w):
        w = np.asarray(w)
        out = np.zeros(w.shape + coef.shape[1:], dtype=complex)
        for j, c in enumerate(coef):
            out = out + np.multiply.outer(w ** (kmin + j), c)
        return out
    return F


def V(F, r, s):
    """(V^s_r F)(w) = F(phi_r(w)) phi_r'(w)^s, as a function of w."""
    def G(w):
        val = F(phi(r, w))
        fac = dphi_pow(r, w, s)
        return val * fac.reshape(fac.shape + (1,) * (val.ndim - fac.ndim))
    return G


def fourier(samples):
    """Fourier coefficients c_k (k taken mod N) of grid samples, along axis 0."""
    return np.fft.fft(samples, axis=0) / samples.shape[0]


def P_minus(samples):
    N = samples.shape[0]
    c = np.fft.fft(samples, axis=0)
    c[: N // 2] = 0
    return np.fft.ifft(c, axis=0)


def opnorm(M):
    return np.linalg.norm(M, ord=2, axis=(-2, -1))


def report(name, err, tol=1e-9):
    status = "ok" if err < tol else "FAIL"
    print(f"[{status}] {name}: {err:.2e}")
    return err < tol


def main():
    N = 1 << 12
    z = grid(N)
    ok = True
    p = 3.0
    q = 1 / (0.5 - 1 / p)
    pp = p / (p - 1)
    for r in (0.3, -0.5, 0.7):
        print(f"--- r = {r}")
        # (2.1)  zeta phi'(zeta) / phi(zeta) = P_r(zeta) > 0, and |phi'^s| = P_r^s
        ok &= report("(2.1) zeta*phi'/phi - P_r", np.max(np.abs(z * dphi_pow(r, z, 1) / phi(r, z) - poisson(r, z))))
        ok &= report("|phi'^{1/3}| - P_r^{1/3}", np.max(np.abs(np.abs(dphi_pow(r, z, 1 / 3)) - poisson(r, z) ** (1 / 3))))
        ok &= report("phi'^{1/p} phi'^{1/p'} - phi'", np.max(np.abs(dphi_pow(r, z, 1 / p) * dphi_pow(r, z, 1 / pp)
                                                                     - (1 - r * r) / (1 - r * z) ** 2)))
        # (2.2) change of variables
        cG = rand_coef(11)
        G = trig(cG, -5)
        ok &= report("(2.2) mean G(phi)P - mean G", abs(np.mean(G(phi(r, z)) * poisson(r, z)) - cG[5]))
        # Lemma 2.1(ii): V^s_{-r} V^s_r = id, for several s
        F = trig(rand_coef(9, (2, 2)), -4)
        for s in (1 / p, 1 / q, 0.5, 1 / pp):
            ok &= report(f"Lemma 2.1(ii) s={s:.3f}", np.max(np.abs(V(V(F, r, s), -r, s)(z) - F(z))))
        # Lemma 2.1(i): isometry of V^{1/t} on L^t with the operator norm
        for t in (p, pp, 2.0):
            lhs = np.mean(opnorm(V(F, r, 1 / t)(z)) ** t)
            rhs = np.mean(opnorm(F(z)) ** t)
            ok &= report(f"Lemma 2.1(i) t={t:.3f} (rel)", abs(lhs - rhs) / rhs)
        # Lemma 2.1(iii): V^{1/t} maps H^t to H^t (negative Fourier coefficients vanish)
        f_an = trig(rand_coef(6, (2,)), 0)
        c = fourier(V(f_an, r, 1 / q)(z))
        ok &= report("Lemma 2.1(iii) neg. coeffs of V f, f analytic", np.max(np.abs(c[N // 2:])))
        # Lemma 2.2: V^{1/2} commutes with P_-
        cf = rand_coef(13)
        f = trig(cf, -6)
        f_minus = trig(cf[:6], -6)
        ok &= report("Lemma 2.2 P_- V^{1/2} f - V^{1/2} P_- f",
                     np.max(np.abs(P_minus(V(f, r, 0.5)(z)) - V(f_minus, r, 0.5)(z))))
        # Prop 2.3(c): W_r Theta = z V^{1/p'}(zbar Theta) lies in H_0 and preserves the pairing
        Phi = trig(rand_coef(9, (2, 2)), -4)
        Theta = trig(rand_coef(5, (2, 2)), 1)
        zbar_Theta = lambda w: Theta(w) / w[:, None, None]
        W_Theta = V(zbar_Theta, r, 1 / pp)(z) * z[:, None, None]
        cW = fourier(W_Theta)
        ok &= report("Prop 2.3(c) coeffs k<=0 of W_r Theta", max(np.max(np.abs(cW[N // 2:])), np.max(np.abs(cW[0]))))
        pair_new = np.mean(np.trace(V(Phi, r, 1 / p)(z) @ W_Theta, axis1=1, axis2=2))
        pair_old = np.mean(np.trace(Phi(z) @ Theta(z), axis1=1, axis2=2))
        ok &= report("Prop 2.3(c) pairing preserved", abs(pair_new - pair_old))
        ok &= report("Prop 2.3(c) W_r isometric on L^{p'}(S_1) (rel)",
                     abs(np.mean(np.linalg.norm(W_Theta, ord='nuc', axis=(1, 2)) ** pp)
                         - np.mean(np.linalg.norm(Theta(z), ord='nuc', axis=(1, 2)) ** pp))
                     / np.mean(np.linalg.norm(Theta(z), ord='nuc', axis=(1, 2)) ** pp))
        # Prop 2.3(a): H_{V_r Phi} V^{1/q}_r g = V^{1/2}_r H_Phi g
        g = trig(rand_coef(5, (2,)), 0)
        lhs = P_minus(np.einsum('nij,nj->ni', V(Phi, r, 1 / p)(z), V(g, r, 1 / q)(z)))
        M = 64
        zm = grid(M)
        cm = fourier(P_minus(np.einsum('nij,nj->ni', Phi(zm), g(zm))))
        Hg = trig(np.concatenate([cm[M // 2:], cm[: M // 2]]), -M // 2)
        rhs = V(Hg, r, 0.5)(z)
        ok &= report("Prop 2.3(a) Hankel covariance", np.max(np.abs(lhs - rhs)))

    # Lemma 3.3: ||A + V^{1/t}_r B||_t^t -> ||A||_t^t + ||B||_t^t, and Lemma 3.2: <V^{1/t}_r B, C> -> 0.
    # V^{1/t}_r B concentrates on an arc of length ~ (1-r) at zeta = 1, so a uniform grid cannot reach r
    # near 1; use Gauss-Legendre on panels graded geometrically towards theta = 0.  Both errors are
    # expected to decay like (1-r)^{1/3} for t = 3 and t = 3/2 (the power of int P_r^{s} dm involved).
    print("--- Lemmas 3.2-3.3 as r -> 1: relative split error and |<V B, C>|; expected rate (1-r)^(1/3)")
    zb = grid(1 << 16)
    A = trig(rand_coef(7), -3)
    B = trig(rand_coef(7), -3)
    C = trig(rand_coef(7), -3)
    xg, wg = np.polynomial.legendre.leggauss(48)

    def graded_mean(func, r):
        h = (1 - r) / 4
        edges = [0.0]
        while edges[-1] < np.pi:
            edges.append(min(np.pi, h if edges[-1] == 0 else 2 * edges[-1]))
        total = 0.0
        for a, b in zip(edges[:-1], edges[1:]):
            th = 0.5 * (b - a) * xg + 0.5 * (b + a)
            w = 0.5 * (b - a) * wg
            for sgn in (1, -1):
                total = total + np.sum(w * func(np.exp(1j * sgn * th)))
        return total / (2 * np.pi)

    for t in (3.0, 1.5):
        target = np.mean(np.abs(A(zb)) ** t) + np.mean(np.abs(B(zb)) ** t)
        prev = None
        for k in range(1, 9):
            r = 1 - 10.0 ** (-k)
            VB = V(B, r, 1 / t)
            split = (graded_mean(lambda w: np.abs(A(w) + VB(w)) ** t, r) - target) / target
            weak = abs(graded_mean(lambda w: VB(w) * np.conj(C(w)), r))
            rate = "" if prev is None else (f"   decade ratios {prev[0] / abs(split):.2f}, {prev[1] / weak:.2f}"
                                            f" (10^(1/3) = {10 ** (1 / 3):.2f})")
            print(f"t={t:.1f} 1-r=1e-{k}: rel. split error {split:+.3e}, |<V B, C>| = {weak:.3e}{rate}")
            prev = (abs(split), weak)
    print("ALL EXACT IDENTITIES OK" if ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
