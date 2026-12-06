"""Exact check of the locality claim for the surgery of Lemma 4.2 (Claim 4.3 of the paper), d = 2.
Numerical evidence only; the claim is proved in the paper.

Instance: a random integer environment w on the box [0, x], x = (X, Y); a uniformly random maximal path pi; parameters
a < b, D0 >= 0, R >= 1; the good turns of pi, i.e. turns y = pi_k with
  (g1) R + 3 <= k <= n - R - 3,  (g2) w_y <= b and w_y - w_{y*} <= D0,
  (g3) sum_{i=k-R}^{k-1} (b - w_{pi_i})^+ > D0 and sum_{i=k+1}^{k+R} (b - w_{pi_i})^+ > D0;
a random set S of good turns at pairwise index distance >= 2R + 5; and w' = T(w, pi, S):
  w'_y = w'_{y*} = b,  w' = max(w, b) on the other sites of pi in B(y),  w' = min(w, a) on the other sites of B(y),
  where B(y) is the l1-ball of radius R + 2 about y (sites outside [0, x] are irrelevant for paths from 0 to x).
Checked, exactly:
  (c1) pi is maximal in w';
  (c2) every excursion pi'(z0, z1) of every maximal path pi' of w' off pi has the same w-weight as pi(z0, z1), or equals
       {y*} for some y in S.  Given (c1), the excursions of maximal paths of w' are exactly the off-pi segments E from
       z0 to z1 (z0, z1 on pi) with W'_E = W'_{pi(z0,z1)}; for each z0 a lexicographic dynamic program (maximise W', then
       minimise W) over segments with all interior sites off pi finds, for every z1, the smallest W among the
       W'-maximal segments, and (c2) fails iff that W is < W_{pi(z0,z1)} (W <= W_{pi(z0,z1)} always, as pi is maximal
       in w) for a segment other than an allowed {y*}.  No enumeration (and no cap) is needed;
  (c3) S is contained in bif(pi, w'), which is contained in S u bif(pi, w);
  (c4) |Pi_max(w')| <= |Pi_max(w)| * 2^|S|  (exact counts).
Mutants, to show that the checker has power: 'nog3' drops (g3); 'sep2' uses separation 2 instead of 2R + 5;
'boxR' uses balls of radius R instead of R + 2 for the max/min operations (y and y* are still set to b).

Usage: python3 surgery_check.py MUTANT N_PER_LAW SEED  (MUTANT in none, nog3, sep2, boxR)
"""
import sys
from multiprocessing import Pool

import numpy as np

LAWS = {
    "geom0.5": lambda rng, sh: rng.geometric(0.5, size=sh) - 1,
    "geom0.3": lambda rng, sh: rng.geometric(0.3, size=sh) - 1,
    "twosided": lambda rng, sh: rng.geometric(0.4, size=sh) - rng.geometric(0.4, size=sh),
    "unif0-3": lambda rng, sh: rng.integers(0, 4, size=sh),
    "heavy": lambda rng, sh: np.floor(rng.random(sh) ** (-2.0 / 3.0)).astype(np.int64) - 1,
    "bern": lambda rng, sh: rng.integers(0, 2, size=sh),
}


def forward(w, X, Y):
    F = [[0] * (Y + 1) for _ in range(X + 1)]
    C = [[0] * (Y + 1) for _ in range(X + 1)]
    for i in range(X + 1):
        for j in range(Y + 1):
            if i == 0 and j == 0:
                F[0][0], C[0][0] = w[0][0], 1
                continue
            best, cnt = None, 0
            for (p, q) in ((i - 1, j), (i, j - 1)):
                if p >= 0 and q >= 0:
                    if best is None or F[p][q] > best:
                        best, cnt = F[p][q], C[p][q]
                    elif F[p][q] == best:
                        cnt += C[p][q]
            F[i][j], C[i][j] = best + w[i][j], cnt
    return F, C


def backward(w, X, Y):
    G = [[0] * (Y + 1) for _ in range(X + 1)]
    C = [[0] * (Y + 1) for _ in range(X + 1)]
    for i in range(X, -1, -1):
        for j in range(Y, -1, -1):
            if i == X and j == Y:
                G[i][j], C[i][j] = w[i][j], 1
                continue
            best, cnt = None, 0
            for (p, q) in ((i + 1, j), (i, j + 1)):
                if p <= X and q <= Y:
                    if best is None or G[p][q] > best:
                        best, cnt = G[p][q], C[p][q]
                    elif G[p][q] == best:
                        cnt += C[p][q]
            G[i][j], C[i][j] = best + w[i][j], cnt
    return G, C


