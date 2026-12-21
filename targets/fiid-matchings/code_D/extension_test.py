"""Evidence for the finite extension lemma (constructor_D.md, section 6.4, lemma O1).

Group: tricosm torus (Z/L)^2 x Z/H, law (v,n)(w,m) = (v + rho^n w, n + m), 6 | H.
Generating sets:
  'open' : S = {a, a^-1, c, c^-1} with a = e1 t^3 = (e1, 3), c = t^2 = (0, 2)   (not covered by Theorems B, B'', C')
  'tt'   : S = {t, t^-1, e1, e1^-1} with a = t                                  (control: Theorem A)
A is a union of random graph balls and hollow shells (no slabs, so every component is contractible in the torus).
Phases are the rung matchings R_0(a), R_1(a), chosen at random per component of {delta <= R} and of B; Rules (A) and
(Bfar) of section 4.3 are applied, and for every buffer component C the set C_free of points not matched by them is
computed. The script checks the parity of |C_free| and whether G[C_free] has a perfect matching (networkx blossom).
Mode 'slab' adds one full horizontal slab (non-contractible in the torus): a negative control where the parity of
|C_free| can be odd, so the check must be able to fail.

With a positive collar width r (last argument) the phases are imposed only on A_r = {z in A : d(z, B) > r} and on
B_far, and every component of the remaining set (a collar of A together with the buffer) is completed.

Usage: python3 extension_test.py <trials> [open|tt] [blobs|slab] [R] [L] [H] [r]
"""
import random
import sys
from collections import deque

import networkx as nx

RHO = ((0, -1), (1, -1))


def mat_pow(M, k):
    R = ((1, 0), (0, 1))
    for _ in range(k):
        R = ((R[0][0] * M[0][0] + R[0][1] * M[1][0], R[0][0] * M[0][1] + R[0][1] * M[1][1]),
             (R[1][0] * M[0][0] + R[1][1] * M[1][0], R[1][0] * M[0][1] + R[1][1] * M[1][1]))
    return R


PW = [mat_pow(RHO, k) for k in range(3)]


