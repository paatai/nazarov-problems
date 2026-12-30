# Curated by Paata Ivanisvili
# N047, paper audit 2: test of the bound claimed in step (2) of the proof of Lemma "windows" (Section 4).
# ratio = |Tsym_w - Tsym_{w_i}| / ( l1^{1-s} l2^{-s-1} (what(l1)+what(l2)) ); the text claims ratio <= C.
from mpmath import mp, mpf, exp, log, sqrt, quad
mp.dps = 450
s, a1, l, dl, Ts, L, i = mpf(2), mpf('0.9'), mpf('0.05'), mpf('0.02'), mpf(20), mpf(5), 2
T1 = Ts + (a1+l)/dl
def a(t): return a1 if t <= Ts else (-l if t >= T1 else a1 - dl*(t-Ts))
def Ia(t):
    if t <= Ts: return a1*t
    if t <= T1: return a1*t - dl*(t-Ts)**2/2
    return a1*T1 - dl*(T1-Ts)**2/2 - l*(t-T1)
om = lambda t: exp(2*Ia(t))
ai = a(i*L); omi = lambda t: om(i*L)*exp(2*ai*(t-i*L))
def Tsym(v, u, om, a):
    dot = lambda p, q: p[0]*q[0]+p[1]*q[1]
    n = lambda p: sqrt(dot(p, p)); K = lambda p: [c/n(p)**(s+1) for c in p]
    w = [v[0]-u[0], v[1]-u[1]]; tl = lambda p: -log(n(p))
    def dG(t1, t0):   # G(e^-t1)-G(e^-t0)
        pts = sorted(set([t0, t1] + [t for t in (Ts, T1) if min(t0,t1) < t < max(t0,t1)]))
        mp.dps = 40
        val = sum(quad(lambda t: exp((s-1)*t)*(1-a(t))*om(t), [pts[j] + (pts[j+1]-pts[j])*k/20 for k in range(21)]) for j in range(len(pts)-1))
        mp.dps = 450
        return val if t1 > t0 else -val
    def Tt(v, u, w):
        r = -om(tl(w))*dot(K(v), K(w)) - n(v)**(-s-1)*dG(tl(w), tl(u))
        return r - (a(tl(u))*om(tl(u))*dot(K(u), K(v)) if n(v) < n(u) else 0)
    return (Tt(v, u, w) + Tt(u, v, [-w[0], -w[1]]))/2
print("t1=log(1/l1)   w_i(l1)/w(l1)      ratio")
for t1 in [12, 15, 20, 40, 60, 80, 120, 200, 400]:
    l1 = exp(-mpf(t1)); v = [exp(-mpf(10)), mpf(0)]; c = mpf('0.3'); u = [v[0]+l1*c, l1*sqrt(1-c*c)]
    A, B = Tsym(v, u, om, a), Tsym(v, u, omi, lambda t: ai)
    l2 = min(v[0], sqrt(u[0]**2+u[1]**2))
    bound = l1**(1-s)*l2**(-s-1)*(om(mpf(t1)) + om(-log(l2)))
    print(f"{t1:6d}      {mp.nstr(omi(mpf(t1))/om(mpf(t1)), 5):>12}   {mp.nstr(abs(A-B)/bound, 5):>12}")
