# Curated by Paata Ivanisvili
# (1) The two implementations of the sharp-core agree on random sets.  (2) Consistency: the core A_delta is contained in A^sharp (Section 5.2 of the
# paper), so no end point may be more restrictive than the one of A_delta, which is computed here from its definition (intervals with the end point x).
import numpy as np, exact_sharp as E, fast_sharp as F
rng = np.random.default_rng(5); worst = 0; out = 0; n2 = 0
def in_core_delta(x, B, delta):
    for y in [p for p, q in B if q <= x]:
        if sum(q-p for p, q in B if y <= p and q <= x) > delta*(x-y)*(1-1e-12): return False
    for z in [q for p, q in B if p >= x]:
        if sum(q-p for p, q in B if x <= p and q <= z) > delta*(z-x)*(1-1e-12): return False
    return True
for it in range(1500):
    m = rng.integers(1, 7); x = np.sort(rng.random(2*m)); w = rng.random()**(2 if it % 2 else 6); delta = rng.uniform(.03, .97)
    B = [(float(a), float(a+(b-a)*w)) for a, b in zip(x[::2], x[1::2])]
    c1, c2 = E.core(B, delta), F.core(B, delta); d1 = [t for t in c1 if t[1]-t[0] > 1e-9]; d2 = [t for t in c2 if t[1]-t[0] > 1e-9]
    assert len(d1) == len(d2), (B, delta, d1, d2)
    worst = max([worst]+[abs(u-v) for s, t in zip(d1, d2) for u, v in zip(s, t)])
    for x0 in rng.random(200):
        if any(p <= x0 <= q for p, q in B): continue
        if in_core_delta(x0, B, delta): n2 += 1; out += not any(a-1e-9 <= x0 <= b+1e-9 for a, b in c2)
print("largest difference of end points of the two implementations: %.1e" % worst)
print("points of A_delta tested: %d, outside the computed sharp-core: %d" % (n2, out))