def random_max_path(w, X, Y, rng):
    F, Cf = forward(w, X, Y)
    G, Cb = backward(w, X, Y)
    Wmax = F[X][Y]
    path = [(0, 0)]
    i = j = 0
    while (i, j) != (X, Y):
        opts, wts = [], []
        for (p, q) in ((i + 1, j), (i, j + 1)):
            if p <= X and q <= Y and F[i][j] + G[p][q] == Wmax:
                opts.append((p, q))
                wts.append(Cb[p][q])
        tot = sum(wts)
        r = int(rng.integers(tot))
        k = 0
        while r >= wts[k]:
            r -= wts[k]
            k += 1
        i, j = opts[k]
        path.append((i, j))
    return path, Wmax, Cf[X][Y]


def turn_list(path):
    return [k for k in range(1, len(path) - 1)
            if (path[k][0] - path[k - 1][0], path[k][1] - path[k - 1][1])
            != (path[k + 1][0] - path[k][0], path[k + 1][1] - path[k][1])]


def star(path, k):
    return (path[k - 1][0] + path[k + 1][0] - path[k][0], path[k - 1][1] + path[k + 1][1] - path[k][1])


def good_turns(w, path, a, b, D0, R, mutant):
    n = len(path) - 1
    out = []
    for k in turn_list(path):
        if not (R + 3 <= k <= n - R - 3):
            continue
        (yi, yj), (si, sj) = path[k], star(path, k)
        if not (w[yi][yj] <= b and w[yi][yj] - w[si][sj] <= D0):
            continue
        if mutant != "nog3":
            s1 = sum(max(b - w[path[i][0]][path[i][1]], 0) for i in range(k - R, k))
            s2 = sum(max(b - w[path[i][0]][path[i][1]], 0) for i in range(k + 1, k + R + 1))
            if not (s1 > D0 and s2 > D0):
                continue
        out.append(k)
    return out


def surgery(w, path, S, a, b, R, X, Y, mutant):
    rad = R if mutant == "boxR" else R + 2
    w2 = [row[:] for row in w]
    onpath = set(path)
    for k in S:
        y, ys = path[k], star(path, k)
        for i in range(max(0, y[0] - rad), min(X, y[0] + rad) + 1):
            for j in range(max(0, y[1] - rad), min(Y, y[1] + rad) + 1):
                if abs(i - y[0]) + abs(j - y[1]) > rad:
                    continue
                z = (i, j)
                if z in onpath:
                    w2[i][j] = max(w[i][j], b)
                else:
                    w2[i][j] = min(w[i][j], a)
        w2[y[0]][y[1]] = b
        w2[ys[0]][ys[1]] = b
    return w2


def check_c2(w, w2, path, S, X, Y):
    """True iff (c2) holds (assuming (c1)); returns (ok, c1_violated_by_some_segment)."""
    n = len(path) - 1
    onpath = set(path)
    Sset = set(S)
    turns = set(turn_list(path))
    pre_w = [0] * (n + 2)
    pre_w2 = [0] * (n + 2)
    for k, (i, j) in enumerate(path):
        pre_w[k + 1] = pre_w[k] + w[i][j]
        pre_w2[k + 1] = pre_w2[k] + w2[i][j]
    ok, c1bad = True, False
    for k0 in range(0, n - 1):
        # single-site segments (k1 = k0 + 2): the only off-pi candidate is pi_{k0+1}^*
        k = k0 + 1
        if k in turns:
            si, sj = star(path, k)
            WP, WP2 = w[path[k][0]][path[k][1]], w2[path[k][0]][path[k][1]]
            if w2[si][sj] > WP2:
                c1bad = True
            elif w2[si][sj] == WP2 and w[si][sj] != WP and k not in Sset:
                ok = False
        if k0 + 3 > n:
            continue
        i0, j0 = path[k0]
        best = {}
        for i in range(i0, X + 1):
            for j in range(j0, Y + 1):
                if (i, j) == (i0, j0) or (i, j) in onpath:
                    continue
                cand = None
                for (p, q) in ((i - 1, j), (i, j - 1)):
                    if p < i0 or q < j0:
                        continue
                    if (p, q) == (i0, j0):
                        v = (w2[i][j], -w[i][j])
                    elif (p, q) in best:
                        bp = best[(p, q)]
                        v = (bp[0] + w2[i][j], bp[1] - w[i][j])
                    else:
                        continue
                    if cand is None or v > cand:
                        cand = v
                if cand is not None:
                    best[(i, j)] = cand
        for k1 in range(k0 + 3, n + 1):
            z1 = path[k1]
            cand = None
            for (p, q) in ((z1[0] - 1, z1[1]), (z1[0], z1[1] - 1)):
                if (p, q) in best:
                    if cand is None or best[(p, q)] > cand:
                        cand = best[(p, q)]
            if cand is None:
                continue
            WP2 = pre_w2[k1] - pre_w2[k0 + 1]
            WP = pre_w[k1] - pre_w[k0 + 1]
            if cand[0] > WP2:
                c1bad = True
            elif cand[0] == WP2 and -cand[1] < WP:
                ok = False
    return ok, c1bad


