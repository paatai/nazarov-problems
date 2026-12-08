"""Search for a counterexample to (L1) of (ML-B) with |S| = 1:
omega in {0,1}, pi omega-maximal, y = pi_k an R-clean free turn with g_y >= omega_y and omega_y > omega_y*,
neutralising surgery in B_R(y), and pi NOT omega'-maximal.
"""
import sys
import numpy as np
from saw_tools import SAWSet, ystar, free_turns, box

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
R = int(sys.argv[3]) if len(sys.argv) > 3 else 2
trials = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
d = 2
S = SAWSet(n, d, pad=R + 2)
g = S.grid
TOL = 1e-9
found = []
stat = dict(trials=0, clean_turns=0, L1_fail=0)


def r_clean(pi, k):
    if not (R < k < n - R):
        return False
    y = pi[k]
    idx = [j for j, v in enumerate(pi) if max(abs(a - b) for a, b in zip(v, y)) <= R]
    return idx == list(range(idx[0], idx[-1] + 1))


for t in range(trials):
    q = rng.uniform(0.15, 0.5)
    theta = np.array([0.0, 1.0]) if rng.random() < 0.7 else np.array([0.0, 0.5, 1.0])
    probs = np.array([1 - q, q]) if len(theta) == 2 else np.array([1 - q, q / 2, q / 2])
    om = rng.choice(theta, size=g.size, p=probs)
    M, imax, W = S.maximal(om)
    stat["trials"] += 1
    for i_pi in imax[:20]:
        pi = S.walks[int(i_pi)]
        piset = set(pi)
        for k in free_turns(pi):
            y, ys = pi[k], ystar(pi, k)
            if not (om[g.idx(y)] > om[g.idx(ys)] + TOL and r_clean(pi, k)):
                continue
            B = box(y, R)
            gy = sum(1 - om[g.idx(z)] for z in B if z in piset and z != y)
            if gy < om[g.idx(y)] - TOL:
                continue
            stat["clean_turns"] += 1
            om2 = om.copy()
            for z in B:
                iz = g.idx(z)
                om2[iz] = 1.0 if (z in piset and z != y) else 0.0
            W2 = S.weights(om2)
            if W2[int(i_pi)] < W2.max() - TOL:
                stat["L1_fail"] += 1
                if len(found) < 5:
                    j = int(np.argmax(W2))
                    ones = sorted(g.vertex(v) for v in np.nonzero(om > 0)[0] if max(abs(c) for c in g.vertex(v)) <= n)
                    found.append(dict(pi=pi, k=k, y=y, ys=ys, gy=gy, M=M, Wpi2=W2[int(i_pi)], M2=W2.max(),
                                      sigma=S.walks[j], Wsig=W[j], omega_nonzero=[(v, om[g.idx(v)]) for v in ones]))

print(stat)
for f in found[:3]:
    print("----")
    for key, val in f.items():
        print(key, ":", val)
