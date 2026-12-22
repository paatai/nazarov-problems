# Curated by Paata Ivanisvili
# Own tools and tests for the line (Sections 8-10 of constructor_A2.md).
import numpy as np
from math import comb
from circle import H_local, a_of


def poly_from_roots(roots, lead=1.0):
    P = np.poly1d([lead])
    for r in roots:
        P = P * np.poly1d([1.0, -r])
    return P                                                    # np.poly1d, highest power first


def Phi_and_c(P):
    """Phi' = polynomial part of A(z) sqrt(z^2-4) at infinity, c_A = -(coefficient of 1/z)."""
    A = P.c[::-1]
    K = len(A) + 2
    s = {}
    b = 1.0
    for k in range(K):                                          # binom(1/2,k)(-4)^k z^{1-2k}
        s[1 - 2 * k] = b
        b = b * (0.5 - k) / (k + 1) * (-4)
    pr = {}
    for i, a in enumerate(A):
        for e, d in s.items():
            pr[i + e] = pr.get(i + e, 0.0) + a * d
    top = max(pr)
    d = [pr.get(i, 0.0) for i in range(top + 1)]
    return np.array([0.0] + [x / (i + 1) for i, x in enumerate(d)]), -pr.get(-1, 0.0)


def H_line(x, P, parts=False):
    """x[j], j = 0..2M-1, x = 0 near both ends (even j: 2(p-1), odd j: q); H_A by diagonal entries of Phi(J)."""
    x = np.asarray(x, float)
    x = np.concatenate([np.zeros(4 * (P.order + 6)), x, np.zeros(4 * (P.order + 6))])   # padding > 2 deg Phi sites
    p, q = 1 + x[0::2] / 2, x[1::2]
    Ph, cA = Phi_and_c(P)
    M = len(q)
    B, F = {0: np.ones(M)}, {0: 1.0}                            # diagonals of J^k and of J_0^k
    h = np.zeros(M)
    for k in range(1, len(Ph)):
        N = {}
        for o, b in B.items():
            N[o] = N.get(o, 0) + q * b
            up = np.zeros(M); up[:-1] = p[1:] * b[1:]
            N[o + 1] = N.get(o + 1, 0) + up
            dn = np.zeros(M); dn[1:] = p[1:] * b[:-1]
            N[o - 1] = N.get(o - 1, 0) + dn
        B = N
        F = {o: F.get(o - 1, 0) + F.get(o + 1, 0) for o in range(-k, k + 1)}
        h += Ph[k] * (B[0] - F.get(0, 0))
    h = h[P.order + 3:-(P.order + 3)]
    lp = np.log(p)
    return h - cA * lp[P.order + 3:-(P.order + 3)] if parts else float(h.sum() - cA * lp.sum())


def V_coeffs(P):
    """coefficients c_{-M..M} of V(th) = 4 sin^2 th A(2 cos th)"""
    c = np.array([0.0 + 0j])
    base = np.array([1.0, 0.0, 1.0])                            # e^{-i th}+e^{i th}
    pw = np.array([1.0])
    c = np.zeros(2 * P.order + 1, complex)
    for i, a in enumerate(P.c[::-1]):
        m = (len(c) - len(pw)) // 2
        c[m:m + len(pw)] += a * pw
        pw = np.convolve(pw, base)
    return np.convolve(c, [-1.0, 0.0, 2.0, 0.0, -1.0])


