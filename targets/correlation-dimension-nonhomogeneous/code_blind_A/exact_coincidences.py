"""Exact rational check of the coincidence counts behind Lemma 2 and inequality (2) of the report."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

print("Lemma 2: number of pairs (u,v) in {1,2}^n x {1,2}^n with the same e = eps(u)+eps(v)")
for n in (1, 2, 3, 4, 5):
    pts = [sum(F(2*e, 3**(j+1)) for j, e in enumerate(u)) for u in product((0, 1), repeat=n)]
    c = Counter(a+b for a in pts for b in pts)
    vals = sorted(c)
    gaps = {b-a for a, b in zip(vals, vals[1:])}
    print("  n=%d distinct sums %d = 3^n: %s; all neighbours at distance 2*3^-n: %s; sum of squares %d = 6^n: %s; sum of cubes = 10^n: %s"
          % (n, len(c), len(c) == 3**n, gaps == {F(2, 3**n)}, sum(v*v for v in c.values()), sum(v*v for v in c.values()) == 6**n, sum(v**3 for v in c.values()) == 10**n))

print("Theorem 3: coincidences X(w,eps)+Y(eta) = X(w,eps')+Y(eta') for w with S_n(w)=0")
def Z(n):
    st = {0: F(1)}
    for i in range(n):
        new = {}
        for h, w in st.items():
            if h == 0: w *= F(3, 2)
            for d in (-1, 1): new[h+d] = new.get(h+d, F(0))+w/2
        st = new
    return st.get(0, F(0))
base = {16: F(0), 36: F(1, 4)}
for n in (2, 4, 6):
    Y = [sum(F(e, 2*24**i) for i, e in enumerate(eta)) for eta in product((0, 1), repeat=n)]
    tot = low = 0; ok = True; ratio_ok = True
    allc = Counter()
    for w in product((16, 36), repeat=n):
        if w.count(16)*2 != n: continue
        lam = [F(1)]; S = [0]
        for a in w: lam.append(lam[-1]/a); S.append(S[-1]+(1 if a == 16 else -1))
        ratio_ok &= lam[n] == F(1, 24**n)
        X = [sum(lam[i]*(base[w[i]]+F(e, 2)) for i, e in enumerate(eps)) for eps in product((0, 1), repeat=n)]
        c = Counter(a+b for a in X for b in Y)
        N = sum(v*v for v in c.values()); L = sum(1 for i in range(n) if S[i] == 0)
        lb = 6**L*4**(n-L)
        ok &= N >= lb; tot += N; low += lb
        if n <= 4: allc.update(c)
    extra = "" if n > 4 else "; coincident pairs with different type words: %d" % (sum(v*v for v in allc.values())-tot)
    print("  n=%d ratio of every word = 24^-n: %s; N(w) >= 6^L 4^(n-L) for all w: %s; sum N(w) = %d, sum of lower bounds = %d = 8^n Z_n: %s%s"
          % (n, ratio_ok, ok, tot, low, low == 8**n*Z(n), extra))
