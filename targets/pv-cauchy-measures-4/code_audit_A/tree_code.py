# Curated by Paata Ivanisvili
"""Section 8: the conditions (8.2), (8.3) can be satisfied step by step, and they give the separation used for trees without infinite branch.
Exact rational arithmetic. Toy model of Lemma 6.1(i): R_n = {(1+-delta_n) r : r in R_l, s_l a proper initial segment of s_n}; kappa_n is any positive number (here 2^-n * min gap)."""
from fractions import Fraction as Fr
from itertools import product
seqs = [()] + [s for L in range(1, 5) for s in product(range(2), repeat=L)]
seqs.sort(key=lambda s: (sum(s) + len(s), len(s), s)); assert all(seqs.index(s[:-1]) < i for i, s in enumerate(seqs) if s)
seqs = seqs[:31]; ini = lambda a, b: len(a) <= len(b) and b[:len(a)] == a
R, rho, kap, dl, tries = [[Fr(1)]], [Fr(1, 4)], [Fr(1)], [None], 0
for n in range(1, len(seqs)):
    s = seqs[n]; base = [r for l in range(n) if ini(seqs[l], s) for r in R[l]]; d = Fr(1, 2 ** (n + 4)) * min(kap + [Fr(1)])
    while True:
        new = sorted({(1 + e * d) * r for r in base for e in (1, -1)}); tries += 1
        old = {r for m in range(n) for r in R[m]}; ok = len(new) == 2 * len(base) and not old.intersection(new)
        ok = ok and all(abs(x - r) > rho[m] for m in range(n) if not ini(seqs[m], s) for r in R[m] for x in new)
        if ok: break
        d = d * Fr(5, 11)
    R.append(new); dl.append(d); allr = [r for m in range(n) for r in R[m]]
    gap = min([abs(x - y) for x in new for y in new if x != y] + [abs(x - y) for x in new for y in allr]); rho.append(gap / 3); kap.append(gap / 2 ** n)
bad = sum(1 for n in range(len(seqs)) for m in range(len(seqs)) if m != n and not ini(seqs[n], seqs[m]) for r in R[n] for x in R[m] if abs(x - r) <= rho[n])
ext = sum(1 for n in range(len(seqs)) if any(m > n and ini(seqs[n], seqs[m]) and any(abs(x - r) <= rho[n] for r in R[n] for x in R[m]) for m in range(len(seqs))))
print(f"{len(seqs)} nodes, depth up to {max(map(len, seqs))}, {sum(map(len, R))} radii, all in ({float(min(map(min, R))):.3f}, {float(max(map(max, R))):.3f}); trials for delta: {tries}")
print(f"violations of the separation (node t not extending s inside an interval of s): {bad} (expected 0); nodes with an extension inside their intervals: {ext}")
print('chain estimate, sum_{n>q} 2 delta_n <= kappa_q for all q:', all(sum(2 * d for d in dl[q + 1:]) <= kap[q] for q in range(1, len(seqs))), '; smallest delta: 2^-%d' % (dl[-1].denominator.bit_length() - dl[-1].numerator.bit_length()))
# Lemma 7.1(a): worst case of the scalar recursion g -> g - chi|n|/pi - eta g, |n| -> (1-chi)|n| + eta, |n_0| = (pi/8) g_0
import math, random
random.seed(1); worst = 9; wn = 0
for trial in range(20000):
    g, n = 1., math.pi / 8
    for k in range(40):
        eta = 2. ** (-k - 5); c = random.choice([0, 1, random.random()]); g, n = g - c * n / math.pi - eta * g, (1 - c) * n + eta; worst = min(worst, g); wn = max(wn, n)
print(f"Lemma 7.1(a): smallest g_n/g_0 in 20000 random runs {worst:.4f} (claimed >= 1/2), largest |n_n|/g_0 {wn:.4f} (claimed <= pi/4 = {math.pi/4:.4f})")
