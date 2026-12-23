"""Hostile audit A of trace-reconstruction-order (N203): Lemmas 4.2-4.5 and the parameter bookkeeping of Section 4.7.
(a) Lemma 4.2 (b),(c),(d) and Lemma 4.3 for the negative binomial laws, by direct summation in double precision;
(b) Lemma 4.4: the counting inequality s + s(s+1)/2 log2 L < L, exactly for s <= 3000, and the choice of L;
(c) Lemma 4.5 on random sequences with exact vanishing moments (Thue-Morse blocks, shifted sums), random h;
(d) Section 4.7: with symbolic large n (only log n enters) the admissibility conditions and the final exponent are checked in logarithms
    for k = 1 .. log n/(50 log log n).  Evidence only."""
import math, random
import numpy as np
from scipy.special import gammaln
rnd = random.Random(2)
def nu(m, p, N):
    l = np.arange(N); v = np.zeros(N); q = 1-p; i = l >= m
    v[i] = np.exp(gammaln(l[i])-gammaln(m)-gammaln(l[i]-m+1)+m*math.log(p)+(l[i]-m)*math.log(q)); return v
def dS(v, S, i):
    v = np.concatenate([np.zeros(i*S), v, np.zeros(i*S)])
    for _ in range(i): v = v[S:]-v[:-S]
    return v
r = dict(b=0, c=0, d=0, phi=0)
for p in (.05, .2, .5, .8, .97):
    q = 1-p; cp = 2*q/(math.pi**2*(p*p+4*q)); Cp = (4*math.pi*cp)**-.5
    for m in (1, 2, 3, 5, 10, 40, 160, 640):
        N = int(m/p+40*math.sqrt(m*q)/p+200/p)+10; v = nu(m, p, N); assert abs(v.sum()-1) < 1e-9
        r['b'] = max(r['b'], v.max()/(Cp*m**-.5))
        k = np.argmax(v); assert np.all(np.diff(v[:k+1]) >= -1e-15) and np.all(np.diff(v[k:]) <= 1e-15)
        for S in (1, 2, 5, 12):
            for i in range(0, min(m, 12)+1):
                D = dS(v, S, i) if i else v
                r['c'] = max(r['c'], np.abs(D).sum()/(2*math.sqrt(2)*Cp*S*math.sqrt(i/m))**i if i else 0)
                if m >= 2 and i <= m/2: r['d'] = max(r['d'], np.abs(D).max()/((4*Cp*S*math.sqrt(i/m))**i*math.sqrt(3)*Cp*m**-.5))
        if m >= 2:                                  # Phi(a) = P(Bin(n-1-a,p) <= m-1); Delta Phi = nu_m(n-1-a)
            n = N; Phi = np.ones(2*N); a = np.arange(2*N)-N//2; c = np.cumsum(v)   # P(r_m > t) = P(Bin(t) <= m-1)
            t = n-1-a; Phi = np.where(t <= 0, 1.0, 1-c[np.clip(t, 0, N-1)])
            for S in (1, 2, 5):
                for i in range(1, min(int(m/2)+1, 10)+1):
                    D = Phi.copy()
                    for _ in range(i): D = D[S:]-D[:-S]
                    r['phi'] = max(r['phi'], np.abs(D).max()/(4*Cp*S*math.sqrt(i/m))**i)
print('Lemma 4.2/4.3: largest ratio of the two sides:', {k: round(float(v), 4) for k, v in r.items()}); assert max(r.values()) <= 1+1e-9
for s in range(1, 3001):
    L = math.ceil(16*s*s*math.log2(4*s)); assert s+s*(s+1)/2*math.log2(L) < L and L >= s+1
    # exact count of the values of v(A): product of (sum c^i + 1) <= product (L^(i+1)+1)
print('Lemma 4.4: counting inequality holds for s <= 3000')
w = 0
for _ in range(20000):
    j = rnd.randint(1, 5); tm = np.array([1])
    for _ in range(j): tm = np.concatenate([tm, -tm])
    L = rnd.randint(len(tm), len(tm)+20); sg = np.zeros(L)
    for _ in range(rnd.randint(1, 3)): o = rnd.randint(0, L-len(tm)); sg[o:o+len(tm)] += rnd.choice((-1, 1))*tm
    if not sg.any(): continue
    s = j; assert all(abs(np.dot(sg, np.arange(L, dtype=float)**i)) < 1e-6*L**i for i in range(s))
    h = np.cumsum(np.random.randn(L)) if rnd.random() < .5 else np.exp(-np.arange(L)*rnd.random())*rnd.random()
    d = np.diff(h, s); b = np.abs(sg).sum()*math.comb(L-2, s-1)*np.abs(d).sum()
    if s <= L-1 and b > 1e-9: w = max(w, abs(np.dot(sg, h))/b)
print('Lemma 4.5: largest ratio', round(w, 4)); assert w <= 1+1e-7
# (d) logarithmic bookkeeping
def book(ln, q):
    p = 1-q; cp = 2*q/(math.pi**2*(p*p+4*q)); Cp = (4*math.pi*cp)**-.5; C8 = 32*math.sqrt(2)*math.e*Cp; A = (34*math.e*C8)**(2/3); lln = math.log(ln); bad = []
    kmax = int(ln/(50*lln)); ks = sorted({1, 2, 3, 4, 5, 7, 8, 15, 16, kmax//3 or 1, kmax//2 or 1, kmax}); mn = 9e99
    for k in ks:
        if not 1 <= k <= kmax: continue
        b = math.ceil(math.log2(k+1)-1e-12); assert 2**b >= k+1 and 2**b-1 <= 2*k
        lK = (ln-math.log(3))/(2**b-1)-math.log(3)                       # log K (integer part neglected; factor >= 1/2)
        lpKk = math.log(p)+lK-math.log(2)-math.log(k)                    # lower bound for log(pK/k)
        ls = lpKk/3-math.log(A)-2/3*lln; ok1 = ls > math.log(2)          # s large
        lL = math.log(17)+2*(math.log(p)+lK-math.log(k))/3-2*math.log(A)-4/3*lln+math.log(2*ln)
        ok2 = lL <= lK-math.log(2); ok3 = lpKk >= math.log(64) and lpKk-math.log(32) >= math.log(2)+ls
        loss = math.log(6*(k+1))+k*math.log(3)+k*b*math.log(12)+2*ln+1      # everything that is added to -s in the exponent
        llhs = ls+math.log1p(-loss/math.exp(ls)) if ls < 600 and loss < math.exp(ls) else (ls-1e-9 if ls >= 600 else -9e99)
        ok4 = llhs >= ln/(7*k); mn = min(mn, llhs-ln/(7*k))                   # log(s - loss) >= n^{1/(7k)} in logarithms
        if not (ok1 and ok2 and ok3 and ok4): bad.append((k, ok1, ok2, ok3, ok4))
    return kmax, bad, mn
for q in (.1, .5, .9):
    last = None; e = 300.0
    while e < 1e12:
        km, bad, mn = book(e, q)
        if bad: last = (round(e), bad[0])
        e *= 1.15
    print(f'q={q}: on a geometric grid of log n in [300, 1e12] all conditions of Section 4.7 and the final inequality hold for log n > {last[0] if last else 300}'
          + (f' (last failure: k={last[1][0]}, conditions s large / L <= K / (P1) / final: {last[1][1:]})' if last else ''))
