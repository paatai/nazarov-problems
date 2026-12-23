"""Audit 2: Lemma 2.1, (2.1)-(2.3), Lemma 3.1(ii), Lemma 3.2, with closed formulas.

For f(t)=sum_i c_i exp(-l_i t), 1/2<s<1, all norms of Section 2 are explicit:
  int_0^oo h^{-1-2s}(1-e^{-lh})(1-e^{-mh}) dh = Gamma(-2s)((l+m)^{2s}-l^{2s}-m^{2s}),
  int_0^oo t^{-2s}(1-e^{-lt})(1-e^{-mt}) dt   = Gamma(1-2s)((l+m)^{2s-1}-l^{2s-1}-m^{2s-1}).
Evidence only.  Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_spaces.py
"""
from mpmath import mp, mpf, gamma, quad, sqrt, exp, rand, matrix, linspace
import random
mp.dps = 40
random.seed(7)

def seminorm2(c, l, s):
    G = gamma(-2*s)
    return 2*sum(ci*cj/(li+lj)*G*((li+lj)**(2*s)-li**(2*s)-lj**(2*s))
                 for ci, li in zip(c, l) for cj, lj in zip(c, l))

def hardy(c, l, s):
    G = gamma(1-2*s)
    return sum(ci*cj*G*((li+lj)**(2*s-1)-li**(2*s-1)-lj**(2*s-1))
               for ci, li in zip(c, l) for cj, lj in zip(c, l))

def l22(c, l):
    return sum(ci*cj/(li+lj) for ci, li in zip(c, l) for cj, lj in zip(c, l))

def H(s): return (1-s)/(s-mpf(1)/2)**2
def cs(s): return sqrt(1+H(s)/s)
def bar2(c, l, s): return seminorm2(c, l, s)+hardy(c, l, s)/s

def apply_S(c, l, a):
    """S f for f = sum c_i e^{-l_i t}, scalar spectral value a."""
    if a > 0:
        cc, ll = [], []
        rest = mpf(0)
        for ci, li in zip(c, l):
            q = ci/(1-a*li)
            cc.append(q); ll.append(li)
            rest += ci-q
        return cc+[rest], ll+[1/a]
    b = -a
    return [ci/(1+b*li) for ci, li in zip(c, l)], list(l)

# formula check by quadrature
s = mpf('0.7'); c = [mpf(1), mpf(-2)]; l = [mpf(1), mpf(3)]
f = lambda t: sum(ci*exp(-li*t) for ci, li in zip(c, l))
q = 2*quad(lambda h: h**(-1-2*s)*sum(ci*cj/(li+lj)*(1-exp(-li*h))*(1-exp(-lj*h))
      for ci, li in zip(c, l) for cj, lj in zip(c, l)), [0, 1, 10, 100, mp.inf])
print("seminorm: closed form %s  quadrature %s" % (mp.nstr(seminorm2(c, l, s), 12), mp.nstr(q, 12)))
q = quad(lambda t: abs(f(t)-f(0))**2*t**(-2*s), [0, 1, 10, 100, mp.inf])
print("Hardy   : closed form %s  quadrature %s" % (mp.nstr(hardy(c, l, s), 12), mp.nstr(q, 12)))

print("\n s     1/D_s (sharp)   H_s (Lemma 2.1)   c_s")
for s in [mpf(x) for x in ('0.51', '0.55', '0.6', '0.7', '0.8', '0.9', '0.95', '0.99', '0.999')]:
    p = s-mpf(1)/2
    # with 1-r = v^{1/(2-2s)} the end point singularity at r = 1 disappears
    def g(v):
        w = v**(1/(2-2*s))
        return p**2 if w < mpf(10)**-25 else ((1-(1-w)**p)/w)**2
    D = quad(g, linspace(0, 1, 9))/(1-s)
    assert 1/D <= H(s)*(1+mpf(10)**-8)
    print(" %-6s %-15s %-17s %s" % (mp.nstr(s, 4), mp.nstr(1/D, 8), mp.nstr(H(s), 8), mp.nstr(cs(s), 6)))

worst = {'hardy': 0, 'Splus': 0, 'Sminus/c_s': 0, 'L2': 0, 'sup': 0, 'f0': 0, 'der': 0}
for trial in range(4000):
    s = mpf(random.uniform(0.505, 0.995))
    n = random.randint(1, 4)
    l = [mpf(10)**random.uniform(-2, 2) for _ in range(n)]
    c = [mpf(random.gauss(0, 1)) for _ in range(n)]
    f0 = sum(c)
    sn = seminorm2(c, l, s); hd = hardy(c, l, s); B = sn+hd/s; L2 = l22(c, l)
    worst['hardy'] = max(worst['hardy'], hd/(H(s)*sn))
    ell = mpf(10)**random.uniform(-2, 2)
    worst['f0'] = max(worst['f0'], abs(f0)/(ell**-0.5*sqrt(L2)+ell**(s-0.5)*sqrt(B)))
    sup = max(abs(sum(ci*exp(-li*t) for ci, li in zip(c, l))) for t in [0]+[mpf(10)**(k/4) for k in range(-12, 12)])
    worst['sup'] = max(worst['sup'], sup/(sqrt(L2)+cs(s)*sqrt(sn)))
    a = mpf(10)**random.uniform(-2, 1)
    if min(abs(1-a*li) for li in l) < mpf('1e-6'): continue
    cp, lp = apply_S(c, l, a); cm, lm = apply_S(c, l, -a)
    worst['Splus'] = max(worst['Splus'], sqrt(bar2(cp, lp, s)/B))
    worst['Sminus/c_s'] = max(worst['Sminus/c_s'], sqrt(bar2(cm, lm, s)/B)/cs(s))
    worst['L2'] = max(worst['L2'], sqrt(l22(cp, lp))/(sqrt(L2)+sqrt(a/2)*abs(f0)), sqrt(l22(cm, lm)/L2))
    d = lambda c, l: l22([-ci*li for ci, li in zip(c, l)], l)
    worst['der'] = max(worst['der'], sqrt(d(cp, lp)/d(c, l)), sqrt(d(cm, lm)/d(c, l)))
print("\nlargest quotient left side / right side over 4000 random exponential sums (must be <= 1):")
for k, v in worst.items():
    print("  %-11s %s" % (k, mp.nstr(v, 8))); assert v <= 1+mpf(10)**-15
