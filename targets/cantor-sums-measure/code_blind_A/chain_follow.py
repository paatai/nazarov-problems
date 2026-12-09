#!/usr/bin/env python3
"""Pointwise, exact implementation of the child relation of R1 (independent of the rho-robust cover used in
blind_check.py): from random exact points (rho,x) of Omega, repeatedly pick a random child among ALL children
(every move, every word pair, membership of (rho',x') in Omega tested exactly), K steps.  Then verify exactly the
unrolled identity  x_0 = t_U + rho_0 s_V + a^{N_K} x_K  and the bound |x_0 - t_U - rho_0 s_V| <= a^{N_K} max|F|."""
import bisect
import itertools
import json
import random
import sys
from fractions import Fraction as Fr

path = sys.argv[1]
n_starts = int(sys.argv[2]) if len(sys.argv) > 2 else 60
K = int(sys.argv[3]) if len(sys.argv) > 3 else 25
random.seed(20261209)
d = json.load(open(path), parse_float=Fr)
a = Fr(d['a']); b = Fr(d['b'])
moves = [tuple(mv) for mv in d['moves']]
E = d['edges']; F = d['cells']; N = len(F)
Xmax = max(q for c in F for p, q in c)


def wv(w, r):
    return sum(((1 - r) * r ** j for j, x in enumerate(w) if x), Fr(0))


W = {}
for n, m in moves:
    W[(n, m)] = [(u, v, wv(u, a), wv(v, b)) for u in itertools.product((0, 1), repeat=n)
                 for v in itertools.product((0, 1), repeat=m)]


def in_omega(r, x):
    if r < E[0] or r > E[-1]:
        return False
    k = bisect.bisect_right(E, r) - 1
    cand = [k] if E[k] < r or k == 0 else [k - 1, k]  # r equal to an interior edge belongs to two cells
    cand = [j for j in cand if 0 <= j < N]
    return any(p <= x <= q for j in cand for p, q in F[j])


def children(r, x):
    out = []
    for (n, m) in moves:
        r2 = r * b ** m / a ** n
        if r2 < E[0] or r2 > E[-1]:
            continue
        for u, v, tu, sv in W[(n, m)]:
            x2 = (x - tu - r * sv) / a ** n
            if in_omega(r2, x2):
                out.append(((n, m), u, v, r2, x2))
    return out


starts = [(Fr(1), Fr(1, 100)), (Fr(1), Fr(198997, 100000)), (Fr(1), Fr(1)), (Fr(3, 4), Fr(1, 100)),
          (Fr(3, 2), Fr(1, 100))]
while len(starts) < n_starts:
    i = random.randrange(N)
    r = E[i] + (E[i + 1] - E[i]) * Fr(random.randrange(1001), 1000)
    p, q = random.choice(F[i])
    starts.append((r, p + (q - p) * Fr(random.randrange(10001), 10000)))
stuck = 0; min_children = None; total_steps = 0
for s, (r0, x0) in enumerate(starts):
    assert in_omega(r0, x0)
    r, x = r0, x0; U = []; V = []
    for k in range(K):
        ch = children(r, x)
        if not ch:
            stuck += 1
            print(f'STUCK start {s} step {k}: rho={float(r)} x={float(x)}')
            break
        min_children = len(ch) if min_children is None else min(min_children, len(ch))
        mv, u, v, r, x = random.choice(ch)
        U += u; V += v; total_steps += 1
    NK = len(U); MK = len(V)
    tU = wv(U, a); sV = wv(V, b)
    assert r == r0 * b ** MK / a ** NK
    assert x0 == tU + r0 * sV + a ** NK * x, 'unrolled identity fails'
    assert abs(x0 - tU - r0 * sV) <= a ** NK * Xmax
    if s < 5:
        print(f'start {s}: rho0={r0} x0={x0}: {K} steps, |U|={NK}, |V|={MK}, '
              f'|x0 - t_U - rho0 s_V| <= a^{NK}*{float(Xmax):.3f} = {float(a ** NK * Xmax):.3e}  (identity exact)')
print(f'starts {len(starts)}, steps {total_steps}, stuck {stuck}, min #children seen {min_children}')