def one_instance(rng, law, mutant):
    X, Y = int(rng.integers(10, 31)), int(rng.integers(10, 31))
    R = int(rng.integers(1, 4))
    a = int(rng.integers(-1, 3))
    b = a + int(rng.integers(1, 3))
    D0 = int(rng.integers(0, 4))
    w = LAWS[law](rng, (X + 1, Y + 1)).astype(np.int64).tolist()
    path, Wmax, cnt = random_max_path(w, X, Y, rng)
    gt = good_turns(w, path, a, b, D0, R, mutant)
    L = 2 if mutant == "sep2" else 2 * R + 5
    S = []
    for k in rng.permutation(gt):
        if all(abs(int(k) - s) >= L for s in S):
            S.append(int(k))
    if not S:
        return None
    S.sort()
    w2 = surgery(w, path, S, a, b, R, X, Y, mutant)
    F2, C2 = forward(w2, X, Y)
    viol = []
    if sum(w2[i][j] for (i, j) in path) != F2[X][Y]:
        viol.append("c1")
    ok2, c1bad = check_c2(w, w2, path, S, X, Y)
    if c1bad and "c1" not in viol:
        viol.append("c1")
    if not ok2:
        viol.append("c2")
    bif_old = {k for k in turn_list(path) if w[path[k][0]][path[k][1]] == w[star(path, k)[0]][star(path, k)[1]]}
    bif_new = {k for k in turn_list(path) if w2[path[k][0]][path[k][1]] == w2[star(path, k)[0]][star(path, k)[1]]}
    if not (set(S) <= bif_new <= (set(S) | bif_old)):
        viol.append("c3")
    if C2[X][Y] > cnt * 2 ** len(S):
        viol.append("c4")
    return viol, len(S), (X, Y, R, a, b, D0)


def task(args):
    mutant, law, N, seed = args
    rng = np.random.default_rng([seed, sum(map(ord, law)), sum(map(ord, mutant))])
    done = bad = totS = tried = 0
    kinds = {}
    examples = []
    while done < N and tried < 50 * N:
        tried += 1
        r = one_instance(rng, law, mutant)
        if r is None:
            continue
        viol, nS, par = r
        done += 1
        totS += nS
        if viol:
            bad += 1
            for v in viol:
                kinds[v] = kinds.get(v, 0) + 1
            if len(examples) < 2:
                examples.append((par, nS, viol))
    return mutant, law, done, totS, bad, kinds, examples


if __name__ == "__main__":
    mutant = sys.argv[1]
    N = int(sys.argv[2])
    seed = int(sys.argv[3])
    jobs = [(mutant, law, N, seed) for law in LAWS]
    with Pool(min(6, len(jobs))) as pool:
        res = pool.map(task, jobs)
    tot_done = tot_S = tot_bad = 0
    for (mut, law, done, totS, bad, kinds, ex) in res:
        tot_done += done
        tot_S += totS
        tot_bad += bad
        print(f"mutant={mut:5s} law={law:9s} instances={done:5d} sum|S|={totS:6d} violations={bad:5d} "
              f"kinds={kinds} examples(X,Y,R,a,b,D0)={ex}", flush=True)
    print(f"TOTAL mutant={mutant} instances={tot_done} sum|S|={tot_S} instances with a violation={tot_bad}", flush=True)
