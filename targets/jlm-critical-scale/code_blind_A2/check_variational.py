# Curated by Paata Ivanisvili
"""Monte Carlo test of Theorem 4 (it supports the proof, it is not part of it).

Blocks of T unit strips of planar noise (square grid of mesh 1/2, two columns per unit strip).
R_T has the density exp(theta Phi(T))/Z_T, Q~ is the product of R_T over the blocks and Qbar its
average over T shifts (Section 4.2).  Then
    h(Qbar) = (theta E_R Phi(T) - log Z_T)/T,     e(Qbar) = E_{Q~} Phi_F([0,T]) / T,
where F uses the noise of all blocks (here: the middle one of three; T >= 3, the rest is
negligible).  Theorem 4 says theta e(Qbar) - h(Qbar) <= p_1(theta), and the left side tends to
p_1(theta); the deficit times T is printed too.  Also printed: (1/T) log Z_T, and E exp(s|Delta|) for one cut of strip noise
(Corollary 3), which must not grow with the lengths.
Every sample is used together with its mirror image (complex conjugate noise), Phi -> -Phi.
"""
import math, sys, time
import numpy as np

rng = np.random.default_rng(84)
G = 0.5


def cn(shape):
    return (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / math.sqrt(2)


def kernel(lo, hi, x):
    u = np.arange(lo + G / 2, hi, G); v = np.arange(-3.5, 3.51, G)
    U, V = np.meshgrid(u, v, indexing="ij"); w = (U + 1j * V).ravel()
    return np.exp(x[None, :] * np.conj(w)[:, None] - abs(w)[:, None] ** 2 / 2 - x[None, :] ** 2 / 2) * G / math.sqrt(math.pi)


def flux(V):
    return -np.angle(V[:, 1:] * np.conj(V[:, :-1])).sum(axis=1) / (2 * math.pi)


def blocks(T, M, dx=0.01):
    x = np.linspace(0, T, int(round(T / dx)) + 1)
    K = [kernel(b * T, (b + 1) * T, x) for b in (-1, 0, 1)]
    n = K[0].shape[0]; own = K[1]
    P = np.empty((4, M)); done = 0
    while done < M:
        m = min(2000, M - done)
        W = [cn((m, n)) for _ in range(3)]
        for b in range(3):
            P[b, done:done + m] = flux(W[b] @ own)        # shift covariance: own block, own strip
        # noise of block b seen from [0,T]: the coordinates X_{j,n} carry the phase exp(-i j Im w)
        F = 0
        for b in range(3):
            v = np.tile(np.arange(-3.5, 3.51, G), n // 15)
            F = F + (W[b] * np.exp(-1j * (b - 1) * T * v)[None, :].conj()) @ K[b]
        P[3, done:done + m] = flux(F)
        done += m
    return P


def ratio(num, den):
    r = num.mean() / den.mean()
    return r, np.std(num - r * den) / den.mean() / math.sqrt(len(num))


if __name__ == "__main__":
    t0 = time.time(); M = int(float(sys.argv[1])) if len(sys.argv) > 1 else 200000
    p1 = {0.5: 0.0074, 1: 0.0293, 2: 0.1157, 3: 0.2548}
    print("M = %d (and mirror images); p_1 from simulate.py of the first report" % M)
    for T in (3, 4, 6, 8, 12):
        P = blocks(T, M)
        print("T=%d: Var Phi(T)=%.4f, Var of the flux with all noise=%.4f" % (T, (P[1] ** 2).mean(), (P[3] ** 2).mean()))
        for th in (0.5, 1, 2):
            Z = np.cosh(th * P[1]); logZ = math.log(Z.mean())
            eR, seR = ratio(P[1] * np.sinh(th * P[1]), Z)
            S = th * (P[0] + P[1] + P[2])
            e, se = ratio(P[3] * np.sinh(S), np.cosh(S))
            h = (th * eR - logZ) / T
            print("   theta=%.1f  h=%.4f  e=%.4f+-%.4f  theta e-h=%.4f+-%.4f  p_1~%.4f  T*deficit=%.3f  log Z_T/T=%.4f   h>=e^2/(2 sigma^2)=%.4f"
                  % (th, h, e / T, se / T, th * e / T - h, th * se / T, p1[th], T * (p1[th] - th * e / T + h), logZ / T,
                     (e / T) ** 2 / (2 * 0.0586436213)))
    print("one cut at 0, strips (-m,0), (0,m), (-m,m): E Delta^2, E exp(s|Delta|)")
    for m in (1, 2, 4, 8):
        x = np.linspace(-m, m, 200 * m + 1); i0 = 100 * m
        KL, KR = kernel(-m, 0, x), kernel(0, m, x); D = np.empty(M // 4); done = 0
        while done < len(D):
            k = min(1000, len(D) - done)
            a, b = cn((k, KL.shape[0])) @ KL, cn((k, KR.shape[0])) @ KR
            D[done:done + k] = flux(a + b) - flux(a[:, :i0 + 1]) - flux(b[:, i0:]); done += k
        a = abs(D)
        print("   m=%d  %.4f   " % (m, (D ** 2).mean()) + "  ".join("s=%g: %.3f+-%.3f" % (s, np.exp(s * a).mean(), np.exp(s * a).std() / math.sqrt(len(a))) for s in (1, 2, 4)))
    print("seconds: %.0f" % (time.time() - t0))
