# Curated by Paata Ivanisvili
# Hostile audit of constructor_A3.md, Theorem F and Remark 2. A = (x - 2 cos w)^6 (1.3 + 0.2 x), one zero of multiplicity 6 (m = 3).
# Slow wave alpha_n = 2 Re(z(n) e^{iwn}), z(t) = L^{-4/3} f(t/L), f complex; then |z|^4/L dominates |z'''|^2 and |z|^6.
# H_A from its definition (density, 40 digits). Compared: x = Gamma(alpha); x = y + Q(y) with the full symbol (R exact to order M-1 = 2);
# the same with R exact only to order 0 and to order 1; x = y + B (pointwise correction of A2); x = y; y = Gamma_1 alpha.
# Printed: H_A(x) / (D sum ||z_w'''||^2 + ||alpha||_6^6). Theorem F needs: bounded for the first two.
import numpy as np, mpmath as mp
from math import comb
mp.mp.dps = 40
def dens(x, off, Phi, a0):                                              # x: dict-like array on sites j0..; returns sum of the density
    n0 = off // 2; N = len(x) // 2 + 2 * len(Phi) + 4; pad = len(Phi) + 2
    dq = np.array([mp.mpf(0)] * N, object); dp = dq.copy()              # p_n = 1 + dp_n couples n-1 and n
    for i, v in enumerate(x):
        j = off + i
        if j % 2: dq[(j - 1) // 2 - n0 + pad] = v
        else: dp[j // 2 - n0 + pad] = v / 2
    def times(F, sub, dia, sup):                                        # F[k][n] = M_{n,n+k}; right product with a tridiagonal matrix
        G = {}
        for k in range(-len(Phi), len(Phi) + 1):
            t = 0
            if k - 1 in F: t = t + F[k - 1] * _sh(sup, k)               # M_{n,n+k-1} T_{n+k-1,n+k}, T_{l-1,l} = sup[l]
            if k in F and dia is not None: t = t + F[k] * _sh(dia, k)
            if k + 1 in F: t = t + F[k + 1] * _sh(sub, k + 1)           # M_{n,n+k+1} T_{n+k+1,n+k}, T_{l,l-1} = sub[l]
            if not isinstance(t, int): G[k] = t
        return G
    one = np.array([mp.mpf(1)] * N, object); zero = one * 0
    P0 = {0: one * Phi[-1]}; G = {}                                     # P0 = P(J_0), G = P(J) - P(J_0)
    for c in Phi[-2::-1]:
        A1 = times(G, one + dp, dq, one + dp) if G else {}
        A2 = times(P0, dp, dq, dp); G = {k: A1.get(k, zero) + A2.get(k, zero) for k in set(A1) | set(A2)}
        P0 = times(P0, one, None, one); P0[0] = P0.get(0, zero) + c
    s = slice(len(Phi) // 2, N - len(Phi) // 2)
    return sum(G[0][s]) - a0 * sum(mp.log(1 + d) for d in dp)
def _sh(v, k):
    w = np.array([mp.mpf(0)] * len(v), object)
    if k == 0: return v
    if k > 0: w[:-k] = v[k:]
    else: w[-k:] = v[:k]
    return w
def setup(w):
    x0 = 2 * mp.cos(w); A = [mp.mpf("1.3"), mp.mpf("0.2")]
    for _ in range(6): A = [(-x0 * A[i] if i < len(A) else 0) + (A[i - 1] if i else 0) for i in range(len(A) + 1)]
    m = lambda j: mp.mpf(2 * comb(j, j // 2) // (j // 2 + 1)) if j % 2 == 0 else mp.mpf(0)
    d = [mp.mpf(0)] + A
    for k in range(1, len(A)):
        for i in range(k): d[i] -= A[k] * m(k - 1 - i)
    return A, [mp.mpf(0)] + [c / (i + 1) for i, c in enumerate(d)], sum(c * m(k) for k, c in enumerate(A))
def Rcoef(w, order, K=6):                                               # real rho_k, k = 0..K-1, R(e^{i phi}) s(phi) = 1 + O(xi^{order+1}) at w
    s = lambda p: mp.exp(-1j * p) - mp.exp(-3j * p); ts = mp.taylor(lambda p: 1 / s(p), w, order); M = mp.matrix(2 * (order + 1), K); b = mp.matrix(2 * (order + 1), 1)
    for o in range(order + 1):
        for k in range(K):
            c = (1j * k) ** o * mp.exp(1j * k * w) / mp.factorial(o); M[2 * o, k], M[2 * o + 1, k] = mp.re(c), mp.im(c)
        b[2 * o], b[2 * o + 1] = mp.re(ts[o]), mp.im(ts[o])
    y = mp.lu_solve(M * M.T, b); return M.T * y                         # minimal norm solution
if __name__ == "__main__":
    w = mp.mpf("1.1"); A, Phi, a0 = setup(w); D = 4 * mp.sin(w) ** 2 * (2 * mp.sin(w)) ** 6 * (mp.mpf("1.3") + mp.mpf("0.2") * 2 * mp.cos(w))
    f = lambda t: (mp.mpf("0.8") + mp.mpc(0, "0.7") * t) * mp.exp(-t * t / 2)
    f3 = lambda t: mp.diff(f, t, 3)
    I3 = mp.quad(lambda t: abs(f3(t)) ** 2, [-9, -3, 0, 3, 9])
    print("    L    Gamma(a)   Q order 2   Q order 1   Q order 0   pointwise B    y alone")
    for L in (16, 32, 64, 128):
        amp = mp.mpf(L) ** (-mp.mpf(4) / 3); T = 7 * L + (7 * L) % 2; ns = range(-T, T + 1)
        Z = np.array([amp * f(mp.mpf(n) / L) for n in ns], object); E = np.array([mp.expj(w * n) for n in ns], object)
        al = np.array([2 * mp.re(z * e) for z, e in zip(Z, E)], object); p = 16
        ext = lambda v: np.concatenate([[mp.mpf(0)] * p, v, [mp.mpf(0)] * p]); a = ext(al); off = -T - p; js = np.arange(off, off + len(a))
        sh = lambda v, k: _sh(v, k); ev = (js % 2 == 0)
        y = sh(a, -1) - sh(a, -3); g2 = lambda u: np.where(ev, -sh(u, -2) ** 2 - (sh(u, -1) + sh(u, -3)) ** 2 / 4, -sh(u, -2) * (sh(u, -1) + sh(u, -3)))
        r1 = (1 - sh(a, -3)) * (1 - sh(a, -2) ** 2) * (1 + sh(a, -1))
        G = np.where(ev, np.array([2 * (mp.sqrt(v) - 1) for v in r1], object), (1 - sh(a, -2)) * sh(a, -1) - (1 + sh(a, -2)) * sh(a, -3))
        q = lambda o: g2(sum(rho * sh(y, k) for k, rho in enumerate(Rcoef(w, o))))
        ze = np.concatenate([[mp.mpc(0)] * p, Z * E, [mp.mpc(0)] * p]); xi = sh(ze, -1) - sh(ze, -3)
        c, t = mp.cot(w / 2), mp.tan(w / 2); im = np.array([mp.im(v) for v in xi], object)      # sum over +-w of cot(w/2) xi = 2i cot(w/2) Im xi
        Bp = (-(2 * c * im) ** 2 + np.where(ev, 1, -1) * (-(2 * t * im) ** 2)) / 8
        den = 2 * D * amp ** 2 * I3 / mp.mpf(L) ** 5 + sum(abs(v) ** 6 for v in al)
        print(f"{L:5d} " + " ".join(f"{float(dens(x, off, Phi, a0) / den):11.4f}" for x in (G, y + q(2), y + q(1), y + q(0), y + Bp, y)), flush=True)
