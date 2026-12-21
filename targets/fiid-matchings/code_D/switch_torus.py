"""Finite check of the switching construction (constructor_D.md, Theorem A, Lemma T).

Graph: torus version of Cay(Gamma, {t^{+-1}, e1^{+-1}}) for the tricosm ('tri') or hexacosm ('hex'):
vertices (x, y, n) with x, y in Z/L and n in Z/H (H divisible by 6), vertical edges (v,n)-(v,n+1),
horizontal edges (v,n)-(v+d_n,n).

Given any set A of vertices (here: random blobs, optionally with slabs), the script builds the matching of
the proof:
  delta = graph distance to A, Buf = {1 <= delta <= R}, Bfar = {delta > R};
  every component K of G[delta <= R] gets a random phase p_K, every component L of G[B] a random phase q_L;
  A follows the rungs of its K, Bfar follows the rungs of its L;
  every component C of G[Buf] gets a random column pairing P_C (direction c, offset o) and is filled by the
  joint phase rule for column pairs, with switches (horizontal dominoes) in middle stretches.
It then checks that the result is a perfect matching of the torus graph.

This checks the combinatorics of the construction (no measurability involved). The finiteness of
components used for measurability in the proof is not needed for this check.
"""
import random
import sys
from collections import deque

BREAK_PARITY = False  # negative control: put switches at the wrong parity (the checker must then fail)
TRI = [(1, 0), (0, 1), (-1, -1)]
HEX = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
PAIR_DIRS = {'tri': [(1, 0), (0, 1), (-1, -1)], 'hex': [(1, 0), (1, 1), (0, 1)]}


def build(group, L, H):
    dirs = TRI if group == 'tri' else HEX
    per = len(dirs)
    assert H % 6 == 0 and L % 2 == 0
    nv = L * L * H

    def idx(x, y, n):
        return ((n % H) * L + (y % L)) * L + (x % L)

    nbrs = [None] * nv
    for n in range(H):
        dx, dy = dirs[n % per]
        for y in range(L):
            for x in range(L):
                i = idx(x, y, n)
                nbrs[i] = (idx(x, y, n + 1), idx(x, y, n - 1), idx(x + dx, y + dy, n), idx(x - dx, y - dy, n))
    return idx, nbrs, nv


def bfs_dist(nbrs, nv, sources):
    dist = [-1] * nv
    dq = deque()
    for s in sources:
        dist[s] = 0
        dq.append(s)
    while dq:
        u = dq.popleft()
        for w in nbrs[u]:
            if dist[w] < 0:
                dist[w] = dist[u] + 1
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
                u = dq.popleft()
                for w in nbrs[u]:
                    if mask[w] and comp[w] < 0:
                        comp[w] = c
                        dq.append(w)
            c += 1
    return comp, c


