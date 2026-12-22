# Curated by Paata Ivanisvili
# Paper audit 1. Sections 5.3-5.5: F_n computed from the recursion (5.9) (n = 2: trunk, 2 children, 4 grandchildren), 60 digits; compared with
#   Lemma 5.7(b): F_(e) = q_e e^{zeta^2/2} (P_lambda(w)+eta^), zeta = p_j+w/g_j, for the trunk and for both children;
#   Lemma 5.7(a): F = A_e^0 (1+h) in the corridors, |h| <= C_2 (e^{-g_j x}+e^{-g_j (p_j-x)/2});
#   Lemma 5.7(c): F = q_0 e^{zeta^2/2}(w e^w + eta^_0) near the zero a.
import random
from mpmath import mp, mpf, mpc, exp, sqrt, erfc, cos, log
mp.dps = 60; random.seed(4)
Phi = lambda z: erfc(-z/sqrt(mpf(2)))/2
r = mpf(2)**(-mpf(1)/10)
def bracket(a, b, z):                                             # Phi(b-z)-Phi(a-z), both forms are the same number
    return Phi(b-z)-Phi(a-z) if z.real >= 0 else Phi(z-a)-Phi(z-b)
for G, mu in ((6, 900), (12, 3000), (24, 12000)):
    n = 2; g = [G*mpf(2)**(mpf(j)/10) for j in range(n+2)]; muj = [mu*mpf(2)**(mpf(3*j)/10) for j in range(n+1)]
    H = {-1: mpf(0), -2: mpf(0)}; L = {}
    for j in range(n+1): L[j] = H[j-2]+muj[j]; H[j] = H[j-2]+L[j]
    ell = {j: L[j]-g[j] for j in L}; p = {j: L[j]-2*g[j] for j in L}
    lam = {k: mpf(random.uniform(-.01, .01)) for k in ('', '+', '-')}
    def E(j, z): return exp(z*z/2+g[j]*z)*bracket(-3*g[j+1], ell[j], z)*(z/p[n] if j == n else 1)
    def c(j, s): return exp(g[j]*ell[j]+3*g[j]**2-s*2j*g[j]*g[j-1])
    def F(j, z, key):
        if j == 0: return E(0, z)
        t = exp(z*L[j]-L[j]**2/2); l = lam[key]
        return E(j, z)+exp(l)*c(j, 1)*F(j-1, -1j*(z-L[j]), key+'+')*t+exp(-l)*c(j, -1)*F(j-1, 1j*(z-L[j]), key+'-')*t
    def P(w, l): return exp(w)+exp(l)*exp((4-1j*r)*w)+exp(-l)*exp((4+1j*r)*w)
    def size(w): return abs(exp(w))+abs(exp((4-1j*r)*w))+abs(exp((4+1j*r)*w))
    pts = [mpc(random.uniform(-4, 4), random.uniform(-3, 3)) for _ in range(60)]
    eb = max(abs(F(n, p[n]+w/g[n], '')*exp(-(p[n]+w/g[n])**2/2-g[n]*p[n])-P(w, lam['']))/size(w)/(1+abs(w)**2)*g[n]**2 for w in pts)
    out = []
    for s in (1, -1):                                             # frame of the child: zeta_n = L_n + s i zeta_e
        key = '+' if s == 1 else '-'; q = exp(s*lam[''])*c(n, s)
        Fe = lambda ze: F(n, L[n]+s*1j*ze, '')*exp(-(L[n]+s*1j*ze)*L[n]+L[n]**2/2)
        m = 0
        for w in pts:
            ze = p[1]+w/g[1]; m = max(m, abs(Fe(ze)*exp(-ze**2/2-g[1]*p[1])/q-P(w, lam[key]))/size(w)/(1+abs(w)**2)*g[1]**2)
        cor = 0; mid = 0                                          # |h| is resolved only where the bound is > 10^-50; elsewhere test |h| < 10^-50
        for k in range(400):
            Y1 = 3; b = mpf(random.uniform(0, 110)) if k % 4 else mpf(random.uniform(110, 400))
            if k % 2: x = min(Y1/g[2]+b/g[1], ell[1]/2); y = s*(mpf(random.uniform(-1, float(2*g[2]))) if x <= ell[1]/2 else 0)
            else: x = max(p[1]-3/g[1]-2*b/g[1], ell[1]/2); y = mpf(random.uniform(-1, 1))/g[1]
            ze = mpc(x, y); h = abs(Fe(ze)/(q*exp(ze**2/2+g[1]*ze))-1); bd = exp(-g[1]*x)+exp(-g[1]*(p[1]-x)/2)
            if bd > mpf(10)**-50: cor = max(cor, h/bd)
            else: mid = max(mid, h)
        out.append((m, cor, mid))
    q0 = 1/(g[n]*p[n]); w0 = [mpc(random.uniform(-4, 4), random.uniform(-4, 4)) for _ in range(40)]
    ec = max(abs(F(n, w/g[n], '')*exp(-(w/g[n])**2/2)/q0-w*exp(w)) for w in w0)
    print("G %d mu %d: Lemma 5.7(b) max |eta|/(size (1+|w|^2)) * g_j^2: trunk %s, children %s %s;  (a) max |h|/bound: %s, %s (middle: |h| < %s);  (c) max |eta_0| = %s"
          % (G, mu, mp.nstr(eb, 4), mp.nstr(out[0][0], 4), mp.nstr(out[1][0], 4), mp.nstr(out[0][1], 4), mp.nstr(out[1][1], 4), mp.nstr(max(out[0][2], out[1][2]), 2), mp.nstr(ec, 3)), flush=True)
