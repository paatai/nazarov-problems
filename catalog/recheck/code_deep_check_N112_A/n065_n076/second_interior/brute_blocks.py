# Curated by Paata Ivanisvili
"""contraction blocks (8.4): the forms of algebra.contraction_block against explicit tensors Z_{ijc}=sum_A w_k(A) G_A of order m, n=2.. (small n), and random labelled graphs against their canonical form"""
import sys, itertools, math, numpy as np
sys.argv = [sys.argv[0]]+(sys.argv[1:] or ['3', '5'])
exec(open('brute_test.py').read().split("TH, W = sphere")[0])
def full(j):   # tensor T_j
    V, C = VC[j]; T = 0
    for v, c in zip(V, C):
        t = np.array(c)
        for _ in range(j): t = np.multiply.outer(t, v)
        T = T+t
    return T.real
FT = {j: full(j) for j in (4, 6, 8)}; bad = cnt = 0; ids = (4, 6, 8)
types = [(i, j, c) for i in ids for j in ids if i <= j for c in range(0, i+1)]
def Z(i, j, c, k):
    a, b = i-c, j-c; m = a+b; G = np.tensordot(FT[i], FT[j], (list(range(a, i)), list(range(b, j)))) if c else np.multiply.outer(FT[i], FT[j]); S = 0     # slots: first a of T_i, then b of T_j
    for A in itertools.combinations(range(m), a):
        A = set(A); w = 1
        for r in range(k): w *= (2*r in A)-(2*r+1 in A)
        if not w: continue
        pos = sorted(A)+[s for s in range(m) if s not in A]; S = S+w*np.transpose(G, np.argsort(pos))
    return S
for M_ in range(2, int(sys.argv[3]) if len(sys.argv) > 3 else 11, 2):
    ty = [t for t in types if t[0]+t[1]-2*t[2] == M_ and not (t[0] == t[1] and t[2] >= t[0])]
    for k in range(0, M_//2+1):
        t, B = mo.cblock(M_, k, ty, M_ >= 4)
        if not t: continue
        ZZ = [Z(*q, k) for q in t]
        skipped = [q for q in ty if q not in t]
        for q in skipped:
            z = Z(*q, k); cnt += 1
            if k <= min(q[0]-q[2], q[1]-q[2]) and np.abs(z).max() > 1e-9: bad += 1; print('nonzero skipped', q, k)
        if M_ >= 4 and k == 0: ZZ.append(full(M_) if M_ > 8 else FT[M_])
        for x in range(len(ZZ)):
            for y in range(len(ZZ)):
                num = float((ZZ[x]*ZZ[y]).sum()); form = ev(B[x][y]); cnt += 1
                if abs(num-form) > 1e-8*max(1, abs(num), abs(form)): bad += 1; print('MISMATCH', M_, k, t, x, y, num, form)
    print('m=%d done, comparisons %d, bad %d' % (M_, cnt, bad), flush=True)
