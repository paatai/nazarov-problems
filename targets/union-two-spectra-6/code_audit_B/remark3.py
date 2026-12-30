# Curated by Paata Ivanisvili
# Remark (3) after Theorem 1: systematic greedy search from {0,2}|{1,3} in Z_1 x Z_1 and in B_4 x B_2.
from maximize_pairs import *
def full(h1, h2, box, tag):
    S1, S2 = [0, 2], [1, 3]; V, a, b = best(S1, S2, starts=6)
    while True:
        cand = []
        for y in range(-box, box + 4):
            if y in S1 or y in S2: continue
            for side in (0, 1):
                T1 = sorted(S1 + [y]) if side else S1; T2 = S2 if side else sorted(S2 + [y])
                if (side and not is_Bh(T1, h1)) or (not side and not is_Bh(T2, h2)): continue
                r = best(T1, T2, starts=1, it=30, init=(a, b)); cand.append((r[0], T1, T2, r[1], r[2]))
        if not cand: break
        c = max(cand, key=lambda z: z[0])
        if c[0] < V + 2e-5: break
        V, S1, S2, a, b = c
    V, a, b = best(S1, S2, starts=1, it=300, init=(a, b))
    print(tag, S1, S2, "V=%.5f  sqrt(2-2V)=%.4f" % (V, np.sqrt(2 - 2 * V)), flush=True)
full(2, 2, 40, "Z_1 x Z_1:"); full(4, 2, 40, "B_4 x B_2:"); full(2, 4, 40, "B_2 x B_4:"); full(3, 3, 40, "B_3 x B_3:")
