"""Randomised exhaustive checks of B1(a)-(f), B2, and the unconditional bifurcation claim of B6.

For each trial: random omega with values in a finite Theta (containing 0 and 1), an omega-maximal pi,
a free turn y of pi with omega_y > omega_y*, a random box B containing y, y*, pi_{k-1}, pi_{k+1};
then every SAW of length n is examined. Evidence only (finite cases).
"""
import sys
import numpy as np
from saw_tools import SAWSet, ystar, free_turns, switch, unit_vectors, add

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
trials = int(sys.argv[3]) if len(sys.argv) > 3 else 300
d = 2
S = SAWSet(n, d, pad=4)
g = S.grid
N = len(S.walks)
TOL = 1e-9

stats = dict(trials=0, pi_max_after=0, b_equiv_fail=0, a_fail=0, d_fail=0, e_fail=0, f_fail=0,
             f_class=0, B2_applicable=0, B2_E_checked=0, B2_fail=0, bif_claim_checked=0, bif_claim_fail=0)


def continuations(start, length, forbidden, limit=50):
    out = []
    path = []
    seen = set(forbidden)

    def rec(x):
        if len(out) >= limit:
            return
        if len(path) == length:
            out.append(tuple(path))
            return
        for s in unit_vectors(d):
            z = add(x, s)
            if z not in seen:
                seen.add(z)
                path.append(z)
                rec(z)
                path.pop()
                seen.discard(z)

    rec(start)
    return out


MODE = sys.argv[4] if len(sys.argv) > 4 else "mixed"


def random_theta():
    if MODE == "sparse":
        q = rng.uniform(0.1, 0.35)
        return np.array([0.0, 1.0]), np.array([1 - q, q])
    m = rng.integers(0, 3)
    inner = sorted(rng.choice([0.25, 0.5, 0.75, 1 / 3, 2 / 3], size=m, replace=False).tolist())
    theta = [0.0] + inner + [1.0]
    probs = rng.dirichlet(np.ones(len(theta)))
    return np.array(theta), probs