def run(group, L, H, R, nblobs, rmin, rmax, nslabs, seed, verbose=True):
    rng = random.Random(seed)
    idx, nbrs, nv = build(group, L, H)
    # random set A: union of graph balls (radius in [rmin, rmax]) plus optional thin horizontal slabs
    centres = [idx(rng.randrange(L), rng.randrange(L), rng.randrange(H)) for _ in range(nblobs)]
    inA = [False] * nv
    for c in centres:
        rad = rng.randint(rmin, rmax)
        d = {c: 0}
        dq = deque([c])
        while dq:
            u = dq.popleft()
            inA[u] = True
            if d[u] < rad:
                for w in nbrs[u]:
                    if w not in d:
                        d[w] = d[u] + 1
                        dq.append(w)
    if nslabs == -1:
        # structured mode: two full slabs at heights 0 and H/2, blobs near heights H/4 and 3H/4, so that
        # G[delta <= R] and G[B] both have several components
        for h0 in (0, H // 2):
            for x in range(L):
                for y in range(L):
                    inA[idx(x, y, h0)] = True
        for u in range(len(inA)):
            n = u // (L * L)
            if inA[u] and min(abs(n - H // 4), abs(n - 3 * H // 4)) > rmax + 2 and n not in (0, H // 2):
                inA[u] = False
        nslabs = 0
    for _ in range(nslabs):
        h0 = rng.randrange(H)
        for x in range(L):
            for y in range(L):
                inA[idx(x, y, h0)] = True
    A = [i for i in range(nv) if inA[i]]
    if not A:
        return None
    delta = bfs_dist(nbrs, nv, A)
    inBuf = [1 <= delta[i] <= R for i in range(nv)]
    inBfar = [delta[i] > R for i in range(nv)]
    compK, nK = components(nbrs, nv, [delta[i] <= R for i in range(nv)])
    compL, nL = components(nbrs, nv, [not inA[i] for i in range(nv)])
    compC, nC = components(nbrs, nv, inBuf)
    pK = [rng.randrange(2) for _ in range(nK)]
    qL = [rng.randrange(2) for _ in range(nL)]
    pairC = [(rng.randrange(3), rng.randrange(2)) for _ in range(nC)]
    pdirs = PAIR_DIRS[group]

    mate = [-1] * nv

    def rung_mate(i, phase):
        n = i // (L * L)
        # rung {n, n+1} with n = phase mod 2 (H even, consistent on the torus)
        if n % 2 == phase:
            return i + L * L if n < H - 1 else i - (H - 1) * L * L
        return i - L * L if n > 0 else i + (H - 1) * L * L

    def setm(i, j):
        if mate[i] not in (-1, j):
            raise AssertionError('conflict at %d: %d vs %d' % (i, mate[i], j))
        mate[i] = j

    for i in range(nv):
        if inA[i]:
            setm(i, rung_mate(i, pK[compK[i]]))
        elif inBfar[i]:
            setm(i, rung_mate(i, qL[compL[i]]))

    # buffer components
    members = [[] for _ in range(nC)]
    for i in range(nv):
        if inBuf[i]:
            members[compC[i]].append(i)
    cN = 4
    nswitch = 0
    for C in range(nC):
        pts = members[C]
        any_pt = pts[0]
        p = pK[compK[any_pt]]
        q = qL[compL[any_pt]]
        c, off = pairC[C]
        ddx, ddy = pdirs[c]

        def coord(v):
            x, y = v % L, v // L
            if (ddx, ddy) == (1, 0):
                return x, y
            if (ddx, ddy) == (0, 1):
                return y, x
            return x, (y - x) % L  # direction (1,1) or (-1,-1)

        def partner(v):
            k, line = coord(v)
            x, y = v % L, v // L
            s = 1 if (ddx, ddy) != (-1, -1) else -1
            if (k - off) % 2 == 0:
                return ((x + s * ddx) % L) + ((y + s * ddy) % L) * L
            return ((x - s * ddx) % L) + ((y - s * ddy) % L) * L

        cols = set(i % (L * L) for i in pts)
        done = set()
        for v in cols:
            if v in done:
                continue
            w = partner(v)
            assert partner(w) == v
            done.add(v)
            done.add(w)
            inC = lambda col, n: inBuf[col + (n % H) * L * L] and compC[col + (n % H) * L * L] == C
            Dset = [n for n in range(H) if inC(v, n) or inC(w, n)]
            if not Dset:
                continue
            Dmask = [False] * H
            for n in Dset:
                Dmask[n] = True

            def label(nn):
                d1 = delta[v + (nn % H) * L * L]
                d2 = delta[w + (nn % H) * L * L]
                if min(d1, d2) <= cN:
                    return 'N'
                if max(d1, d2) >= R - cN + 1:
                    return 'F'
                return 'M'

            if all(Dmask):
                # torus artefact: the pair meets C at every height; unroll from an N/F height and close the
                # cycle with a sentinel copy of that height
                nf = [n for n in range(H) if label(n) != 'M']
                if not nf:
                    for nn in range(H):
                        for col in (v, w):
                            i = col + nn * L * L
                            if inBuf[i] and compC[i] == C:
                                setm(i, rung_mate(i, p))
                    continue
                runs = [[nf[0] + k for k in range(H + 1)]]
            else:
                start = next(n for n in range(H) if not Dmask[n])
                # unroll heights cyclically starting after a non-D height
                order = [(start + 1 + k) for k in range(H)]
                runs, cur = [], []
                for nn in order:
                    if Dmask[nn % H]:
                        cur.append(nn)
                    elif cur:
                        runs.append(cur)
                        cur = []
                if cur:
                    runs.append(cur)
            for run_ in runs:
                lab = [label(nn) for nn in run_]
                assert lab[0] != 'M' and lab[-1] != 'M'
                phase = [None] * len(run_)
                hole = [False] * len(run_)
                k = 0
                while k < len(run_):
                    if lab[k] == 'N':
                        phase[k] = p
                        k += 1
                    elif lab[k] == 'F':
                        phase[k] = q
                        k += 1
                    else:
                        a = k
                        while lab[k] == 'M':
                            k += 1
                        b = k - 1  # maximal M-interval [a, b]; neighbours a-1, b+1 are N/F
                        lo, hi = lab[a - 1], lab[b + 1]
                        plo = p if lo == 'N' else q
                        phi = p if hi == 'N' else q
                        if plo == phi:
                            for j in range(a, b + 1):
                                phase[j] = plo
                        else:
                            # switch height s: s = c (mod 3) (columns adjacent), s = plo (mod 2), a+1 <= s <= b-1
                            s = None
                            for j in range(a + 1, b):
                                hgt = run_[j] % H
                                if hgt % 3 == c and (hgt % 2 == plo) != BREAK_PARITY:
                                    s = j
                                    break
                            assert s is not None, 'middle stretch too short: %d' % (b - a + 1)
                            for j in range(a, b + 1):
                                phase[j] = plo if j < s else phi
                            hole[s] = True
                for j, nn in enumerate(run_):
                    for col, oth in ((v, w), (w, v)):
                        i = col + (nn % H) * L * L
                        if not (inBuf[i] and compC[i] == C):
                            continue
                        if hole[j]:
                            o = oth + (nn % H) * L * L
                            assert o in nbrs[i], 'switch edge missing'
                            setm(i, o)
                            nswitch += 1
                        else:
                            setm(i, rung_mate(i, phase[j]))
    # verification
    bad = 0
    for i in range(nv):
        j = mate[i]
        if j < 0 or mate[j] != i or j not in nbrs[i]:
            bad += 1
    if verbose:
        print('group=%s L=%d H=%d R=%d |A|=%d K=%d Lcomp=%d C=%d switches=%d  unmatched/inconsistent=%d'
              % (group, L, H, R, len(A), nK, nL, nC, nswitch // 2, bad))
    return bad, nswitch // 2, nK, nL, nC


if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    mode = sys.argv[2] if len(sys.argv) > 2 else 'random'
    if len(sys.argv) > 3 and sys.argv[3] == 'break':
        BREAK_PARITY = True
    tot_bad = 0
    for t in range(trials):
        for group in ('tri', 'hex'):
            if mode == 'random':
                res = run(group, L=40, H=120, R=24, nblobs=random.Random(t).randint(3, 9), rmin=3, rmax=12,
                          nslabs=t % 2, seed=1000 * t + (group == 'hex'))
            else:
                # blobs are kept only near heights H/4 and 3H/4 (vertical distance > 2R+1 from the slabs)
                res = run(group, L=40, H=264, R=24, nblobs=40, rmin=2, rmax=6, nslabs=-1,
                          seed=7000 + 1000 * t + (group == 'hex'))
            if res is not None:
                tot_bad += res[0]
    print('TOTAL bad =', tot_bad)
