# Curated by Paata Ivanisvili
# Lemma 6.2 and Step 2 of Section 6.3 against the exact Martin function of two intervals (mpmath, elliptic-type integrals). Evidence only.
import mpmath as mp, random
mp.mp.dps = 25; random.seed(6)
def setup(q, k):                                                      # origin = centre of the gap
    a1, b1, a2, b2 = -(1-q)-k/2, -k/2, k/2, q+k/2; R = lambda x: abs((x-a1)*(x-b1)*(x-a2)*(x-b2)); c, r = (a2+b2)/2, (b2-a2)/2
    # u' = -(x-xi1)(x-xi2)/sqrt|R| on [a2,b2]; xi1+xi2 = (a1+b1+a2+b2)/2 from the expansion at infinity (theta = z+O(1/z)); the product from the integral over [a2,b2]
    s = (a1+b1+a2+b2)/2; w = lambda x: 1/mp.sqrt(abs((x-a1)*(x-b1))); f = lambda g: mp.quad(lambda t: g(c+r*mp.cos(t))*w(c+r*mp.cos(t)), mp.linspace(0, mp.pi, 7))
    sub = lambda g: mp.quad(lambda v: g(k/2+v**2)*2/mp.sqrt((q-v**2)*((k/2+v**2)-a1)*(k+v**2)), [0, mp.sqrt(min(k, q/2)), mp.sqrt(q/2)])+mp.quad(lambda v: g(b2-v**2)*2/mp.sqrt((q-v**2)*((b2-v**2)-a1)*(b2-v**2-b1)), [0, mp.sqrt(q/2)])
    m0, m1, m2 = (sub(lambda x, j=j: x**j) for j in range(3)); P = (s*m1-m2)/m0; xi2 = (s+mp.sqrt(s*s-4*P))/2; poly = lambda x: x*x-s*x+P
    def u(x):
        if x >= b2: return mp.mpf(0)
        return mp.quad(lambda v: poly(b2-v**2)*2/mp.sqrt((q-v**2)*((b2-v**2)-a1)*(b2-v**2-b1)), [0, mp.sqrt(b2-x)/2, mp.sqrt(b2-x)]) if b2-x < q*.999999 else mp.mpf(0)
    return u, xi2, b2
a = lambda D: 2*mp.sqrt(D*(1+D))/(1+2*D); m1 = m2 = m3 = mst = mp.mpf(9); ctl = mp.mpf(9)
for i in range(160):
    q = mp.mpf(random.uniform(.01, .5)); tau = mp.mpf(10)**random.uniform(-1, 5); k = q/tau
    if k >= .5: continue
    u, xi, R = setup(q, k); n = u(xi); L = 2*mp.asinh(mp.sqrt(2*tau+1)); Us = mp.sqrt(q*(1-q+k)); U = lambda x: mp.sqrt((1-q+k/2+x)*(R-x)); m1 = min(m1, q/(2*a(k))-n)
    for x in [xi]+[k/2+(R-k/2)*random.random()**p for p in (1, 1, 3, 3)]:
        d = U(x)-Us/L*mp.acosh(R/x)-u(x); m2 = min(m2, d); ctl = min(ctl, U(x)-1.6*Us/L*mp.acosh(R/x)-u(x))
    if tau >= 1000: c = min(mp.mpf('.09'), 1.3/L); mst = min(mst, (U(k/2)-n)/Us-c, (U(max(xi, R/4))-n)/Us if xi > R/4 else 9)
print('Lemma 6.2: min(n_1 - n) = %s, min of U - (U_*/Lambda) arcosh(R/x) - u_Sigma = %s; control (factor 1.6): %s' % tuple(mp.nstr(v, 4) for v in (m1, m2, ctl)))
print('Step 2 of Section 6.3 at x = k/2: min((U - u^)/U_* - c) = %s' % mp.nstr(mst, 4))