def Gamma(al):
    """al[n], n = 0..L-1 (0 outside); Gamma(al)[j], j = 0..L+2 (+pad so that the length is even)"""
    L = len(al)
    A = np.concatenate([np.zeros(3), al, np.zeros(5)])
    a = lambda n: A[n + 3]
    n = np.arange(0, L + 4)
    out = np.zeros(L + 4)
    e, o = n[n % 2 == 0], n[n % 2 == 1]
    out[e] = 2 * (np.sqrt((1 - a(e - 3)) * (1 - a(e - 2)**2) * (1 + a(e - 1))) - 1)
    out[o] = (1 - a(o - 2)) * a(o - 1) - (1 + a(o - 2)) * a(o - 3)
    return out if len(out) % 2 == 0 else np.append(out, 0.0)


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    print("(L1) Lemma 6: H_A(Gamma(alpha)) against H(alpha)/2 for random real alpha")
    for roots in ([0.7] * 4 + [-0.4] * 2, [1.0] * 4, [1.9, 1.9, -1.2, -1.2, -1.2, -1.2], [0.3 + 1j, 0.3 - 1j, 0.5, 0.5]):
        P = np.poly1d(np.real(poly_from_roots(roots).c))
        al = 0.6 * rng.uniform(-1, 1, size=21)
        print("   A with roots", roots, ": %.12f  %.12f" % (H_line(Gamma(al), P), H_local(al, V_coeffs(P)) / 2))

    print("(L2) sum rule with eigenvalues: local sum against integral + sum over eigenvalues")
    for roots, amp in (([0.7] * 4, 0.9), ([1.0] * 4 + [-1.5] * 2, 0.8)):
        P = poly_from_roots(roots)
        x = amp * rng.uniform(-1, 1, size=14)
        x[4], x[5] = 1.3, 0.9                                    # forces eigenvalues above 2
        p, q = 1 + x[0::2] / 2, x[1::2]
        n = 1500
        d, e = np.zeros(2 * n), np.ones(2 * n - 1)
        d[n:n + 7] = q
        e[n - 1:n + 6] = p
        from scipy.linalg import eigvalsh_tridiagonal
        ev = eigvalsh_tridiagonal(d, e)
        ev = ev[np.abs(ev) > 2 + 1e-9]
        F = 0.0
        for y in ev:
            t, w = np.polynomial.legendre.leggauss(60)
            et = np.arccosh(abs(y) / 2)
            s = et * (t + 1) / 2
            F += (w * 4 * np.sinh(s)**2 * P(np.sign(y) * 2 * np.cosh(s))).sum() * et / 2
        N = 200000
        ph = np.pi * (np.arange(N) + 0.5) / N
        um, u = np.exp(1j * ph), np.ones(N, complex) / p[0]     # u_n = e^{-i n ph} for n <= -1, and p_0 u_0 = 1
        pp, qq = np.append(p, 1.0), q
        for k in range(7):                                       # p_{k+1}u_{k+1} = (2cos-q_k)u_k - p_k u_{k-1}
            um, u = u, ((2 * np.cos(ph) - qq[k]) * u - pp[k] * um) / pp[k + 1]
        # u_n = a e^{-inph} + b e^{inph} for n >= 6 : values at n = 6, 7
        a = (um * np.exp(1j * 7 * ph) - u * np.exp(1j * 6 * ph)) / (np.exp(1j * ph) - np.exp(-1j * ph))
        I = (P(2 * np.cos(ph)) * 4 * np.sin(ph)**2 * np.log(np.abs(a))).mean()
        print("   eigenvalues outside [-2,2]:", np.round(ev, 4), " local sum %.10f, spectral side %.10f" % (H_line(x, P), I + F))

    print("(L3) decoupling (Lemma 8, Proposition 9): x = Gamma(alpha)+r, r = eps^3 (R0(eps j)+(-1)^j Rpi(eps j)), eigenvalues allowed.")
    print("     [H_A(x) - H(alpha)/2 - Q_A(r)]/H(alpha)/2 for eps = .04, .02, .01, .005; should tend to 0 also in the resonant cases")
    env = lambda s, k: (0.9 + 0.5j * k * s) * np.exp(-s**2 / 2 + 1j * (0.4 * k * s + 0.3 * s**2))
    for name, ths in (("3 theta = pi", (np.pi / 3,)), ("3 theta = 2 pi", (2 * np.pi / 3,)), ("2 theta_1+theta_2 = pi", (0.7, np.pi - 1.4)), ("no resonance", (1.0,))):
        P = poly_from_roots([2 * np.cos(t) for t in ths for _ in range(4)])
        out, inter = [], []
        for eps in (0.04, 0.02, 0.01, 0.005):
            L = 2 * int(8 / eps)
            n = np.arange(-L // 2, L // 2)
            al = eps * sum(2 * np.real(env(eps * n, k + 1) * np.exp(1j * t * n)) for k, t in enumerate(ths))
            G = Gamma(al)
            j = np.arange(len(G)) - L // 2
            r = eps**3 * (3 * np.exp(-(eps * j)**2 / 2) * np.cos(0.5 * eps * j) + (-1.0)**j * 2 * np.exp(-(eps * j - .5)**2 / 2))
            h = H_line(G, P)
            QA = 0.5 * (P(2.0) * np.sum((eps**3 * 3 * np.exp(-(eps * j)**2 / 2) * np.cos(0.5 * eps * j))**2) + P(-2.0) * np.sum((eps**3 * 2 * np.exp(-(eps * j - .5)**2 / 2))**2))
            out.append((H_line(G + r, P) - h - QA) / h)
            inter.append(QA / h)
        print("   %-24s" % name, np.round(out, 5), "  (Q_A(r)/(H(alpha)/2) = %.3f)" % inter[-1])
