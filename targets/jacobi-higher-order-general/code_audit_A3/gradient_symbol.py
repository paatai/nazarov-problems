# Curated by Paata Ivanisvili
# Hostile audit of constructor_A3.md, Lemma 3: the quadratic part G_2 of alpha -> grad H_A(Gamma(alpha)), computed from the definition
# (grad H_A)_{2n+1} = Phi'(J)_{nn}, (grad H_A)_{2n} = Phi'(J)_{n-1,n} - a_0/(2 p_n), J = J_0 + Gamma(alpha), and not from (9.5) of A2.
# The kernel of G_2 consists of dyadic rationals and is exact in double precision. Printed: Taylor coefficients g_{ij} of the symbols
# g^sigma at pairs of critical frequencies. Claim: g_{ij} = 0 for i < m_1 and j < m_2.
import numpy as np
from numpy.polynomial import polynomial as P
from math import comb, factorial, pi
def cat(k): return comb(2 * k, k) // (k + 1)
def mom(j): return 2.0 * cat(j // 2) if j % 2 == 0 else 0.0            # (1/pi) int t^j sqrt(4-t^2) dt
def phiprime(A):                                                       # z A(z) - (1/pi) int (A(t)-A(z))/(t-z) sqrt(4-t^2) dt
    out = np.zeros(len(A) + 1); out[1:] += A
    for k in range(1, len(A)):
        for i in range(k): out[i] -= A[k] * mom(k - 1 - i)
    return out, sum(A[k] * mom(k) for k in range(len(A)))
def gam1(n):  return {n + 1: 1.0, n + 3: -1.0}                          # Gamma_1 delta_n
def gam2(n1, n2):                                                      # coefficient of s*t (n1 != n2) or of s^2 (n1 = n2) in Gamma_2
    f = lambda j, a, b: (-a(j - 2) * b(j - 2) - 0.25 * (a(j - 1) + a(j - 3)) * (b(j - 1) + b(j - 3))) if j % 2 == 0 else \
        -0.5 * (a(j - 2) * (b(j - 1) + b(j - 3)) + b(j - 2) * (a(j - 1) + a(j - 3)))
    a, b = (lambda j: float(j == n1)), (lambda j: float(j == n2)); r = {}
    for j in range(min(n1, n2), max(n1, n2) + 5):
        v = f(j, a, b) * (1.0 if n1 == n2 else 2.0)
        if v: r[j] = v
    return r
def mat(x, N):                                                         # site n <-> index n+N//2; x_{2n} = 2(p_n-1), p_n = J_{n-1,n}
    M = np.zeros((N, N)); o = N // 2
    for j, v in x.items():
        if j % 2: n = (j - 1) // 2 + o; M[n, n] += v
        else: n = j // 2 + o; M[n - 1, n] += v / 2; M[n, n - 1] += v / 2
    return M
def kernel(A):
    pp, a0 = phiprime(A); d = len(pp) - 1; N = 2 * (d + 6); o = N // 2
    J0 = np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1); K = {0: {}, 1: {}}; R = 2 * d + 6
    for n1 in range(-R, R + 1):
        X = mat(gam1(n1), N)
        for n2 in range(n1, R + 1):
            Y, Z = mat(gam1(n2), N), mat(gam2(n1, n2), N); I = np.eye(N)
            F, Fs, Ft, Fst = pp[-1] * I, 0 * I, 0 * I, 0 * I
            for c in pp[-2::-1]:                                        # Horner with J0 + sX + tY + stZ
                F, Fs, Ft, Fst = F @ J0 + c * I, Fs @ J0 + F @ X, Ft @ J0 + F @ Y, Fst @ J0 + Fs @ Y + Ft @ X + F @ Z
            if n1 == n2: Fst = _second(pp, J0, X, Z, I)
            x1, x2 = gam1(n1), gam1(n2); z = gam2(n1, n2)
            # site 0: j = 1 (q_0) and j = 0 (p_0 = J_{-1,0}); 1/p = 1 - x/2 + x^2/4 - ...
            quad = (x1.get(0, 0) * x2.get(0, 0)) * (1.0 if n1 == n2 else 2.0) / 4 - z.get(0, 0) / 2
            K[1][(n1, n2)] = Fst[o, o]; K[0][(n1, n2)] = Fst[o - 1, o] - a0 / 2 * quad
    return K
def _second(pp, J0, X, Z, I):                                           # coefficient of s^2 of Phi'(J0 + sX + s^2 Z)
    F, F1, F2 = pp[-1] * I, 0 * I, 0 * I
    for c in pp[-2::-1]: F, F1, F2 = F @ J0 + c * I, F1 @ J0 + F @ X, F2 @ J0 + F1 @ X + F @ Z
    return F2
def taylor(K, w1, w2, sig, I, J):                                       # coefficient of xi1^i xi2^j of g^sigma at (w1,w2)
    e = 1.0 if abs(sig) < 1e-9 else -1.0; out = 0
    for par, s in ((0, 1.0), (1, e)):
        for (n1, n2), v in K[par].items():
            if v == 0: continue
            for a, b in ({(n1, n2), (n2, n1)} if n1 != n2 else {(n1, n2)}):
                a2, b2 = a - par, b - par                              # output site j = par
                out += 0.5 * s * v * (0.5 if n1 != n2 else 1.0) * np.exp(1j * (w1 * a2 + w2 * b2)) * (1j * a2) ** I * (1j * b2) ** J / factorial(I) / factorial(J)
    return out
def poly(roots, extra=(1.0,)):
    A = np.array(extra, float)
    for r, m in roots:
        for _ in range(m): A = P.polymul(A, [-r, 1.0])
    return A
if __name__ == "__main__":
    t = pi / 3
    tests = [("zeros 1 (mult 6), -1 (mult 2)", poly([(1, 6), (-1, 2)]), {t: 3, -t: 3, 2 * t: 1, -2 * t: 1}),
             ("zeros 1 (mult 6), -1 (mult 4)", poly([(1, 6), (-1, 4)]), {t: 3, -t: 3, 2 * t: 2, -2 * t: 2}),
             ("zeros 1 (mult 2), -1 (mult 8)", poly([(1, 2), (-1, 8)]), {t: 1, -t: 1, 2 * t: 4, -2 * t: 4}),
             ("zero 0.5 (mult 6), factor 2+x", poly([(0.5, 6)], (2.5, 1.0)), {np.arccos(.25): 3, -np.arccos(.25): 3})]
    for name, A, Om in tests:
        K = kernel(A); print(name); worst = 0
        for w1, m1 in Om.items():
            for w2, m2 in Om.items():
                for sig in (0.0, pi):
                    q = 2 * max(m1, m2) + 1
                    T = np.array([[abs(taylor(K, w1, w2, sig, i, j)) for j in range(q)] for i in range(q)])
                    worst = max(worst, T[:m1, :m2].max()); res = abs(np.sin(w1 + w2 + sig)) < 1e-9
                    if w1 > 0 and (res or (w1 == w2 and sig == 0)):
                        low = next((o for o in range(q) if max(T[i, o - i] for i in range(o + 1)) > 1e-6), None)
                        val = max(T[i, low - i] for i in range(low + 1)) if low is not None else 0
                        print(f"   pair ({w1:+.3f},{w2:+.3f}) sigma={sig:.2f} (m1,m2)=({m1},{m2}) {'resonant' if res else 'not resonant'}: max |g_ij|, i<m1, j<m2: {T[:m1, :m2].max():.1e}; lowest order with g_ij != 0: {low}, size {val:.3g}")
        print(f"   all pairs and sigma: max |g_ij| over i<m1, j<m2 = {worst:.1e}")
