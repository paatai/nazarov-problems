# Curated by Paata Ivanisvili
# k-step lowering with triples (0,j,H-j), j=1..k: total = alpha |G_0|^2 + Im(conj(G_0) G_{H-k} Z).
# Solve Im Z == 0 (as a polynomial in X) for kappa_1..kappa_k; print Z, alpha.
import sympy as sp, sys
X, tau, d, s = sp.symbols('X tau d s', real=True)
H = (s + 1) / 2
De = (d + 2) / 2
def m(u):  # 4 m_u = X + (2u-1)(d-1-2u) + i tau (d-4u)
    return (X + (2*u - 1)*(d - 1 - 2*u) + sp.I*tau*(d - 4*u)) / 4
def cratio(n, base):
    """c(n)/c(base) for n-base integer, c(n)=Gamma(De-n)/Gamma(n-1)"""
    k = sp.simplify(n - base)
    r = sp.Integer(1)
    if k >= 0:
        for j in range(int(k)):          # c(base+j+1)/c(base+j) = 1/((De-base-j-1)(base+j-1))
            r = r / ((De - base - j - 1) * (base + j - 1))
    else:
        for j in range(int(-k)):         # c(base-j-1)/c(base-j) = (De-base+j)(base-j-2)
            r = r * ((De - base + j) * (base - j - 2))
    return r
def run(k):
    b = H - k
    kap = sp.symbols('kap1:%d' % (k + 1))
    conj = lambda z: sp.expand(z).subs(sp.I, -sp.I)
    def P(u0, n):  # product m_{u0} ... m_{u0+n-1}
        r = sp.Integer(1)
        for j in range(n): r = r * m(u0 + j)
        return sp.expand(r)
    # all c's relative to c(H)
    Z = P(b, k)                                         # E(0,H): c(H) Im(conj G0 G_b m_b..m_{H-1})
    alpha = sp.Integer(0)
    for j in range(1, k + 1):
        kj = kap[j - 1]
        # E(j,H-j) = c(H) Im(conj(G0 p_j) G_b P(b,k-j))
        Z += kj * conj(P(0, j)) * P(b, k - j)
        # E(H-j,0) = -c(H-j) Im(conj(G0) G_b P(b,k-j))
        Z += -kj * cratio(H - j, H) * P(b, k - j)
        # E(0,j) = c(j) |G0|^2 Im(p_j)  (c(j)/c(H) not polynomial in d for non-integer H; keep separate)
        alpha += kj * sp.Symbol('c%d' % j) * sp.expand((P(0, j) - conj(P(0, j))) / (2 * sp.I))
    Z = sp.expand(Z)
    ImZ = sp.expand((Z - conj(Z)) / (2 * sp.I))
    eqs = sp.Poly(sp.expand(ImZ / tau), X, tau).coeffs()
    sol = sp.solve(eqs, kap, dict=True)
    print('k =', k, ' number of equations', len(eqs), ' solutions', len(sol))
    for so in sol:
        for kk in kap: print('  ', kk, '=', sp.factor(so[kk]))
        ReZ = sp.factor(sp.expand(Z.subs(so) + conj(Z).subs(so)) / 2)
        print('   Z (real) =', ReZ)
        print('   alpha/|..| =', sp.factor(sp.expand(alpha.subs(so))))
    return sol
if __name__ == "__main__":
    for k in [int(a) for a in sys.argv[1].split(',')]:
        run(k)
