# Curated by Paata Ivanisvili
"""Both phases of the paper on a large random d-regular multigraph (pairing model).

Usage: phase2_simulation.py d q n seed [power [alpha rounds]]      or, with the fixed thresholds of Table 2,  phase2_simulation.py d q n seed table

First phase: 100 rounds as in the paper (or the given number). The thresholds are chosen in each round from the empirical law of the numbers of available
neighbours such that an available neighbour of an available vertex is activated with probability alpha=1/100 (the rule by which the authors
found Table 2). With the fixed thresholds of Table 2 the random deviations of a finite graph are amplified from round to round.
Second phase: times U_v with P(U_v>t)=(1-t)^r, r=max(1,3D(v)-2) (the optional argument replaces the factor 3), random order of the
q colours at each vertex, forced colours at once.
In a tree no conflict is possible. In the finite graph a vertex can see all q colours only because of a cycle. If the chains of forced
colourings are subcritical, the number of such vertices stays bounded or grows very slowly with n; otherwise it is a positive fraction."""
import os
import re
import sys
from collections import deque
import numpy as np

d, q, n, seed = (int(x) for x in sys.argv[1:5])
table = None
if len(sys.argv) > 5 and sys.argv[5] == "table":
    tex = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "main.tex"), encoding="utf8").read()
    i0 = tex.index("{$d=%d$, $q=%d$}" % (d, q))
    j0 = min(x for x in (tex.find("\\midrule", i0), tex.find("\\bottomrule", i0)) if x > 0)
    table = [int(x)/1000 for x in re.findall(r"\d+", tex[i0:j0].split("\n", 1)[1])]
    assert len(table) == 100
    del sys.argv[5:]
power = float(sys.argv[5]) if len(sys.argv) > 5 else 3.0
alpha, rounds = (float(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0.01, 100)
rng = np.random.default_rng(seed)
pts = rng.permutation(n*d)
mate = np.empty(n*d, int)
mate[pts[0::2]], mate[pts[1::2]] = pts[1::2], pts[0::2]
nb = (mate//d).reshape(n, d)
avail, joined = np.ones(n, bool), np.zeros(n, bool)
for m in range(rounds):
    cnt = avail[nb].sum(1)
    law = np.bincount(cnt[avail], minlength=d+1)*np.arange(d+1.0)
    if table:
        prob = np.clip(table[m]-np.arange(d+1), 0, 1)
    elif law.sum() == 0:
        prob = np.ones(d+1)
    else:
        law /= law.sum()
        prob, left = np.zeros(d+1), alpha
        prob[0] = 1
        for i in range(1, d+1):
            prob[i] = 1.0 if law[i] <= left else left/law[i]
            left -= prob[i]*law[i]
            if left <= 1e-15:
                break
    B = avail & (rng.random(n) < prob[cnt])
    I = B & ~B[nb].any(1)
    rem = avail & ~B & I[nb].any(1)
    joined |= I
    avail = avail & ~B & ~rem
F = ~joined
assert not (joined[:, None] & joined[nb] & (nb != np.arange(n)[:, None])).any()
D = np.where(F, F[nb].sum(1), 0)
print(("fixed thresholds: " if table else "")+"d=%d q=%d n=%d seed=%d power=%g alpha=%g rounds=%d: density of I %.4f, average degree of F %.4f, available after the rounds %.4f" % (d, q, n, seed, power, alpha, rounds, joined.mean(), D[F].mean(), avail.mean()))
r = np.maximum(1.0, power*D-(power-1))
U = 1-rng.random(n)**(1/r)
order = np.argsort(U)
order = order[F[order]].tolist()
nbl, inF = nb.tolist(), F.tolist()
colour, seen = [0]*n, [0]*n                                # colours as bits
full, bad, forced, longest = (1 << q)-1, 0, 0, 0
perm = rng.permuted(np.tile(np.arange(q), (n, 1)), axis=1).tolist()
for v in order:
    if colour[v]:
        continue
    if seen[v] == full:
        bad += 1; colour[v] = -1
        continue
    todo, size = deque([(v, next(1 << c for c in perm[v] if not seen[v] >> c & 1))]), 0
    while todo:
        w, c = todo.popleft()
        if colour[w]:
            continue
        c = c or (full & ~seen[w])
        if c == 0:                                         # all colours occur at the neighbours: possible only because of a cycle
            bad += 1; colour[w] = -1
            continue
        colour[w] = c; size += 1
        for x in nbl[w]:
            if inF[x] and not colour[x] and not seen[x] & c:
                seen[x] |= c
                if bin(seen[x]).count("1") == q-1:
                    todo.append((x, 0))
    forced += size-1; longest = max(longest, size)
col = np.array(colour)
nF = int(F.sum())
mono = int(((col[:, None] == col[nb]) & (col[:, None] > 0) & (nb != np.arange(n)[:, None])).sum()//2)
print("   vertices of F: %d; forced: %.4f of F; largest chain: %d; vertices without a colour: %d; monochromatic edges: %d" % (nF, forced/nF, longest, bad, mono))
