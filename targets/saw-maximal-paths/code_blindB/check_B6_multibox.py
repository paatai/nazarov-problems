"""Evidence for the unconditional claim in B6 with several surgery boxes.

omega random (values in Theta incl. 0, 1), pi omega-maximal, S = free turns of pi with omega_y > omega_y*,
pairwise at l^infinity distance > 2R + 2; neutralising surgery in every box B_R(y), y in S.
Whenever pi stays maximal in omega', check: every bifurcation of pi in omega' outside S is a bifurcation
of pi in omega. Also record whether every y in S is a bifurcation in omega' (trivial).
"""
import sys
import itertools
import numpy as np
from saw_tools import SAWSet, ystar, free_turns, box

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
R = int(sys.argv[3]) if len(sys.argv) > 3 else 1
trials = int(sys.argv[4]) if len(sys.argv) > 4 else 2000
d = 2
S = SAWSet(n, d, pad=R + 2)
g = S.grid
TOL = 1e-9
st = dict(trials=0, multi=0, pi_max_after=0, checked=0, fail=0, boundary_case=0)

for t in range(trials):
    m = rng.integers(0, 3)
    inner = sorted(rng.choice([0.25, 0.5, 0.75], size=m, replace=False).tolist())
    theta = np.array([0.0] + inner + [1.0])
    probs = rng.dirichlet(np.ones(len(theta)))
    om = rng.choice(theta, size=g.size, p=probs)
    M, imax, W = S.maximal(om)
    pi = S.walks[int(rng.choice(imax))]
    cands = [k for k in free_turns(pi) if om[g.idx(pi[k])] > om[g.idx(ystar(pi, k))] + TOL]
    rng.shuffle(cands)
    Ssel = []
    for k in cands:
        if all(max(abs(a - b) for a, b in zip(pi[k], pi[j])) > 2 * R + 2 for j in Ssel):
            Ssel.append(k)
    if not Ssel:
        continue
    st["trials"] += 1
    if len(Ssel) >= 2:
        st["multi"] += 1
    piset = set(pi)
    om2 = om.copy()
    inbox = set()
    for k in Ssel:
        y, ys = pi[k], ystar(pi, k)
        for z in box(y, R):
            inbox.add(z)
            iz = g.idx(z)
            if z == y or z == ys:
                om2[iz] = 0.0
            elif z in piset:
                om2[iz] = 1.0
            else:
                om2[iz] = 0.0
    W2 = S.weights(om2)
    ip = S.pos[pi]
    if W2[ip] < W2.max() - TOL:
        continue
    st["pi_max_after"] += 1
    for kk in free_turns(pi):
        if kk in Ssel:
            assert abs(om2[g.idx(pi[kk])] - om2[g.idx(ystar(pi, kk))]) < TOL
            continue
        z, zs = pi[kk], ystar(pi, kk)
        if abs(om2[g.idx(z)] - om2[g.idx(zs)]) < TOL:
            st["checked"] += 1
            if (z in inbox) != (zs in inbox):
                st["boundary_case"] += 1
            if abs(om[g.idx(z)] - om[g.idx(zs)]) > TOL:
                st["fail"] += 1

print("n =", n, "R =", R)
for key, val in st.items():
    print(f"  {key}: {val}")
