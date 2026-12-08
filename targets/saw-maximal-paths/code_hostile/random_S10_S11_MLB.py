"""Random tests (d = 2) of constructor_A.md Lemma S10 (a)-(f), Lemma S11, the 'unconditional part of (L1)'
in the proof of Theorem S15, and a search for counterexamples to hypothesis (ML-B):
  hypotheses of (ML-B) with S = {y}: pi in Pi_max(omega), y = pi_k an R-clean free turn, g_y >= omega_y,
  omega_y > omega_{y*};  conclusion (part of (L1)): pi in Pi_max(omega') after Phi^N in B_R(y).

Usage: python3 random_S10_S11_MLB.py n R trials law seed
  law: 'b<p>' Bernoulli(p) on {0,1};  'u3' uniform on {0, 1/2, 1}.
"""
import sys
import numpy as np
from saw_tools import Grid, enumerate_saws, turns, box, is_saw

n, R, trials, law, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
rng = np.random.default_rng(seed)
g = Grid(n + R + 3)
P = enumerate_saws(n, g)
print(f"n = {n}, R = {R}, #SAW = {len(P)}, law = {law}, trials = {trials}")
SC = 2  # weights stored as integers 0..SC (value = w/SC) to keep arithmetic exact


def sample():
    if law.startswith('b'):
        p = float(law[1:])
        return SC * (rng.random(g.L * g.L) < p).astype(np.int64)
    return rng.integers(0, 3, g.L * g.L).astype(np.int64)  # {0,1,2}/2


def continuation_exists(end, forbidden, length):
    """Is there a self-avoiding continuation of `length` steps from `end` avoiding `forbidden`?"""
    if length == 0:
        return True
    stack = [(end, frozenset(), 0)]
    seen_paths = 0
    def rec(cur, used, left):
        if left == 0:
            return True
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (cur[0] + d[0], cur[1] + d[1])
            if q in forbidden or q in used:
                continue
            used.add(q)
            if rec(q, used, left - 1):
                return True
            used.discard(q)
        return False
    return rec(end, set(), length)


stats = dict(cases=0, a_fail=0, b_fail=0, pi_not_max=0, mlb_hyp=0, mlb_counter=0, c_fail=0, d_fail=0, e_fail=0,
             f_fail=0, unexplained=0, unexpl_new=0, s11_applicable=0, s11_fail=0, L1u_fail=0)
