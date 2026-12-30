# Curated by Paata Ivanisvili
# Lemma 6 for two test cases of the brief (exact arithmetic): (1) H = J = 0 and tau = the reflections of the complementary intervals of a
# Cantor set (to depth 6); (2) shrinking classes K_n of length 2^-n with levels -n (J = 0 between different classes).
import io, contextlib
from fractions import Fraction as Q
src = open("lemma6.py").read().split("rng = random.Random(7)")[0]; exec(src)
def transport(L, st, P_st, N, Pl):  # not needed
    pass
def report(name, L, st, H, J):
    assert not ok_comb(st, H, J)
    for d, N in ((Q(1, 4), 9), (Q(1, 8), 27), (Q(1, 16), 81)):
        st2, H2, J2, bad, nb = lemma6(L, st, H, J, d, N); e = ok_comb(st2, H2, J2)
        print(f"  {name}: d={d}, N={N}: finite comb with {len(st2)} intervals, violations {len(e)}, bad grid intervals {nb}, share |H_n-H|>d: {bad:.4f}")
def cantor(depth):
    segs = [(Q(0), Q(1))]; gaps = []
    for _ in range(depth):
        new = []
        for a, b in segs: t = (b-a)/3; gaps.append((a+t, b-t)); new += [(a, a+t), (b-t, b)]
        segs = new
    allp = sorted(gaps+segs)            # the remaining segments are folded, too
    return [x for a, b in allp for x in ((b-a)/2, (b-a)/2)]
L = cantor(6); n = len(L); st = [a ^ 1 for a in range(n)]
report("Cantor reflections", L, st, [Q(0)]*n, [[Q(0)]*n for _ in range(n)])
m = 14; L = []; lab = []
for k in range(1, m+1): L += [Q(1, 2**k)/2]*2; lab += [k, k]
n = len(L); st = [a ^ 1 for a in range(n)]; H = [Q(-lab[a]) for a in range(n)]; J = [[H[a] if lab[a] == lab[b] else Q(0) for b in range(n)] for a in range(n)]
report("shrinking classes", L, st, H, J)
