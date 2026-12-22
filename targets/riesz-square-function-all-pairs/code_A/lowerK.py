# Curated by Paata Ivanisvili
# k-step lowering with all triples (i,j,H-i-j), 0<=i<j, i+j<=K.  Base b=H-k.  G_{b-r} = G_b / (m_{b-1}...m_{b-r}).
# total = alpha |G_0|^2 + Im(conj(G_0) G_b Z) ;  Zp = Z * prod_{r=1}^{K-k} |m_{b-r}|^2 (polynomial).
# Solve Im Zp == 0; report the solution space, and evaluate Re Zp, alpha numerically.
import sympy as sp, sys, itertools
X, tau, d, s = sp.symbols('X tau d s', real=True)
H = (s + 1) / 2
De = (d + 2) / 2
def m(u):
    return (X + (2*u - 1)*(d - 1 - 2*u) + sp.I*tau*(d - 4*u)) / 4
def conj(z): return sp.expand(z).subs(sp.I, -sp.I)
def cH(n):
    """c(n)/c(H) for n = H - r (r integer >= 0): c(H-r)/c(H) = prod_{j=0}^{r-1} (De-H+j)(H-j-2)"""
    r = sp.nsimplify(sp.simplify(H - n))
    out = sp.Integer(1)
    for j in range(int(r)): out = out * (De - H + j) * (H - j - 2)
    return out
def setup(k, K):
    b = H - k
    den = sp.Integer(1)
    for r in range(1, K - k + 1): den = den * sp.expand(m(b - r) * conj(m(b - r)))
    den = sp.expand(den)
    def Gb_ratio(u):
        """G_u / G_b for u = b + a (a integer, may be negative), times den (to clear denominators)"""
        a = int(sp.nsimplify(sp.simplify(u - b)))
        if a >= 0:
            r = sp.Integer(1)
            for j in range(a): r = r * m(b + j)
            return sp.expand(r * den)
        # G_{b-|a|} = G_b / (m_{b-1}...m_{b-|a|})  ->  * den = G_b * conj(m..)*prod of other |m|^2
        r = sp.Integer(1)
        for j in range(1, -a + 1): r = r * conj(m(b - j))
        for j in range(-a + 1, K - k + 1): r = r * m(b - j) * conj(m(b - j))
        return sp.expand(r)
    def p(i):
        r = sp.Integer(1)
        for j in range(i): r = r * m(j)
        return sp.expand(r)
    trip = [(i, j) for i in range(0, K + 1) for j in range(i + 1, K + 1) if i + j <= K]
    kap = sp.symbols('k_%s' % ' k_'.join('%d%d' % t for t in trip)) if len(trip) > 1 else (sp.Symbol('k_%d%d' % trip[0]),)
    Zp = Gb_ratio(H)                     # E(0,H): c(H) Im(conj(G0) G_H)
    alpha = sp.Integer(0)
    for (i, j), kk in zip(trip, kap):
        w = H - i - j
        # E(i,j) (both class 0): c(i+j)|G0|^2 Im(conj(p_i) p_j) -> alpha (keep c(i+j) symbolic)
        alpha += kk * sp.Symbol('c%d' % (i + j)) * sp.expand((conj(p(i)) * p(j) - p(i) * conj(p(j))) / (2 * sp.I))
        # E(j,w) = c(H-i) Im(conj(G_j) G_w) = c(H-i) Im(conj(G0) G_b conj(p_j) Gb_ratio(w)/den)
        Zp += kk * cH(H - i) * conj(p(j)) * Gb_ratio(w)
        # E(w,i) = c(H-j) Im(conj(G_w) G_i) = -c(H-j) Im(conj(G_i) G_w)
        Zp += -kk * cH(H - j) * conj(p(i)) * Gb_ratio(w)
    Zp = sp.expand(Zp)
    return trip, kap, Zp, alpha, den
if __name__ == "__main__":
    k = int(sys.argv[1]); K = int(sys.argv[2])
    trip, kap, Zp, alpha, den = setup(k, K)
    ImZ = sp.expand((Zp - conj(Zp)) / (2 * sp.I))
    eqs = [e for e in sp.Poly(sp.expand(ImZ / tau), X, tau).coeffs()]
    print('triples', trip, ' #eqs', len(eqs))
    sol = sp.solve(eqs, kap, dict=True)
    print('solutions:', len(sol))
    for so in sol:
        free = [kk for kk in kap if kk not in so]
        print(' free parameters:', free)
        for kk in kap:
            if kk in so: print('  ', kk, '=', sp.factor(so[kk]))
        import pickle
        pickle.dump((trip, [str(x) for x in kap], {str(a): str(b) for a, b in so.items()}, str(sp.expand(Zp)), str(alpha), str(den)), open('lowerK_%d_%d.pkl' % (k, K), 'wb'))