def build(L, H, gens):
    LL = L * L
    nv = LL * H

    def idx(x, y, n):
        return ((n % H) * L + (y % L)) * L + (x % L)

    def mul(i, g):
        x, y, n = i % L, (i // L) % L, i // LL
        (gx, gy), gm = g
        M = PW[n % 3]
        return idx(x + M[0][0] * gx + M[0][1] * gy, y + M[1][0] * gx + M[1][1] * gy, n + gm)

    nbrs = [tuple(mul(i, g) for g in gens) for i in range(nv)]
    return idx, mul, nbrs, nv


def inverse(g):
    (u, m) = g
    M = PW[(-m) % 3]
    return ((-(M[0][0] * u[0] + M[0][1] * u[1]), -(M[1][0] * u[0] + M[1][1] * u[1])), -m)


def bfs(nbrs, sources, limit=None):
    dist = {s: 0 for s in sources}
    dq = deque(sources)
    while dq:
        x = dq.popleft()
        if limit is not None and dist[x] >= limit:
            continue
        for w in nbrs[x]:
            if w not in dist:
                dist[w] = dist[x] + 1
                dq.append(w)
    return dist


def components(nbrs, nv, mask):
    comp = [-1] * nv
    c = 0
    for s in range(nv):
        if mask[s] and comp[s] < 0:
            comp[s] = c
            dq = deque([s])
            while dq:
                x = dq.popleft()
                for w in nbrs[x]:
                    if mask[w] and comp[w] < 0:
                        comp[w] = c
                        dq.append(w)
            c += 1
    return comp, c


def run_collar(nbrs, nv, inA, delta, R, r, compK, compL, pK, qL, rung):
    """Phases imposed only on A_r = {z in A : d(z, B) > r} and on B_far; every component of the rest is completed."""
    dB = bfs(nbrs, [i for i in range(nv) if not inA[i]])
    fixed = [(inA[i] and dB.get(i, 10 ** 9) > r) or delta[i] > R for i in range(nv)]
    forced = [-1] * nv  # phase that forces the point, or -1
    clash = [False] * nv
    for i in range(nv):
        if fixed[i]:
            ph = pK[compK[i]] if inA[i] else qL[compL[i]]
            j = rung(i, ph)
            if not fixed[j]:
                if forced[j] >= 0:
                    clash[j] = True
                forced[j] = ph
    comp, nO = components(nbrs, nv, [not f for f in fixed])
    members = [[] for _ in range(nO)]
    for i in range(nv):
        if comp[i] >= 0:
            members[comp[i]].append(i)
    stats = {'C': nO, 'switching': 0, 'odd': 0, 'no_pm': 0, 'max_free': 0}
    for O in range(nO):
        pts = members[O]
        assert not any(clash[i] for i in pts)
        phases = set()
        for i in pts:
            for j in nbrs[i]:
                if fixed[j]:
                    phases.add(pK[compK[j]] if inA[j] else qL[compL[j]])
        if len(phases) < 2:
            continue
        stats['switching'] += 1
        free = [i for i in pts if forced[i] < 0]
        stats['max_free'] = max(stats['max_free'], len(free))
        if len(free) % 2:
            stats['odd'] += 1
            continue
        fs = set(free)
        G = nx.Graph()
        G.add_nodes_from(free)
        for i in free:
            for j in nbrs[i]:
                if j in fs and j != i:
                    G.add_edge(i, j)
        M = nx.max_weight_matching(G, maxcardinality=True)
        if 2 * len(M) != len(free):
            stats['no_pm'] += 1
            print('   collar failure: |Omega|=%d |free|=%d deficiency=%d' % (len(pts), len(free), len(free) - 2 * len(M)),
                  flush=True)
    return stats


def run(which, mode, L, H, R, seed, collar=0):
    rng = random.Random(seed)
    if which == 'open':
        a, c = ((1, 0), 3), ((0, 0), 2)
        gens = [a, inverse(a), c, inverse(c)]
    else:
        a, e = ((0, 0), 1), ((1, 0), 0)
        gens = [a, inverse(a), e, inverse(e)]
    idx, mul, nbrs, nv = build(L, H, gens)
    LL = L * L
    inA = [False] * nv
    nb = rng.randint(2, 6)
    for _ in range(nb):
        cen = idx(rng.randrange(L), rng.randrange(L), rng.randrange(H))
        r2 = rng.randint(1, 4)
        hollow = rng.random() < 0.4
        d = bfs(nbrs, [cen], limit=r2 + R + 3)
        # solid ball of radius r2, or a shell: ball of radius r2 + R + 2 minus ball of radius r2 + R
        for x, dx in d.items():
            if not hollow and dx <= r2:
                inA[x] = True
            if hollow and r2 + R < dx <= r2 + R + 2:
                inA[x] = True
    if mode == 'slab':
        h0 = rng.randrange(H)
        for x in range(L):
            for y in range(L):
                inA[idx(x, y, h0)] = True
    A = [i for i in range(nv) if inA[i]]
    if not A:
        return None
    delta = bfs(nbrs, A)
    delta = [delta.get(i, 10 ** 9) for i in range(nv)]
    inBuf = [1 <= delta[i] <= R for i in range(nv)]
    compK, nK = components(nbrs, nv, [delta[i] <= R for i in range(nv)])
    compL, nL = components(nbrs, nv, [not inA[i] for i in range(nv)])
    compC, nC = components(nbrs, nv, inBuf)
    pK = [rng.randrange(2) for _ in range(nK)]
    qL = [rng.randrange(2) for _ in range(nL)]
    ainv = inverse(a)

    def rung(i, phase):
        n = i // LL
        return mul(i, a) if n % 2 == phase else mul(i, ainv)

    if collar > 0:
        return run_collar(nbrs, nv, inA, delta, R, collar, compK, compL, pK, qL, rung)

    forced = [False] * nv
    for i in range(nv):
        if inA[i]:
            j = rung(i, pK[compK[i]])
            forced[j] = True
        elif delta[i] > R:
            j = rung(i, qL[compL[i]])
            forced[j] = True
    members = [[] for _ in range(nC)]
    for i in range(nv):
        if inBuf[i]:
            members[compC[i]].append(i)
    stats = {'C': nC, 'switching': 0, 'odd': 0, 'no_pm': 0, 'max_free': 0}
    for C in range(nC):
        pts = members[C]
        p = pK[compK[pts[0]]]
        q = qL[compL[pts[0]]]
        free = [i for i in pts if not forced[i]]
        if p == q:
            continue
        stats['switching'] += 1
        stats['max_free'] = max(stats['max_free'], len(free))
        if len(free) % 2:
            stats['odd'] += 1
            continue
        fs = set(free)
        G = nx.Graph()
        G.add_nodes_from(free)
        for i in free:
            for j in nbrs[i]:
                if j in fs and j != i:
                    G.add_edge(i, j)
        M = nx.max_weight_matching(G, maxcardinality=True)
        if 2 * len(M) != len(free):
            stats['no_pm'] += 1
            ccs = list(nx.connected_components(G))
            parts = [len(cc) for cc in ccs]
            odd_parts = sorted(s for s in parts if s % 2)
            small = [cc for cc in ccs if len(cc) % 2 and len(cc) < 50]
            sd = sorted(set(delta[i] for cc in small for i in cc))
            print('   failure: |C|=%d |C_free|=%d deficiency=%d pieces=%d odd pieces=%s delta range=[%d,%d] '
                  'delta on small odd pieces=%s'
                  % (len(pts), len(free), len(free) - 2 * len(M), len(parts), odd_parts[:12],
                     min(delta[i] for i in pts), max(delta[i] for i in pts), sd), flush=True)
    return stats


if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    which = sys.argv[2] if len(sys.argv) > 2 else 'open'
    mode = sys.argv[3] if len(sys.argv) > 3 else 'blobs'
    R = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    L = int(sys.argv[5]) if len(sys.argv) > 5 else 12
    H = int(sys.argv[6]) if len(sys.argv) > 6 else 72
    collar = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    tot = {'C': 0, 'switching': 0, 'odd': 0, 'no_pm': 0}
    for t in range(trials):
        st = run(which, mode, L=L, H=H, R=R, seed=31000 + 97 * R + t, collar=collar)
        if st is None:
            continue
        print(t, st, flush=True)
        for k in tot:
            tot[k] += st[k]
    print('TOTAL', which, mode, tot)