examples = []
for t in range(trials):
    w = sample()
    W = w[P].sum(1)
    M = W.max()
    maxidx = np.nonzero(W == M)[0]
    for pidx in maxidx[:5]:
        pi = [g.xy(i) for i in P[pidx]]
        piset = set(pi)
        for (k, y, ys, free) in turns(pi):
            if not free:
                continue
            wy, wys = w[g.idx(*y)], w[g.idx(*ys)]
            if not wy > wys:
                continue
            B = box(y, R)
            strand = [i for i, z in enumerate(pi) if z in B]
            clean = (strand == list(range(strand[0], strand[-1] + 1))) and (R < k < n - R)
            C = [z for z in pi if z in B and z != y]
            gC = sum(SC - w[g.idx(*z)] for z in C)
            stats['cases'] += 1
            # Phi^N
            w2 = w.copy()
            for z in B:
                iz = g.idx(*z)
                w2[iz] = SC if (z in piset and z != y) else 0
            W2 = w2[P].sum(1)
            M2 = W2.max()
            D = M - W                                        # deficit in omega (pi is maximal)
            c1 = np.zeros_like(w); c2 = np.zeros_like(w)
            for z in C:
                c1[g.idx(*z)] = SC - w[g.idx(*z)]
            for z in B:
                if z not in piset:
                    c2[g.idx(*z)] = w[g.idx(*z)]
            Lsig = gC + (c2 - c1)[P].sum(1)
            iy, iys = g.idx(*y), g.idx(*ys)
            has_y = np.any(P == iy, axis=1)
            Wpi2 = W2[pidx]
            # (a)
            if not np.array_equal(W2 - Wpi2, -D - Lsig + wy * (~has_y)):
                stats['a_fail'] += 1
            pi_max2 = (Wpi2 == M2)
            crit = bool(np.all((D + Lsig)[~has_y] >= wy))
            if crit != pi_max2:
                stats['b_fail'] += 1
            if clean and gC >= wy:
                stats['mlb_hyp'] += 1
                if not pi_max2:
                    stats['mlb_counter'] += 1
                    if len(examples) < 3:
                        sig = [g.xy(i) for i in P[int(np.argmax(W2))]]
                        examples.append((t, pi, y, ys, R, sig, int(M), int(M2), int(Wpi2), w.copy()))
            if not pi_max2:
                stats['pi_not_max'] += 1
                continue
            # unconditional part of (L1): bifurcations of pi in omega' other than y are bifurcations in omega
            for (k2, z, zs, fr) in turns(pi):
                if fr and z != y and w2[g.idx(*z)] == w2[g.idx(*zs)] and w[g.idx(*z)] != w[g.idx(*zs)]:
                    stats['L1u_fail'] += 1
            # (c)
            if not (wy >= 0 and w2[iy] == w2[iys]):
                stats['c_fail'] += 1
            a, b = pi[k - 1], pi[k + 1]
            for sidx in np.nonzero(W2 == M2)[0]:
                sig = [g.xy(i) for i in P[sidx]]
                if has_y[sidx]:
                    if D[sidx] != 0:
                        stats['d_fail'] += 1
                    continue
                trip = False
                if ys in sig:
                    j = sig.index(ys)
                    if 0 < j < n and {sig[j - 1], sig[j + 1]} == {a, b}:
                        trip = True
                if trip:
                    st = [y if z == ys else z for z in sig]
                    ok = is_saw(st) and sum(w[g.idx(*z)] for z in st) == M
                    if not ok:
                        stats['e_fail'] += 1
                    continue
                stats['unexplained'] += 1
                if D[sidx] + Lsig[sidx] != wy:
                    stats['f_fail'] += 1
                if D[sidx] == 0:
                    continue          # sigma already omega-maximal: explained by Psi = identity
                stats['unexpl_new'] += 1
                # Lemma S11 hypotheses
                if a in sig and b in sig:
                    ia, ib = sig.index(a), sig.index(b)
                    lo, hi = min(ia, ib), max(ia, ib)
                    Pint = sig[lo + 1:hi]
                    if all(z in B and z not in piset and z != ys for z in Pint):
                        s = (hi - lo - 2) // 2
                        rest = set(sig[:lo + 1] + sig[hi:]) | {y}
                        if continuation_exists(sig[-1], rest, 2 * s):
                            stats['s11_applicable'] += 1
                            # build sigma-tilde with one continuation (any continuation works since weights >= 0)
                            mid = [y]
                            base = sig[:lo + 1] + mid + sig[hi:]
                            # find an explicit continuation
                            cont = []
                            def rec(cur, used, left):
                                if left == 0:
                                    return True
                                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                                    q = (cur[0] + d[0], cur[1] + d[1])
                                    if q in rest or q in used:
                                        continue
                                    used.add(q); cont.append(q)
                                    if rec(q, used, left - 1):
                                        return True
                                    used.discard(q); cont.pop()
                                return False
                            rec(sig[-1], set(), 2 * s)
                            st = base + cont
                            if not (is_saw(st) and len(st) == n + 1 and st[0] == (0, 0)
                                    and sum(w[g.idx(*z)] for z in st) == M):
                                stats['s11_fail'] += 1
print(stats)
for ex in examples:
    t, pi, y, ys, R_, sig, M, M2, Wpi2, w = ex
    print(f"(ML-B) counterexample, trial {t}: y = {y}, y* = {ys}, M = {M}, M' = {M2}, W'_pi = {Wpi2}")
    print("   pi    =", pi)
    print("   sigma =", sig, "(an omega'-maximal walk)")
