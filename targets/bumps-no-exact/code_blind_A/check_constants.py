# Curated by Paata Ivanisvili
"""Numerical checks of single inequalities in blind_reconstruction_A.md, n = 1.
Nothing in the proofs depends on this program.

 (A) mass bounds (1.5), (1.6) and (7.3) with the constants that are written there;
 (B) (3.1): for a singular measure on the line there are cubes Q_t with
     <mu>_Q <1/M mu>_Q > 1/(4*9), tested for the Cantor measure (generation 7) and for a point mass;
 (C) the self-similar measure m_infinity of 3.5: m_infinity(Q) = 2^k m(4^-k (Q-b)), exact rational arithmetic;
 (D) the comparison rho(R_j) <= rho(l) <= (j+4) rho(R_j) in 7.3 and k+1 <= (j+2) rho(12 r_j) in 7.4.
"""
import math
import random
from fractions import Fraction as Fr

import numpy as np

random.seed(2)


def left_ends(k):
    a = [Fr(0)]
    for i in range(1, k + 1):
        a = a + [x + Fr(3, 4 ** i) for x in a]
    return sorted(a)


# ---------- (A)
K = 11
LE = [np.array([float(x) for x in left_ends(k)]) for k in range(K + 1)]
cantor = np.sort(np.concatenate([LE[K], LE[K] + 4.0 ** (-K)]))
mc = np.full(len(cantor), 1.0 / len(cantor))
ok15 = ok16 = ok73a = ok73b = True
for n in (1, 2, 3):
    z = np.concatenate([LE[k] + c * 4.0 ** (-k - 1) for k in range(K) for c in (1.5, 2.5)])
    w = np.concatenate([np.full(2 ** k, 2.0 ** k * 4.0 ** (-2 * n * k)) for k in range(K) for c in (1.5, 2.5)])
    y2 = np.concatenate([LE[k] + c * 4.0 ** (-k - 1) for k in range(K) for c in (1.4, 2.6)])
    a2 = np.concatenate([np.full(2 ** k, 2.0 ** (-k) / ((k + 1) * (k + 2))) for k in range(K) for c in (1.4, 2.6)])
    z2 = np.concatenate([LE[k] + c * 4.0 ** (-k - 1) for k in range(K) for c in (1.8, 2.2)])
    b2 = np.concatenate([np.full(2 ** k, (k + 1) * 2.0 ** k * 4.0 ** (-2 * n * k)) for k in range(K) for c in (1.8, 2.2)])
    for _ in range(4000):
        r = math.exp(random.uniform(math.log(4.0 ** (-K + 3)), math.log(20.0)))
        p = float(cantor[random.randrange(len(cantor))])
        s = random.uniform(-1, 2)
        rho = 1 + max(0.0, math.log(1 / r, 4))
        ok15 &= np.sum(mc[np.abs(cantor - s) <= r]) <= 4 * math.sqrt(r) + 1e-12
        ok15 &= np.sum(mc[np.abs(cantor - p) <= r]) <= 4 * math.sqrt(r) + 1e-12
        ok16 &= np.sum(w[np.abs(z - p) <= r]) <= (16 / 3) * (16 * r) ** (2 * n - 0.5) * (1 + 1e-9)
        ok73a &= np.sum(a2[np.abs(y2 - p) <= r]) <= 48 * math.sqrt(r) / rho * (1 + 1e-9)
        ok73b &= np.sum(b2[np.abs(z2 - p) <= r]) <= (64 / 9) * rho * (16 * r) ** (2 * n - 0.5) * (1 + 1e-9)
print("(A) (1.5):", ok15, " (1.6):", ok16, " (7.3) for mu_1:", ok73a, " for nu_1:", ok73b)

# ---------- (B)  exact maximal function of a finite sum of point masses on the line


def maximal_function(xs, pts, ws):
    """uncentred maximal function of sum ws delta_pts; for a sum of point masses the supremum over
    the intervals that contain x is attained by the hull of x and a block of consecutive points"""
    cum = np.concatenate([[0.0], np.cumsum(ws)])
    out = np.zeros(len(xs))
    N = len(pts)
    I, J = np.triu_indices(N)
    mass = cum[J + 1] - cum[I]
    for q, x in enumerate(xs):
        length = np.maximum(pts[J], x) - np.minimum(pts[I], x)
        with np.errstate(divide="ignore"):
            out[q] = np.max(np.where(length > 0, mass / np.maximum(length, 1e-300), np.inf))
    return out


