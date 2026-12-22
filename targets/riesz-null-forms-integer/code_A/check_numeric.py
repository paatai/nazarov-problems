# Curated by Paata Ivanisvili
"""Numerical checks (floating point; evidence only, not used in the proofs of constructor_A.md).

(A) multipliers of the forms of forms_alldim.json in dimension d, three ways:
    direct quadrature of the kernel; the Gamma formula (2.9); the series (2.8) over the coefficients of C^n;
    (the kernel is integrated by parts in t and evaluated in the form (2.3), which avoids cancellations near the collision y=z);
(B) descent: the kernel I_j B' for s'=9, j=3 (so s=6) and j=2.5 (s=6.5) is computed by a three-dimensional integral; its vertex sum is compared with p_s, and its
    multipliers in dimension d=12 (pairs for which the kernel of the first paper is not positive) are computed by quadrature and compared with the series
    sum_n A_{l,n} sum_k w_{n,k} m'_{n+2k}, see Remark 3.6.
usage: python3 check_numeric.py
"""
import json
import math
import os
from fractions import Fraction as Fr

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, gammaln, loggamma, roots_jacobi

from verify_alldim import L_of, Pi, V

DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "forms_alldim.json")))


def load(s):
    d = DATA[str(s)]
    beta = {tuple(map(int, k.split(","))): Fr(v) for k, v in d["beta"].items()}
    B = [(a, b, c, float(v)) for (a, b, c), v in V(L_of(beta, d["H"])).items()]
    p = [(i, j, float(v)) for (i, j), v in Pi(beta, d["H"], d["K"]).items()]
    return d["H"], d["K"], beta, B, p


def ev(B, P, Q, R):
    return sum(v * P ** a * Q ** b * R ** c for a, b, c, v in B)


def panels(n=24):
    X, W = leggauss(n)
    tE = np.r_[0, np.geomspace(2e-3, 1, 9), 1.6, 2.4, 3.4, 5, 7, 10, 14]
    hE = np.r_[0, np.geomspace(2e-3, np.pi, 11)]
    t = np.concatenate([a + (b - a) * (X + 1) / 2 for a, b in zip(tE[:-1], tE[1:])])
    wt = np.concatenate([(b - a) / 2 * W for a, b in zip(tE[:-1], tE[1:])])
    h = np.concatenate([a + (b - a) * (X + 1) / 2 for a, b in zip(hE[:-1], hE[1:])])
    wh = np.concatenate([(b - a) / 2 * W for a, b in zip(hE[:-1], hE[1:])])
    return t, wt, h, wh


def quad(K, d, ls, taus, n=24):
    """int beta_l(t) e^{-i tau t} dt for the cylinder kernel K(P,Q,R) at PQ=1"""
    t, wt, h, wh = panels(n)
    T, TH = np.meshgrid(t, h, indexing="ij")
    c = np.cos(TH)
    val = K(np.exp(T), np.exp(-T), 4 * np.sinh(T / 2) ** 2 + 4 * np.sin(TH / 2) ** 2)
    la = (d - 2) / 2
    om = 2 * np.pi ** ((d - 1) / 2) / math.gamma((d - 1) / 2)
    out = {}
    for l in ls:
        g = eval_gegenbauer(l, la, c) / eval_gegenbauer(l, la, 1.0) * np.sin(TH) ** (d - 2)
        bl = om * (val * g) @ wh
        for tau in taus:
            out[l, tau] = 2 * np.sum(wt * bl * np.cos(tau * t))
    return out


def quad_parts(d_, d, ls, taus):
    """the same integral as 2 [M_l(T) cos(tau T) + tau int_0^T M_l sin(tau t) dt], M = L at PQ=1 in the form (2.3)"""
    H = d_["H"]
    Ws = [[(tuple(m), float(Fr(c))) for m, c in W] for W in d_["W"]]
    t, wt, h, wh = panels(24)
    t = np.r_[t, 14.0]
    T, TH = np.meshgrid(t, h, indexing="ij")
    P, Q, R = np.exp(T), np.exp(-T), 4 * np.sinh(T / 2) ** 2 + 4 * np.sin(TH / 2) ** 2
    X = -4 * np.sin(TH) ** 2 / R
    M = 2 * np.sinh(T) * R ** (1 - H) * sum(X ** k * sum(v * P ** a * Q ** b * R ** c for (a, b, c), v in W) for k, W in enumerate(Ws))
    la, out = (d - 2) / 2, {}
    om = 2 * np.pi ** ((d - 1) / 2) / math.gamma((d - 1) / 2)
    for l in ls:
        Ml = om * (M * eval_gegenbauer(l, la, np.cos(TH)) / eval_gegenbauer(l, la, 1.0) * np.sin(TH) ** (d - 2)) @ wh
        for tau in taus:
            out[l, tau] = 2 * (Ml[-1] * np.cos(tau * 14.0) + tau * np.sum(wt * Ml[:-1] * np.sin(tau * t[:-1])))
    return out


def gamma_formula(beta, d, l, tau):
    De, x, eta = (d + 2) / 2, (l - 1) / 2, tau / 2
    G = lambda u: loggamma(x + u + 1j * eta) - loggamma(x + De - u - 1j * eta)
    s = 0
    for (u, v), b in beta.items():
        if u + v >= 2:
            z = np.conj(G(v)) + G(u) + gammaln(De - u - v) - gammaln(u + v - 1)
            s += float(b) * np.exp(z.real) * np.sin(z.imag)
    return 2 * np.pi ** (d / 2) * tau * s