for t in range(trials):
    if MODE == "onpi":
        pi0 = S.walks[int(rng.integers(0, N))]
        ft = free_turns(pi0)
        if not ft:
            continue
        k0 = int(rng.choice(ft))
        om = np.zeros(g.size)
        pdens = rng.uniform(0.2, 0.8)
        for jj, v in enumerate(pi0):
            if jj == k0 or rng.random() < pdens:
                om[g.idx(v)] = 1.0
    else:
        theta, probs = random_theta()
        om = rng.choice(theta, size=g.size, p=probs)
    M, imax, W = S.maximal(om)
    if MODE == "onpi":
        i_pi = S.pos[pi0]
        assert W[i_pi] >= M - TOL
    else:
        i_pi = int(rng.choice(imax))
    pi = S.walks[i_pi]
    cands = [k for k in free_turns(pi) if om[g.idx(pi[k])] > om[g.idx(ystar(pi, k))] + TOL]
    if not cands:
        continue
    k = int(rng.choice(cands))
    y, ys = pi[k], ystar(pi, k)
    pts = [y, ys, pi[k - 1], pi[k + 1]]
    ext = 3 if MODE == "sparse" else 3
    lo = [min(p[i] for p in pts) - int(rng.integers(0, ext)) for i in range(d)]
    hi = [max(p[i] for p in pts) + int(rng.integers(0, ext)) for i in range(d)]
    B = [(a, b) for a in range(lo[0], hi[0] + 1) for b in range(lo[1], hi[1] + 1)]
    Bset = set(B)
    if any(abs(c) > g.L for z in B for c in z):
        continue
    stats["trials"] += 1
    piset = set(pi)
    C = [z for z in B if z in piset and z != y]
    om2 = om.copy()
    f1 = np.zeros(g.size)
    f2 = np.zeros(g.size)
    f3 = np.zeros(g.size)
    for z in B:
        iz = g.idx(z)
        if z == y or z == ys:
            om2[iz] = 0.0
        elif z in piset:
            om2[iz] = 1.0
            f1[iz] = 1.0 - om[iz]
        else:
            om2[iz] = 0.0
            f3[iz] = om[iz]
    f2[g.idx(ys)] = om[g.idx(ys)]
    sumC = sum(1.0 - om[g.idx(z)] for z in C)
    W2 = S.weights(om2)
    Dsig = W[i_pi] - W
    Lsig = sumC - f1[S.idx].sum(axis=1) + f2[S.idx].sum(axis=1) + f3[S.idx].sum(axis=1)
    has_y = (S.idx == g.idx(y)).any(axis=1)
    has_ys = (S.idx == g.idx(ys)).any(axis=1)
    wy = om[g.idx(y)]
    lhs = W2 - W2[i_pi]
    rhs = -Dsig - Lsig + wy * (~has_y)
    if np.abs(lhs - rhs).max() > 1e-7:
        stats["a_fail"] += 1
    pi_max2 = W2[i_pi] >= W2.max() - TOL
    crit = np.all(Dsig[~has_y] + Lsig[~has_y] >= wy - TOL)
    if pi_max2 != crit:
        stats["b_equiv_fail"] += 1
    if not pi_max2:
        continue
    stats["pi_max_after"] += 1
    M2 = W2[i_pi]
    imax2 = np.nonzero(W2 >= M2 - TOL)[0]
    maxset = set(imax.tolist())
    pkm, pkp = pi[k - 1], pi[k + 1]
    for i in imax2:
        w = S.walks[i]
        if has_y[i]:
            if i not in maxset:
                stats["d_fail"] += 1
            continue
        cons = False
        if has_ys[i]:
            j = w.index(ys)
            if 0 < j < n and {w[j - 1], w[j + 1]} == {pkm, pkp}:
                cons = True
        if cons:
            if i not in maxset:
                st = list(w)
                st[j] = y
                st = tuple(st)
                ok = (st in S.pos) and (S.pos[st] in maxset) and (j in free_turns(st)) and switch(st, j) == w
                if not ok:
                    stats["e_fail"] += 1
            continue
        stats["f_class"] += 1
        if abs(Dsig[i] + Lsig[i] - wy) > 1e-7:
            stats["f_fail"] += 1
        ws = set(w)
        if pkm in ws and pkp in ws:
            a, b = sorted((w.index(pkm), w.index(pkp)))
            P = w[a:b + 1]
            interior = P[1:-1]
            if all(z in Bset and z not in piset and z != ys for z in interior):
                s2 = len(P) - 3
                forb = (ws - set(interior)) | {y}
                Es = continuations(w[-1], s2, forb)
                if Es:
                    stats["B2_applicable"] += 1
                for E in Es:
                    stats["B2_E_checked"] += 1
                    rep = (pkm, y, pkp) if w[a] == pkm else (pkp, y, pkm)
                    st = w[:a] + rep + w[b + 1:] + E
                    j0 = st.index(y)
                    back = (st[:j0 - 1] + P + st[j0 + 2:])[:n + 1]
                    if not (len(set(st)) == n + 1 and S.pos[st] in maxset and back == w):
                        stats["B2_fail"] += 1
    # unconditional claim of B6 (single box version: S = {y})
    for kk in free_turns(pi):
        if kk == k:
            continue
        z, zs = pi[kk], ystar(pi, kk)
        if abs(om2[g.idx(z)] - om2[g.idx(zs)]) < TOL:
            stats["bif_claim_checked"] += 1
            if abs(om[g.idx(z)] - om[g.idx(zs)]) > TOL:
                stats["bif_claim_fail"] += 1

print("n =", n, "seed =", sys.argv[1] if len(sys.argv) > 1 else 1)
for key, val in stats.items():
    print(f"  {key}: {val}")