g = 7
pts = np.array([float(x) + 0.5 * 4.0 ** (-g) for x in left_ends(g)])
ws = np.full(len(pts), 2.0 ** (-g))
res = []
for k in range(0, 5):
    a, l = 0.0, 4.0 ** (-k)                     # the construction interval [0, 4^-k)
    xs = a + l * (np.arange(400) + 0.5) / 400
    M = maximal_function(xs, pts, ws)
    avg = np.sum(ws[(pts >= a) & (pts < a + l)]) / l
    res.append(avg * np.mean(1 / M))
print("(B) Cantor measure: <mu>_Q <1/M mu>_Q for Q = [0,4^-k), k = 0..4:",
      " ".join(f"{r:.3f}" for r in res), "; bound 1/36 =", round(1 / 36, 4))
print("    point mass at 0, Q = [0,l): <mu><1/M mu> = (1/l) * (l/2) = 0.5 for all l")

# ---------- (C)
G = 6


def m_mass(lo, hi, gen=G):
    """m([lo,hi)) for lo, hi in 4^-gen Z, exact"""
    q = Fr(1, 2 ** gen)
    d = Fr(1, 4 ** gen)
    return sum((q for x in left_ends(gen) if lo <= x and x + d <= hi), Fr(0))


def m_inf(lo, hi, Kbig):
    """m_infinity([lo,hi)) = 2^Kbig m(4^-Kbig [lo,hi)) if [lo,hi) is contained in (-infinity, 4^Kbig]"""
    s = Fr(4) ** Kbig
    return Fr(2) ** Kbig * m_mass(lo / s, hi / s)


good, tested = True, 0
for _ in range(400):
    k = random.choice([-1, 0, 1, 2])
    Kbig = 3
    unit = Fr(4) ** (Kbig - G)
    lmax = int(Fr(4) ** k / unit)
    ln = random.randint(lmax // 4 + 1, lmax)
    lo = unit * random.randint(-ln, int(Fr(4) ** Kbig / unit) - ln)
    hi = lo + unit * ln
    lhs = m_inf(lo, hi, Kbig)
    if lhs == 0:
        continue
    j = Kbig - k
    A = [int(x * 4 ** j) for x in left_ends(j)]
    hits = [a for a in A if m_mass((Fr(a) * Fr(4) ** k) / Fr(4) ** Kbig, (Fr(a + 1) * Fr(4) ** k) / Fr(4) ** Kbig) > 0
            and lo <= (a + 1) * Fr(4) ** k and hi > a * Fr(4) ** k]
    good &= len(hits) == 1
    b = Fr(4) ** k * hits[0]
    ql, qh = (lo - b) / Fr(4) ** k, (hi - b) / Fr(4) ** k
    good &= Fr(-1) <= ql and qh <= 2 and Fr(1, 4) < qh - ql <= 1
    good &= lhs == Fr(2) ** k * m_mass(max(ql, Fr(0)), min(qh, Fr(1)), gen=G - j)
    tested += 1
print("(C) m_infinity(Q) = 2^k m(Q~) and Q~ in [-1,2) :", good, "tested", tested)

# ---------- (D)


def rho(r):
    return 1 + max(0.0, math.log(1 / r, 4))


okD = True
for _ in range(20000):
    l = math.exp(random.uniform(-40, 8))
    j = random.randint(0, 40)
    rj = 2.0 ** j * l / 240
    R = 2 * rj + 22 * l
    okD &= l <= R <= 5300 * rj * (1 + 1e-12) and R <= 2.0 ** (j + 5) * l
    okD &= rho(R) <= rho(l) + 1e-9 and rho(l) <= (j + 4) * rho(R) + 1e-9
    k = random.randint(0, 40)
    r2 = 2.0 ** j * 4.0 ** (-k) / 10
    okD &= k + 1 <= (j + 2) * rho(12 * r2) + 1e-9
print("(D) comparisons of rho:", okD)
