# Curated by Paata Ivanisvili
"""Second program, part 5: caps (13.1)-(13.4).  C(b)=sigma(cap of angular radius b); C_k(rho)=sigma{distance to a great k-sphere<=rho}."""
from consts import *
import numpy as np
from scipy.special import betainc, betaincinv
def tube(n, k, x): return (x.sin()**2).beta_lower(arb(n-1-k)/2, arb(k+1)/2, regularized=True)
@ functools.lru_cache(maxsize=None)
def lnb(n, k): return lnbeta(arb(n-1-k)/2, arb(k+1)/2)
def dtube(n, k, x): return 2*exp((n-2-k)*x.sin().log()+(k*x.cos().log() if k else 0)-lnb(n, k))
@ functools.lru_cache(maxsize=None)
def even_top(n):
    """v_1 such that for all k=1..n-2 and all volumes in [C_0(.7999),v_1] the tube about a k-sphere has boundary >= that of the pair of caps"""
    for v1 in (22, 20, 18, 15, 12, 10):
        x = .7999; xs = [x]; end = math.asin(math.sqrt(betaincinv((n-1)/2, .5, v1/100)))+1e-9
        while x < end: x = min(end, x+.0003+.001*(x-.79)); xs.append(x)
        V = [tube(n, 0, arb(t)) for t in xs]; B = [dtube(n, 0, arb(t)) for t in xs]; Vf = np.array([float(t) for t in V]); Bf = np.array([float(t) for t in B]); assert bool(V[-1] >= arb(v1)/100) and xs[-1] < 1.55; good = True
        for k in range(1, n-1):
            a, b = (n-1-k)/2, (k+1)/2; rad = np.arcsin(np.sqrt(betaincinv(a, b, Vf))); lf = float(lnb(n, k)); bd = 2*np.exp((n-2-k)*np.log(np.sin(rad))+k*np.log(np.cos(rad))-lf); i = 0
            while i < len(xs)-1 and good:          # largest j with min(bd_i,bd_j)>=B_j
                j = i+1
                while j+1 < len(xs) and min(bd[i], bd[j+1]) > Bf[j+1]*(1+1e-6): j += 1
                p, s = arb(rad[i]*(1-1e-10)), arb(min(rad[j]*(1+1e-10), 1.5707)); good = bool(tube(n, k, p) <= V[i]) and bool(tube(n, k, s) >= V[j]) and bool(dtube(n, k, p) >= B[j]) and bool(dtube(n, k, s) >= B[j]); i = j
            if not good: break
        if good: return arb(v1)/100
    return arb(0)
_tab = {}
def table(n, K):
    if (n, K) not in _tab: T = [arb(0)]+[tube(n, 0, arb(fmpq(i, K)))/2 for i in range(1, int(1.57*K)+1)]; _tab[n, K] = (T, np.array([float(t) for t in T]), [T[0]]+[b-a for a, b in zip(T, T[1:])], [1/arb(fmpq(i, K)).cos() for i in range(int(1.57*K)+1)])
    return _tab[n, K]
def set_bound(n, es, rhs, K, even):
    """upper bound of sigma{t>=r}, es=c_+/(r m_0)<1: if sigma>=f C(b), f=2 (even set, b>=.8) or 1, then rhs>=f((1-es)^2C(b)+sum_i(1-es/cos(ih))_+^2 (C(b+ih)-C(b+(i-1)h)))"""
    T, Tf, dT, sec = table(n, K); f = 2 if even else 1; top = len(T)-1
    if even: top = max(i for i in range(len(T)) if bool(2*T[i] <= even_top(n)))
    e = float(es); mm = 1
    while mm < len(sec) and e*float(sec[mm]) < 1: mm += 1
    w = np.array([(1-e*float(sec[i]))**2 for i in range(mm)]); val = lambda j: f*(w[0]*Tf[j]+float(np.dot(w[1:min(mm-1, top-j)+1], np.diff(Tf[j:j+min(mm-1, top-j)+1]))))
    a, b = (4*K//5 if even else 0), top; R = float(rhs)
    if a >= b or val(b) <= R: return arb(1)
    while b-a > 1:
        c = (a+b)//2
        if val(c) > R: b = c
        else: a = c
    ww = [low(1-es*sec[i])**2 if bool(1-es*sec[i] > 0) else arb(0) for i in range(mm)]
    for j in range(b, min(b+3, top+1)):
        if bool(f*(ww[0]*T[j]+sum((ww[i]*dT[j+i] for i in range(1, min(mm-1, top-j)+1)), arb(0))) > rhs): return hi(f*T[j])
    return arb(1)
def suffix_mass(n, P, Q, L, m0, u, v, ends, fine):
    """bounds of mu{t>=r} at the cell end points r: layers dmu<=L^-n t^{n-1}dsigma with bounds of sigma{t>=r} on a finer list of radii"""
    N = arb(n); cp = exp((u-1)*(Q if bool(u < 1) else P)/N); rhs = hi(P*mx(v, arb(0))/(N*m0)**2); R = []
    for a, b in zip(ends, ends[1:]):
        x = a; R.append((a, True))
        while True:
            x += fmpq(1, 1000) if fine and x < fmpq(6, 5) else fmpq(1, 200)
            if not (x < b-(fmpq(1, 4000) if fine else fmpq(1, 400)) and x < fmpq(29, 20)): break
            R.append((x, False))
    R.append((ends[-1], True)); c = []
    for x, _ in R:
        es = hi(cp/(arb(x)*m0)); b = arb(1)
        if bool(es < 1): b = mn(set_bound(n, es, rhs, 500, False), set_bound(n, es, rhs, 2000 if fine else 500, True))
        c.append(mn(b, c[-1]) if c else b)
    s, acc = [None]*len(R), arb(0)
    for i in range(len(R)-1, -1, -1):
        if i < len(R)-1: acc += c[i]*(arb(R[i+1][0])**(n-1)-arb(R[i][0])**(n-1))
        s[i] = mn(arb(1), (arb(R[i][0])**(n-1)*c[i]+acc)/L**n)
    return [x for x, (_, e) in zip(s, R) if e]
