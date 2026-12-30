# Curated by Paata Ivanisvili
# Hostile audit of n129_C5, Theorems 2.1 and 3.1, own program (Arb).
import sys, random, math
sys.path.insert(0, '/tmp/pylib')
from flint import arb, acb, acb_mat, arb_mat, ctx
import mpmath as mp
ctx.prec = 1500
I1 = acb(0, 1)
rnd = random.Random(int(sys.argv[1]))
def vec(lam, T):
    """coefficients of the function of H_lam (dim = len(T)+1) that vanishes on T"""
    n = len(lam)
    if n == 1: return [acb(1)]
    E = [[(I1*l*t).exp() for l in lam] for t in T]; c = []
    for j in range(n):
        d = acb_mat([[E[k][i] for i in range(n) if i != j] for k in range(n-1)]).det(); c.append(d if j % 2 == 0 else -d)
    return c
ev = lambda lam, c, x, d=0: sum((a*(I1*l)**d*(I1*l*x).exp() for l, a in zip(lam, c)), acb(0))
def sym(m, S):
    n = m+1; h = n//2; a = sorted(rnd.random() for _ in range(h-1))+[1.0]
    l = [arb(-u)*S/2 for u in a]+([arb(0)] if n % 2 else [])+[arb(u)*S/2 for u in a]
    return sorted(l, key=float)
# Theorem 2.1
for sp in (0.5, 1.0, 2.0, 3.5):
    e1 = e2 = 0; mono = pos = tot = neg = 0
    for t in range(60):
        m = rnd.randint(1, 8); S = arb(sp*m); lam = sym(m, S); T = sorted(rnd.random() for _ in range(m)); T = [arb(u) for u in T]
        q = vec(lam, T); s = arb(0); ok = True
        for k in range(m):
            Tk = [u for i, u in enumerate(T) if i != k]; pk = vec(lam[:-1], Tk)       # frequencies without S/2
            f = ev(lam, q, T[k], 1)/ev(lam[:-1], pk, T[k])
            xs = [arb(j)/9+arb('.00137') for j in range(9)]; R = [f*ev(lam[:-1], pk, x)/ev(lam, q, x) for x in xs]
            om = -R[0].imag; s += om
            e1 = max(e1, max(float(abs(r.imag+om)/(1+abs(om))) for r in R))
            tot += 1; neg += om < 0
            # increasing theta on J: cot theta = Re R/omega decreases between the poles; check derivative of theta = -d(cot)/(1+cot^2) > 0
            h = arb('1e-60')
            for x in xs:
                g = lambda y: (f*ev(lam[:-1], pk, y)/ev(lam, q, y)).real/om
                dth = -(g(x+h)-g(x-h))/(2*h)/(1+g(x)**2); mono += not (dth*(1 if om > 0 else 1) > 0)
        e2 = max(e2, float(abs(s-S/2)/S))
    print('Theorem 2.1, S = %.1f m: Im R_k constant up to %.1e, sum omega_k-S/2: %.1e, omega_k < 0: %d of %d, theta_k not increasing at %d points' % (sp, e1, e2, neg, tot, mono), flush=True)
# Theorem 3.1
mp.mp.dps = 40
worst = 0; mn = 9
for t in range(60):
    m = rnd.randint(1, 13); n = m+1; N = n//2; nu = mp.mpf(N)-mp.mpf(1)/2; lam = sym(m, arb(2)); lamf = [float(l) for l in lam]
    w = []
    for j in range(n):
        p = acb(1)
        for l in range(n):
            if l != j: p *= I1*(lam[j]-lam[l])
        w.append(1/p)
    j1 = mp.besseljzero(nu, 1)
    for x in (.3*float(j1), .7*float(j1), .97*float(j1)):
        g = sum((a*(I1*l*arb(x)).exp() for l, a in zip(lam, w)), acb(0)).real
        phi = float(g*math.factorial(m)/arb(x)**m)
        # E J~(x^2 U) by the divided difference in u: E f^{(M)}(sum tau u)/M! ... checked by the series of moments of U (Dirichlet): E U^k = h_k(u)/binom
        us = [l*l for l in lamf[:N]]+([0.0] if n % 2 else []); Mn = len(us)
        hk = [1.0]+[0.0]*60
        for u in us:
            for k in range(1, 61): hk[k] += u*hk[k-1]
        ser = mp.mpf(0)
        for k in range(61):
            EU = hk[k]/mp.binomial(Mn-1+k, k); ser += (-mp.mpf(x)**2/4)**k*mp.gamma(nu+1)/(mp.factorial(k)*mp.gamma(nu+1+k))*EU
        worst = max(worst, abs(float(ser)-phi)); mn = min(mn, phi)
    assert float(j1) > math.sqrt(float(nu*(nu+2))) and float(nu*(nu+2)) >= N*N
print('Theorem 3.1: |phi-E J~(x^2U)| <= %.1e, smallest phi for x <= .97 j/mu: %.3e > 0' % (worst, mn))
