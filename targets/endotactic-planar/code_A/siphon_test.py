# Curated by Paata Ivanisvili
"""Sanity test (floating point, not part of the proof) of Lemma 7 of constructor_A.md (repulsion by the origin).

Random weakly reversible networks on 3 species with complexes in {0,..,3}^3 and dim S = 3.  Condition (C): for no w > 0 is the set
of complexes minimizing <w,.> a union of linkage classes.  (C) is decided exactly by linear programming over all unions T of
linkage classes: is there w >= 1 (coordinatewise, after scaling), <w,Q-Q0> = 0 on T and >= 1 outside T?
For networks with (C) the function h(u) = sum(u_i log u_i - u_i) must decrease near 0 for all rates in [0.2,5];
for networks without (C) no statement is made (the test shows that the condition is not void)."""
import itertools
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(7)

def random_net():
    classes = []; used = set()
    for _ in range(rng.integers(2, 4)):
        pts = {tuple(x) for x in rng.integers(0, 4, (rng.integers(2, 4), 3))} - used
        if len(pts) >= 2: classes.append([np.array(p, float) for p in pts]); used |= pts
    return classes

def condition(classes):
    Q = [q for c in classes for q in c]; lab = [i for i, c in enumerate(classes) for _ in c]
    for r in range(1, len(classes) + 1):
        for T in itertools.combinations(range(len(classes)), r):
            q0 = classes[T[0]][0]
            Aeq = [q - q0 for q, l in zip(Q, lab) if l in T]; Aub = [-(q - q0) for q, l in zip(Q, lab) if l not in T]
            res = linprog(np.zeros(3), A_ub=np.array(Aub) if Aub else None, b_ub=-np.ones(len(Aub)) if Aub else None,
                          A_eq=np.array(Aeq), b_eq=np.zeros(len(Aeq)), bounds=[(1, None)] * 3)
            if res.status == 0: return False
    return True

good = bad = viol = pts = 0; low = np.inf
while good < 300:
    cl = random_net()
    if len(cl) < 2: continue
    R = [(c[i], c[(i + 1) % len(c)] - c[i]) for c in cl for i in range(len(c))]
    P = np.array([p for p, _ in R]); V = np.array([v for _, v in R])
    if np.linalg.matrix_rank(V) < 3: continue
    if not condition(cl): bad += 1; continue
    good += 1
    for _ in range(3000):
        om = 10 ** rng.uniform(2.3, 5) * rng.dirichlet(np.ones(3) * rng.choice([0.3, 1, 5]))
        if rng.random() < 0.5: om = om + 0                      # generic direction
        else:                                                   # near a direction where two complexes balance
            i, j = rng.integers(0, len(P), 2); n = P[i] - P[j]
            if n @ n > 0: om = om - (om @ n) / (n @ n) * n + rng.uniform(-3, 3) * n
        if om.min() < 60: continue
        e = -(P @ om); lv = V @ om; top = e.max(); w = np.exp(e - top)
        val = np.sum(w * np.where(lv > 0, 0.2, 5.0) * lv); pts += 1          # = -(dh/dt)/max monomial, worst case
        low = min(low, val); viol += val <= 0
print(f"networks with (C): {good}, without (C): {bad}; points tested {pts}, violations {viol}, smallest value {low:.3f}")
