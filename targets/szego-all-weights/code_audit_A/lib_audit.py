# Curated by Paata Ivanisvili
# Own library of the hostile auditor (N149, all weights). Written without looking at code_A/.
# Conventions: J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1}; window w=(q_0,p_1,...,q_k,p_{k+1}).
# A = monic polynomial, given by its list of real zeros (with multiplicity) in [-2,2]; d = deg A = 2k.
import numpy as np
from math import log
import numpy.polynomial.polynomial as P

def Apoly(zeros):
    c = np.array([1.0])
    for z in zeros:
        c = P.polymul(c, np.array([-float(z), 1.0]))
    return c  # coefficients, increasing powers

def catalan_moments(n):
    # moments of sqrt(4-x^2)/2pi: c_{2j}=Catalan(j)
    m = np.zeros(n + 1)
    c = 1.0
    for j in range(0, n // 2 + 1):
        m[2 * j] = c
        c = c * 2 * (2 * j + 1) / (j + 2)
    return m

class Weight:
    def __init__(self, zeros):
        self.zeros = list(zeros)
        self.A = Apoly(zeros)
        self.d = len(self.zeros)
        self.k = self.d // 2
        d = self.d
        mom = catalan_moments(3 * d + 8)
        self.nu = np.array([sum(self.A[i] * mom[i + j] for i in range(d + 1)) for j in range(d + 6)])
        self.nubar = self.nu[0]
        # Phi' = polynomial part of A(l) sqrt(l^2-4) at infinity;
        # sqrt(l^2-4) = l - 2 sum_j C_j l^{-2j-1}, C_j = Catalan numbers
        # => coefficient of l^m in Phi' : sum_i A_i * s_{m-i}, s_1=1, s_{-(2j+1)}=-2 Catalan(j)
        def s(e):
            if e == 1:
                return 1.0
            if e < 0 and (-e) % 2 == 1:
                return -2 * mom[(-e - 1)]
            return 0.0
        self.dPhi = np.array([sum(self.A[i] * s(m - i) for i in range(d + 1)) for m in range(d + 2)])

    def Aval(self, x):
        r = np.ones_like(np.asarray(x, dtype=complex if np.iscomplexobj(x) else float))
        for z in self.zeros:
            r = r * (x - z)
        return r

def moments_from_coeffs(q, p, n):
    """c_0..c_n of e_0; q=[q_0,q_1,..], p=[p_1,p_2,..] (long enough)."""
    N = n // 2 + 2
    qq = np.zeros(N); pp = np.ones(N)
    qq[:min(N, len(q))] = q[:N]
    pp[:min(N, len(p))] = p[:N]
    J = np.diag(qq) + np.diag(pp[:N - 1], 1) + np.diag(pp[:N - 1], -1)
    v = np.zeros(N); v[0] = 1.0
    vs = [v]
    for _ in range(n // 2 + 1):
        vs.append(J @ vs[-1])
    c = []
    for i in range(n + 1):
        a = i // 2; b = i - a
        c.append(vs[a] @ vs[b])
    return np.array(c)

def chi_from_moments(c):
    """log(1+sum_{n>=1} c_n u^n)=sum_{j>=0} chi_j u^{j+1}."""
    n = len(c) - 1
    L = np.zeros(n + 1)
    for m in range(1, n + 1):
        L[m] = c[m] - sum(j * L[j] * c[m - j] for j in range(1, m)) / m
    return L[1:]

def moments_from_chi(chi):
    n = len(chi)
    L = np.concatenate([[0.0], chi])
    c = np.zeros(n + 1); c[0] = 1.0
    for m in range(1, n + 1):
        c[m] = sum(j * L[j] * c[m - j] for j in range(1, m + 1)) / m
    return c

def t_window(W, q, p):
    """t(w) = -a log p_1 - l(xi), a = 2 nubar, l = sum_j Phi'_j (chi_j(sigma_0)-chi_j(sigma))."""
    n = W.d + 2
    chi = chi_from_moments(moments_from_coeffs(q, p, n))
    chi0 = chi_from_moments(catalan_moments(n)[:n + 1])
    l = float(np.dot(W.dPhi, chi0 - chi))
    return -2 * W.nubar * log(p[0]) - l

def Lambda_halfline(W, q, p):
    """Lambda_A(J) for J with finitely many non-free entries, as sum of t over windows."""
    M = max(len(q), len(p))
    k = W.k
    qq = np.concatenate([np.asarray(q, float), np.zeros(M + k + 3 - len(q))])
    pp = np.concatenate([np.asarray(p, float), np.ones(M + k + 3 - len(p))])
    return sum(t_window(W, qq[n:n + k + 2], pp[n:n + k + 2]) for n in range(M + 1))

def H_twosided(W, x, start):
    """two-sided H_A(x); x_j, j=start,... ; x_{2n}=2(p_n-1), x_{2n+1}=q_n."""
    k = W.k
    n0 = start // 2 - k - 3
    n1 = (start + len(x)) // 2 + k + 3
    def xj(j):
        i = j - start
        return x[i] if 0 <= i < len(x) else 0.0
    q = np.array([xj(2 * n + 1) for n in range(n0, n1 + k + 3)])
    p = np.array([1 + xj(2 * n + 2) / 2 for n in range(n0, n1 + k + 3)])  # p_{n+1}
    return sum(t_window(W, q[i:i + k + 2], p[i:i + k + 2]) for i in range(n1 - n0))

def FA(W, y):
    """F_A(y)=|int_{+-2}^y A sqrt(x^2-4)dx|, Gauss-Legendre after x=2cosh u."""
    s = 1.0 if y > 0 else -1.0
    if abs(y) <= 2:
        return 0.0
    U = np.arccosh(abs(y) / 2)
    g, w = np.polynomial.legendre.leggauss(60)
    u = 0.5 * U * (g + 1)
    xx = s * 2 * np.cosh(u)
    return float(np.sum(0.5 * U * w * W.Aval(xx) * 4 * np.sinh(u) ** 2))
