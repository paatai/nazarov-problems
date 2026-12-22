# Curated by Paata Ivanisvili
"""Independent exact check of Theorems 1 and 2 of paper/heat-smoothing-l4.  Shares no code with code/check.py.
kappa_j is obtained by counting pairings (Lemma 3.2 by brute force), positivity by integer leading minors (Bareiss)."""
import json, sys
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial, lcm
from functools import lru_cache

def pairings(points, j):
    """all sets of j disjoint pairs"""
    if j == 0: yield (); return
    pts = list(points)
    if len(pts) < 2*j: return
    a, rest = pts[0], pts[1:]
    for i, b in enumerate(rest):
        for q in pairings(rest[:i]+rest[i+1:], j-1): yield ((a, b),)+q
    yield from pairings(rest, j)

@lru_cache(None)
def kappa_brute(j, k13, k14, k23, k24):
    # places: first k13 in S and S', then k14 in S only, k23 in S' only, k24 in none
    l = k13+k14+k23+k24
    S  = [1]*k13+[1]*k14+[0]*k23+[0]*k24
    S2 = [1]*k13+[0]*k14+[1]*k23+[0]*k24
    return sum(prod2(S, S2, pi) for pi in pairings(range(l), j))
def prod2(S, S2, pi):
    r = 1
    for x, y in pi: r *= (S[x]-S[y])*(S2[x]-S2[y])
    return r
def kappa_formula(j, k13, k14, k23, k24):
    s = 0
    for r in range(j+1):
        q = j-r
        s += (-1)**q*factorial(r)*factorial(q)*comb(k13, r)*comb(k24, r)*comb(k14, q)*comb(k23, q)
    return s

def minors_positive(M):
    n = len(M); den = 1
    for row in M:
        for x in row: den = lcm(den, x.denominator)
    A = [[int(x*den) for x in row] for row in M]; prev = 1; out = []
    for k in range(n):
        if A[k][k] <= 0: return False, out
        out.append(F(A[k][k], den**(k+1)))
        for i in range(k+1, n):
            for j in range(k+1, n): A[i][j] = (A[i][j]*A[k][k]-A[i][k]*A[k][j])//prev
        prev = A[k][k]
    return True, out

def graphs(d, D):
    """symmetric 4x4 matrices as dict of frozensets, found by filling row by row"""
    for a in range(D+1):
        for b in range(D+1-a):
            for c in range(D+1-a-b):
                if a+b+c < d: continue
                for e in range(D+1-a):
                    for f in range(D+1-a-e):
                        if a+e+f < d: continue
                        lo, hi = max(0, d-b-e, d-c-f), min(D-b-e, D-c-f)
                        for g in range(lo, hi+1):
                            yield {(0,1):a,(0,2):b,(0,3):c,(1,2):e,(1,3):f,(2,3):g}

def main(path):
    allok = True
    # Lemma 3.2 by brute force for all l <= 9
    bad = 0; cnt = 0
    for k13 in range(6):
        for k14 in range(6):
            for k23 in range(6):
                for k24 in range(6):
                    l = k13+k14+k23+k24
                    if l > 8: continue
                    for j in range(l//2+1):
                        cnt += 1; bad += kappa_brute(j,k13,k14,k23,k24) != kappa_formula(j,k13,k14,k23,k24)
    print("Lemma 3.2: %d cases with l <= 8, mismatches %d" % (cnt, bad)); allok &= bad == 0
    for c in json.load(open(path)):
        d, D = c["window"]; lam = F(c["lambda"]); A = {}
        pos = True; longest = 0
        for b in c["blocks"]:
            l, j, idx = b["l"], b["j"], [tuple(t) for t in b["I"]]
            n = len(idx); M = [[None]*n for _ in range(n)]
            for x in range(n):
                assert len(b["A"][x]) == x+1
                for y in range(x+1): M[x][y] = M[y][x] = F(b["A"][x][y]); longest = max(longest, len(b["A"][x][y]))
            good, _ = minors_positive(M); pos &= good
            # full matrix with all triples (a,b,k)
            for x, (a1,b1,k1) in enumerate(idx):
                assert a1 >= b1 and a1+b1-2*k1 == l and d <= b1 <= a1 <= D and 0 <= k1 <= b1 and 2*j <= l
                assert not (a1 == b1 and j % 2)
                for y, (a2,b2,k2) in enumerate(idx):
                    for s1 in (0,1):
                        for s2 in (0,1):
                            I = (a1,b1,k1) if s1 == 0 else (b1,a1,k1); J = (a2,b2,k2) if s2 == 0 else (b2,a2,k2)
                            A[l,j,I,J] = M[x][y]*(-1)**(j*(s1*(a1!=b1)+s2*(a2!=b2)))
        eqs = 0; ok = True; classes = set()
        for g in graphs(d, D):
            E = sum(g.values())
            K = lambda i, j: g[(i,j)] if i < j else g[(j,i)]
            deg = [sum(K(i,j) for j in range(4) if j != i) for i in range(4)]
            assert all(d <= x <= D for x in deg)
            tot = F(0)
            for t in permutations(range(4)):          # vertex i of the new graph is t[i]
                p,q,r,s = t
                l = K(p,r)+K(p,s)+K(q,r)+K(q,s)
                I = (deg[p],deg[q],K(p,q)); J = (deg[r],deg[s],K(r,s))
                assert deg[p]+deg[q]-2*K(p,q) == l == deg[r]+deg[s]-2*K(r,s)
                for j in range(l//2+1):
                    a = A.get((l,j,I,J))
                    if a: tot += a*kappa_formula(j,K(p,r),K(p,s),K(q,r),K(q,s))
            ok &= tot/24 == F(E,2)-lam; eqs += 1
            classes.add(min(tuple(K(t[i],t[j]) for i,j in combinations(range(4),2)) for t in permutations(range(4))))
        sizes = max(len(b["I"]) for b in c["blocks"])
        print("window", (d,D), "lambda", c["lambda"], "matrices", len(c["blocks"]), "largest", sizes, "longest entry", longest,
              "| positive definite", pos, "| all", eqs, "equations", ok, "| classes", len(classes))
        allok &= pos and ok
    print("ALL OK" if allok else "FAILURE")
if __name__ == "__main__": main(sys.argv[1])
