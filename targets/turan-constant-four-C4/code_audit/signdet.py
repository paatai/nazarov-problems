# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Theorem 1.1 for DIFFERENT zeros: the real determinant of the basis cos, sin (1) of H_Lambda at n increasing
# points of an open interval of length 2 pi must have a constant sign.  Ball arithmetic (Arb), certified signs.
# Point sets: random, clustered at the two ends (worst case), several clusters.  Control: length 2 pi*1.3 (sign changes must appear for k = 2).
import sys, random
sys.path.insert(0, '/tmp/pylib')
from flint import arb, arb_mat, ctx
ctx.prec = 900
rnd = random.Random(int(sys.argv[1])); lists = int(sys.argv[2]); sets = int(sys.argv[3])

def lam_pos(Kp, zero, N):
    fr = []
    for j in range(N):
        t = arb(2*j-(N-1))/2
        for a in Kp: fr += [t+arb(a), t-arb(a)]
        if zero: fr.append(t)
    pos = [f for f in fr if f > arb(1e-12)]
    nul = [f for f in fr if not (f > arb(1e-12)) and not (f < arb(-1e-12))]
    return pos, len(nul)

def pts(n, L):
    mode = rnd.randint(0, 3)
    if mode == 0: x = [rnd.random() for _ in range(n)]
    elif mode == 1:
        r = rnd.randint(1, n-1); w = 10**rnd.uniform(-3, -.5)
        x = [w*rnd.random() for _ in range(r)]+[1-w*rnd.random() for _ in range(n-r)]
    elif mode == 2:
        c = [rnd.random() for _ in range(3)]+[0, 1]; w = 10**rnd.uniform(-3, -1)
        x = [min(max(rnd.choice(c)+w*(rnd.random()-.5), 0), 1) for _ in range(n)]
    else: x = [(i+rnd.random()*.9)/n for i in range(n)]
    x = sorted(set(x))
    return x if len(x) == n else None

for ctrl, L in ((False, .9999), (True, 1.3)):
    res = {}
    for t in range(lists):
        k = rnd.randint(2, 4); N = rnd.randint(1, 6); h = k//2
        a = sorted(rnd.uniform(.01, .49) for _ in range(h))
        if h == 2 and a[1]-a[0] < .003: continue
        pos, z = lam_pos(a, k % 2 == 1, N); n = k*N
        if 2*len(pos)+z != n: continue          # coinciding frequencies
        sg = set(); und = 0
        for _ in range(sets):
            x = pts(n, L)
            if x is None: continue
            X = [2*arb.pi()*arb(L)*(arb(v)-arb(.5)) for v in x]
            M = arb_mat([[(f*u).cos() for f in pos]+[(f*u).sin() for f in pos]+[arb(1)]*z for u in X])
            d = M.det()
            if d > 0: sg.add(1)
            elif d < 0: sg.add(-1)
            else: und += 1
        r = res.setdefault(k, [0, 0, 0]); r[0] += 1; r[1] += len(sg) > 1; r[2] += und
    print('length/(2 pi) = %.4f:' % L, {k: 'lists %d, with a sign change %d, undecided sets %d' % tuple(res[k]) for k in sorted(res)}, flush=True)
