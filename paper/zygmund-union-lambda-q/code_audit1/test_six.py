# Curated by Paata Ivanisvili
# Exact test of Section 5 (Proposition 1.3) of paper/zygmund-union-lambda-q (audit 1): integers, no floating point in the counts.
import sys, itertools
from collections import Counter
from fractions import Fraction
def run(p, choice):
    half = range(1, (p-1)//2+1)
    C = [c if choice(c) else p-c for c in half]; N = len(C)
    V = {c: [(s, (c*s-3*s*s) % p, (c*s*s-2*s**3) % p) for s in range(p)] for c in range(p)}
    U = {c: [(-t % p, (c*t+3*t*t) % p, (c*t*t+2*t**3) % p) for t in range(p)] for c in range(p)}
    assert all(set(U[c]) == {tuple(-x % p for x in v) for v in V[-c % p]} for c in range(p))
    S = {(x, y, (x*y+x**3) % p) for x in range(p) for y in range(p)}
    rep = Counter(tuple((a-b) % p for a, b in zip(v, u)) for c in C for v in V[c] for u in U[c])
    assert set(rep) == S and N-1 <= min(rep.values()) and max(rep.values()) <= 2*N
    psi = lambda z: z[0]+8*p*z[1]+64*p*p*z[2]
    T = 2**12*p**3
    A = [[4**i*T+psi(v) for v in V[c]] for i, c in enumerate(C, 1)]
    B = [[4**(N+2)*T+4**i*T+psi(u) for u in U[c]] for i, c in enumerate(C, 1)]
    Af = [a for P in A for a in P]; Bf = [b for P in B for b in P]
    assert max(psi(v) for c in C for v in V[c]) < 2**7*p**3 and len(set(Af)) == N*p == len(set(Bf)) and max(Af) < min(Bf)
    for X in (Af, Bf):                                   # B_2-property
        d = set()
        for a, b in itertools.permutations(X, 2):
            assert a-b not in d; d.add(a-b)
    r3 = 0
    if p <= 13:                                          # ordered sums of three elements
        for X in (Af, Bf):
            cnt = Counter(a+b for a in X for b in X); c3 = Counter()
            for a in X:
                for s, m in cnt.items(): c3[a+s] += m
            r3 = max(r3, max(c3.values())); del c3
        assert r3 <= 36
    m = Counter(a-b for P, Q in zip(A, B) for a in P for b in Q)
    g2 = Fraction(sum(x*x for x in m.values()), 4*p*p*N*N); mx = Fraction(max(m.values()), 2*p*N)
    assert mx <= Fraction(1, p) and g2 >= Fraction(1, 64) and g2 >= Fraction((N-1)**2, 32*N*N)
    full = Counter(a-b for a in Af for b in Bf)          # multiplicities for the remark after the proof
    inside = max(Counter(a-b for a in P for b in Q).most_common(1)[0][1] for P, Q in zip(A, B))
    diffc = Counter(a-b for i, P in enumerate(A) for j, Q in enumerate(B) if i != j for a in P for b in Q)
    return dict(p=p, N=N, rep=(min(rep.values()), max(rep.values())), sums3=r3, g2=float(g2), maxcoef_times_p=float(mx*p), inside=inside, different=max(diffc.values()))
for p in (11, 13, 17, 19):
    print(run(p, lambda c: True))
print(run(11, lambda c: c % 2 == 0)); print(run(13, lambda c: c in (1, 4, 5)))