def m_log(H, K, p, n, tau):
    """log|m_n| and sign of m_n(tau), formula (2.6)"""
    x, e = (n - 1) / 2, tau * tau / 4
    val = sum(v * x ** i * e ** j for i, j, v in p)
    return math.log(tau * tau / 2 * abs(val)) + 2 * loggamma(x - K + 0.5j * tau).real - gammaln(n + 1) - gammaln(H - 1), np.sign(val)


def series(H, K, p, d, l, tau, nmax=6000):
    s = 0
    for k in range(nmax):
        n = l + 2 * k
        lg, sg = m_log(H, K, p, n, tau)
        s += sg * np.exp(lg + math.log(2) + d / 2 * math.log(math.pi) + gammaln(n + 1) - gammaln(k + 1) - gammaln(l + k + d / 2))
    return s


def descended(H, K, p, sp, j, d, l, tau, nmax=1500):
    s, tot = sp - j, 0
    for q in range(nmax):                               # n = l + 2q
        n = l + 2 * q
        A = math.log(2) + d / 2 * math.log(math.pi) + gammaln(n + 1) - gammaln(q + 1) - gammaln(l + q + d / 2)
        k = np.arange(0, 1200)
        N = n + 2 * k
        x, e = (N - 1) / 2, tau * tau / 4
        val = sum(v * x ** i * e ** jj for i, jj, v in p)
        lm = np.log(tau * tau / 2 * np.abs(val)) + 2 * loggamma(x - K + 0.5j * tau).real - gammaln(N + 1) - gammaln(H - 1)
        lw = (j * math.log(math.pi) + gammaln(N + 1) - gammaln(n + 1) - gammaln(k + 1) + gammaln(j / 2 + k) - gammaln(j / 2)
              + 2 * loggamma((s + n - 1j * tau) / 2).real - 2 * loggamma((sp + N - 1j * tau) / 2).real)
        tot += np.sum(np.sign(val) * np.exp(A + lm + lw))
    return tot


def lift(B, j, nr=36, nx=24):
    """I_j B' by quadrature in |t|=r cos(phi), |t'|=r sin(phi), xi"""
    X, W = leggauss(nr)
    f, wf = np.pi / 4 * (X + 1), np.pi / 4 * W
    r, wr = np.tan(f), wf * (1 + np.tan(f) ** 2)
    xi, wx = roots_jacobi(nx, (j - 3) / 2, (j - 3) / 2)
    const = np.pi ** (j - 1) / math.gamma(j - 1) * 2 ** j

    def K(P, Q, R):
        tot = np.zeros(np.broadcast(P, Q, R).shape)
        for ri, wi in zip(r, wr):
            for fi, wfi in zip(f, wf):
                a, b = ri * np.cos(fi), ri * np.sin(fi)
                for q, wq in zip(xi, wx):
                    tot += wi * wfi * wq * ri ** (2 * j - 1) * (np.cos(fi) * np.sin(fi)) ** (j - 1) * ev(B, P + a * a, Q + b * b, R + a * a + b * b - 2 * a * b * q)
        return const * tot
    return K


def ps(s, P, Q, R):
    h = (s + 1) / 2
    return ((P + Q - R) / (P * Q) ** h + (P + R - Q) / (P * R) ** h + (Q + R - P) / (Q * R) ** h) / 2


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    print("Output of check_numeric.py (floating point; not used in the proofs)")
    for s, d in ((5, 9), (7, 14), (9, 13), (11, 16), (13, 17)):
        H, K, beta, B, p = load(s)
        q = quad_parts(DATA[str(s)], d, (0, 1, 2, 5), (0.6, 4.0))
        for (l, tau), v in q.items():
            print("(A) s=%d d=%d l=%d tau=%.1f: quadrature %.7e, Gamma formula %.7e, series %.7e" % (s, d, l, tau, v, gamma_formula(beta, d, l, tau), series(H, K, p, d, l, tau)), flush=True)
    H, K, beta, B, p = load(9)
    for j in (3, 2.5):
        s, d = 9 - j, 12
        Kj = lift(B, j, 40, 24)
        c = 16 * np.pi ** j * math.gamma((s + 1) / 2) ** 2 / math.gamma(5) ** 2
        for a, b, g in ((1.0, 1.4, 0.8), (1.0, 2.9, 1.2), (0.3, 1.0, 1.7)):
            S = Kj(np.array(a), np.array(b), np.array(g)) + Kj(np.array(a), np.array(g), np.array(b)) + Kj(np.array(b), np.array(g), np.array(a))
            print("(B) s'=9 j=%.1f s=%.1f: vertex sum / (c p_s) = %.9f" % (j, s, float(S) / (c * ps(s, a, b, g))), flush=True)
        q = quad(lift(B, j, 20, 10), d, (0, 1, 2), (0.6, 3.0), n=5)
        for (l, tau), v in q.items():
            print("(B) s=%.1f d=12 l=%d tau=%.1f: quadrature %.4e, series %.6e" % (s, l, tau, v, descended(H, K, p, 9, j, d, l, tau)), flush=True)
