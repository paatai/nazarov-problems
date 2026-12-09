"""Paper auditor 1 (v4): independent checks of Section 12 and of Section 11 constants / Proposition 11.21.

A. closed form of the one-free-zero ratio; untwisted values
B. atom rows of code_D/twist_search_out.txt and twist_search2_out.txt: count, distinct (s, g, N), all equal
C. gs2_structure.txt (rerun of general_search2.py with structure dump): table identical to the stored output,
   number of starts per measure, deviation of |a_j| from binomial shape, shape of the winning sets
D. PG(2,q), q = 2, 3, 4: maximum |X||Y| over incidence-free pairs vs Haemers q(q - sqrt q + 1)^2 and q n^2/(q+1)^2
E. constants of Section 11 recomputed
F. Lemma 11.7 by an exact sweep over t (arcs given exactly), random and adversarial families
Run with: OMP_NUM_THREADS=1 nice -n 10 python3 audit1_v4_checks.py > audit1_v4_checks.txt
"""
import itertools
import math
import os
import re
from math import comb, log, pi, sqrt

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CODE_D = os.path.join(HERE, "../../../targets/rademacher-exponent/code_D")
fails = []


def check(name, ok, detail=""):
    print(("ok    " if ok else "FAIL  ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


print("A. One free zero (p = 1, arc G of length g, f = (phi_0 - phi_1)/sqrt 2)")
for g, paper in ((1 / 16, 7.82), (1 / 64, 11.98)):
    exact = -log(g - math.sin(pi * g) / pi)
    approx = log(6 / (pi ** 2 * g ** 3))
    check("g=1/%d: log ratio %.4f (paper %.2f), log(6/(pi^2 g^3)) = %.4f" % (round(1 / g), exact, paper, approx),
          round(exact, 2) == paper)
# integral of 2 sin^2(pi theta) over [-g/2, g/2] equals g - sin(pi g)/pi
for g in (0.3, 1 / 16):
    th = np.linspace(-g / 2, g / 2, 200001)
    val = np.trapezoid(2 * np.sin(pi * th) ** 2, th)
    check("g=%.4f: int 2 sin^2 = g - sin(pi g)/pi" % g, abs(val - (g - math.sin(pi * g) / pi)) < 1e-10)
check("untwisted log(1/g): 1/4 -> 1.39, 1/16 -> 2.77, 1/64 -> 4.16",
      (round(log(4), 2), round(log(16), 2), round(log(64), 2)) == (1.39, 2.77, 4.16))

print("B. Atom rows of the twisted-product searches")
rows = []
for fn in ("twist_search_out.txt", "twist_search2_out.txt"):
    for line in open(os.path.join(CODE_D, fn)):
        m = re.match(r"N=\s*(\d+) s=(\d) g=1/\s*(\d+) \|\s*([\d.]+) \|\s*([\d.]+)", line)
        if m and int(m.group(2)) >= 2:
            rows.append((fn, int(m.group(2)), int(m.group(3)), int(m.group(1)), float(m.group(4)), float(m.group(5))))
        m = re.match(r"g=1/\s*(\d+) s=(\d) N=\s*(\d+): untwisted\s+([\d.]+)\s+best twisted\s+([\d.]+)", line)
        if m:
            rows.append((fn, int(m.group(2)), int(m.group(1)), int(m.group(3)), float(m.group(4)), float(m.group(5))))
n1 = sum(r[0] == "twist_search_out.txt" for r in rows)
n2 = len(rows) - n1
triples = {(r[1], r[2], r[3]) for r in rows}
print("      rows: %d in twist_search_out.txt, %d in twist_search2_out.txt; s values %s; g values 1/%s; N values %s"
      % (n1, n2, sorted({r[1] for r in rows}), sorted({r[2] for r in rows}), sorted({r[3] for r in rows})))
check("44 atom rows, all with best twisted = untwisted", len(rows) == 44 and all(r[4] == r[5] for r in rows))
check("distinct (s, g, N) among the 44 rows: %d" % len(triples), len(triples) == 32)
vals = {(s, g): sorted({r[4] for r in rows if (r[1], r[2]) == (s, g)}) for s in (2, 3, 4) for g in (4, 16)}
print("      untwisted log ratios by (s, 1/g):", vals)

print("C. Arbitrary sets: rerun of general_search2.py with structure dump")
mine = open(os.path.join(HERE, "gs2_structure.txt")).read().splitlines()
orig = open(os.path.join(CODE_D, "general_search2_out.txt")).read().splitlines()
keep = lambda L: [x for x in L if re.match(r"^\s*\d+ \|", x) or "|a_k| of best f" in x]
check("table rows and |a_k| rows identical to code_D/general_search2_out.txt (%d lines)" % len(keep(orig)),
      keep(mine) == keep(orig))
starts = [int(m.group(2)) for m in (re.search(r"starts: (\d+) initial \+ 4 basin hops = (\d+)", x) for x in mine) if m]
print("      alternating minimisations per measure (mu = 2^-2..2^-10, incl. 4 basin hops):", starts)
check("starts per measure range %d..%d (paper: 'about 25')" % (min(starts), max(starts)), (min(starts), max(starts)) == (14, 26))
e = None
summary = []
for x in mine:
    m = re.match(r"^\s*(\d+) \|", x)
    if m:
        e = int(m.group(1))
        summary.append({"e": e, "classes": [], "rows": []})
    m = re.match(r"\s+cells=\s*(\d+) arcs=(\[.*?\]) P=([\d.]+) dep=(\[.*?\]) .*rel\(.*?\)=\[(.*)\]", x)
    if m:
        summary[-1]["classes"].append((int(m.group(1)), len(eval(m.group(2))), float(m.group(3)), m.group(5)))
    if "a_k (phase-normalised)" in x:
        zs = [complex(t.replace("i", "j")) for t in x.split(":")[1].split()]
        summary[-1]["a"] = np.array(zs)
print("      e | k | max_j | |a_j|/(c binom(k,j)) - 1 | | theta-section classes: (cells, #arcs, P, allowed xi0*xi_j)")
for S in summary:
    a = np.abs(S["a"])
    a = a / np.linalg.norm(a)
    k = len(a) - 1
    b = np.array([comb(k, j) for j in range(k + 1)], float)
    b /= np.linalg.norm(b)
    S["dev"] = float(np.max(np.abs(a / b - 1)))
    print("     %2d | %d | %.3f | %s" % (S["e"], k, S["dev"], S["classes"]))
dev = {S["e"]: S["dev"] for S in summary}
check("binomial shape: deviation %.3f at mu=2^-4, max %.3f for mu=2^-5..2^-10" % (dev[4], max(dev[e] for e in range(5, 11))),
      dev[4] < 0.11 and max(dev[e] for e in range(5, 11)) < 0.05)
shape = {S["e"]: [(c[0], c[1]) for c in S["classes"]] for S in summary}
check("mu=2^-6,2^-7,2^-8: two theta-classes, each one arc of equal length", all(
    len(shape[e]) == 2 and all(c[1] == 1 for c in shape[e]) and shape[e][0][0] == shape[e][1][0] for e in (6, 7, 8)))
check("mu=2^-4, 2^-5: two extra theta-classes (larger event, P = 1/4) on 5 and 1 cells", all(
    len(shape[e]) == 4 and sorted(c[0] for c in shape[e])[:2] == [w, w] for e, w in ((4, 5), (5, 1))))
check("mu=2^-9, 2^-10: supports not single arcs (#arcs %s, %s)" % ([c[1] for c in shape[9]], [c[1] for c in shape[10]]),
      max(c[1] for c in shape[9]) > 1 and max(c[1] for c in shape[10]) > 1)

print("D. PG(2,q): incidence-free pairs (Proposition 11.21 and the Haemers bound)")


def gf_tables(q):
    if q in (2, 3):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
    else:  # GF(4) = {0, 1, w, w^2} encoded 0, 1, 2, 3; addition is XOR
        lg = {1: 0, 2: 1, 3: 2}
        ex = {0: 1, 1: 2, 2: 3}
        add = [[a ^ b for b in range(4)] for a in range(4)]
        mul = [[0 if a == 0 or b == 0 else ex[(lg[a] + lg[b]) % 3] for b in range(4)] for a in range(4)]
    return add, mul


for q in (2, 3, 4):
    add, mul = gf_tables(q)
    pts = [v for v in itertools.product(range(q), repeat=3) if any(v) and v[next(i for i in range(3) if v[i])] == 1]
    n = len(pts)
    Nm = np.zeros((n, n), int)
    for i, P in enumerate(pts):
        for j, L in enumerate(pts):
            s = 0
            for x, y in zip(P, L):
                s = add[s][mul[x][y]]
            Nm[i, j] = int(s == 0)
    ok = n == q * q + q + 1 and (Nm @ Nm.T == q * np.eye(n, dtype=int) + 1).all()
    masks = np.arange(1, 2 ** n, dtype=np.int64)
    Lmask = [int(sum(1 << i for i in range(n) if Nm[i, j])) for j in range(n)]
    ycount = np.zeros_like(masks)
    for Lm in Lmask:
        ycount += ((masks & Lm) == 0)
    pop = np.zeros_like(masks)
    mm = masks.copy()
    while mm.any():
        pop += mm & 1
        mm >>= 1
    best = int((pop * ycount).max())
    haem = q * (q - sqrt(q) + 1) ** 2
    ours = q * n * n / (q + 1) ** 2
    check("q=%d: n=%d, NN^T=qI+J; max |X||Y| = %d <= Haemers %.3f <= q n^2/(q+1)^2 = %.3f" % (q, n, best, haem, ours),
          ok and best <= haem + 1e-9 and haem <= ours)
    if q == 4:
        check("q=4 (even power of 2): Haemers bound attained (36)", best == 36)
    check("q=%d: n = (q+1+sqrt q)(q+1-sqrt q) and q(q-sqrt q+1)^2 = q n^2/(q+1+sqrt q)^2" % q,
          abs(n - (q + 1 + sqrt(q)) * (q + 1 - sqrt(q))) < 1e-9 and abs(haem - q * n * n / (q + 1 + sqrt(q)) ** 2) < 1e-9)

print("E. Constants of Section 11")
check("Lemma 11.14: 147.7/6 = %.3f < e^3.21 = %.3f" % (147.7 / 6, math.exp(3.21)), 147.7 / 6 < math.exp(3.21))
check("Lemma 11.14: 4 L_N + 1 <= (8 pi/sqrt3 + 1/4) N^2 and 10(8 pi/sqrt 3 + 1/4) = %.3f < 147.7"
      % (10 * (8 * pi / sqrt(3) + 0.25)), 10 * (8 * pi / sqrt(3) + 0.25) < 147.7)
check("Theorem 11.13: (sqrt(159/160) - sqrt(1/20))^2 = %.5f >= 0.597" % ((sqrt(159 / 160) - sqrt(1 / 20)) ** 2),
      (sqrt(159 / 160) - sqrt(1 / 20)) ** 2 >= 0.597)
check("Theorem 11.15: (19/20)^2 - (1 + 1/400)/2 = 0.40125", abs((19 / 20) ** 2 - (1 + 1 / 400) / 2 - 0.40125) < 1e-15)
check("Theorem 11.15: 1/log 4 = %.4f <= 0.73; 3.21/log 12 = %.4f <= 1.292; 3/log 12 = %.4f <= 1.21; 2(2+1.292) = %.3f <= 6.59"
      % (1 / log(4), 3.21 / log(12), 3 / log(12), 2 * 3.292),
      1 / log(4) <= 0.73 and 3.21 / log(12) <= 1.292 and 3 / log(12) <= 1.21 and 2 * 3.292 <= 6.59)
# Corollary 11.22: c = 1/(2C'), C' = 5 C11 log2(16A); the four C'' and 2c log2(2A)
okc = True
for A in np.exp(np.linspace(log(2), log(1e8), 400)):
    for C11 in (6.0, 10.0, 1e3):
        Cp = 5 * C11 * math.log2(16 * A)
        Cs = [3.6 * C11 * math.log2(4 * A), 4.6 * C11 * math.log2(8 * A), 4 * C11 * math.log2(16 * A), 3 * C11 * math.log2(8 * A)]
        okc &= max(Cs) <= Cp and 2 * math.log2(2 * A) / (2 * Cp) <= 0.5 and abs(1 / (2 * Cp) - 1 / (10 * C11 * math.log2(16 * A))) < 1e-18
check("Cor 11.22: max C'' <= C', c = 1/(2C') = (10 C11 log2(16A))^-1, 2c log2(2A) <= 1/2", okc)
# log x <= log2(x) L for x >= 1, L >= log 2; the four instances
okl = all(log(a / mu) <= coef * log(2 / mu) + 1e-12 for a, coef in ((8, 3), (12, 3.6), (16, 4), (24, 4.6))
          for mu in np.logspace(-300, 0, 3001))
check("log(8/mu) <= 3L, log(12/mu) <= 3.6L, log(16/mu) <= 4L, log(24/mu) <= 4.6L (L = log(2/mu), mu <= 1)", okl)

print("F. Lemma 11.7 by exact sweep")
rng = np.random.default_rng(909)


def max_PXt(secs, probs, ell):
    """max over t of P(X_t), X_t = {omega: [t, t+ell) inside one arc of E_omega}; arcs (start, length), disjoint."""
    events = []
    for arcs, p in zip(secs, probs):
        for st, L in arcs:
            if L >= 1:
                events.append((0.0, p))
                events.append((1.0, -p))
            elif L >= ell:
                a, b = st % 1.0, (st + L - ell) % 1.0
                if a <= b:
                    events += [(a, p), (b + 1e-15, -p)]
                else:
                    events += [(0.0, p), (b + 1e-15, -p), (a, p), (1.0, -p)]
    events.sort(key=lambda z: (z[0], -z[1]))
    cur = best = 0.0
    for _, d in events:
        cur += d
        best = max(best, cur)
    return best


worst = math.inf
for trial in range(3000):
    K = int(rng.integers(1, 30))
    s = int(rng.integers(1, 8))
    probs = rng.dirichlet(np.ones(K))
    secs = []
    for _ in range(K):
        r = int(rng.integers(0, s + 1))
        cuts = np.sort(rng.random(2 * r))
        style = trial % 3
        arcs = []
        for i in range(r):
            a, b = cuts[2 * i], cuts[2 * i + 1]
            if style == 1:
                b = a + (b - a) * rng.random() ** 4      # many short arcs
            arcs.append((a, b - a))
        if style == 2 and rng.random() < 0.1:
            arcs = [(0.0, 1.0)]
        secs.append(arcs)
    nu = float(sum(p * sum(L for _, L in arcs) for arcs, p in zip(secs, probs)))
    if nu <= 0:
        continue
    ell = nu / (4 * s)
    val = max_PXt(secs, probs, ell)
    worst = min(worst, val / (0.75 * nu))
check("Lemma 11.7: max_t P(X_t) >= 3 nu/4 on 3000 random families (exact sweep)", worst >= 1 - 1e-9,
      "min ratio %.4f" % worst)
# sharpness of the averaging: s arcs of length just above ell, equal on all atoms
s, nu = 4, 0.2
ell = nu / (4 * s)
secs = [[(i / s, nu / s) for i in range(s)]]
val = max_PXt(secs, [1.0], ell)
print("      equal-arcs example: s=4, nu=0.2: max_t P(X_t) = %.3f (= 1 >= 3nu/4)" % val)

print()
print("FAILURES: %d" % len(fails) + ("" if not fails else " " + ", ".join(fails)))
