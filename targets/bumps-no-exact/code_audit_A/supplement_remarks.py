# Curated by Paata Ivanisvili
"""Hostile audit A, supplement: Remarks 1, 2, 3, 8 of Section 6 of blind_reconstruction_A.md, and two examples of the auditor.

(1) Remark 1: H(x,y) = sum_i 2^{-in} phi(2^-i x) phi(2^-i y) satisfies 2^n max(|x|,|y|)^n H >= 1 and |x-y|^n H <= C(n).
(2) Remark 3: |Q| inf_{x in Q} int |x-y|^{-2n} dsigma against sum_k 2^{-kn} <sigma>_{2^k Q} for the Cantor measure (n = 1).
(3) Remark 8, exact arithmetic: a random point x of supp m, a random cube Q with x in int Q; for the least j with
    3 4^-j <= dist(x, complement of Q) the cube Q'' = 4^-j (a+[-1,2)^n) of the cell of x lies in Q, and no other cell of
    generation j meets Q''.
(4) The class for the single operator R (n = 2): masses 2^j spread over 8 points at distance 0.9 r_j from p_j and from
    p_j+e_1, r_j = 4^-j/4. The norm of R stays bounded, the A_2 product at the cubes of side 2 is 4^{j-n}.
(5) The scale lambda of a Cantor measure can be read off from diameter and mass of the chain components (step s).
"""
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(12)


def phi(t):
    """smooth even function: 1 on [-1,1], 0 outside [-2,2]"""
    t = np.clip(np.abs(t), 1, 2) - 1
    a = np.exp(-1 / np.maximum(1 - t, 1e-3)) * (t < 1)
    b = np.exp(-1 / np.maximum(t, 1e-3)) * (t > 0)
    return a / (a + b)


print("(1) Remark 1: min of 2^n max(|x|,|y|)^n H (must be >= 1), max of |x-y|^n H")
scales = 2.0 ** np.arange(-40, 40)
for n in (1, 2, 3):
    lo, hi = 9e9, 0
    for it in range(5000):
        x = rng.normal(size=n) * 2.0 ** rng.uniform(-6, 6)
        y = rng.normal(size=n) * 2.0 ** rng.uniform(-6, 6) if rng.random() < 0.7 else x + rng.normal(size=n) * np.linalg.norm(x) * 2.0 ** rng.uniform(-6, 0)
        H = np.sum(scales ** (-n) * np.prod(phi(x[None, :] / scales[:, None]) * phi(y[None, :] / scales[:, None]), axis=1))
        lo = min(lo, H * max(np.linalg.norm(x), np.linalg.norm(y)) ** n * 2 ** n)
        hi = max(hi, H * np.linalg.norm(x - y) ** n)
    print("  n=%d  %.3f  %.3f" % (n, lo, hi))


def lefts(k):
    a = [0]
    for j in range(k):
        a = [4 * x + d for x in a for d in (0, 3)]
    return sorted(a)


print("(2) Remark 3, Cantor measure, n = 1: quotient of the two sides for random intervals with m(Q) > 0")
K = 9
T = (np.array(lefts(K)) + 0.5) / 4.0 ** K
q = []
for it in range(600):
    l = 4.0 ** (-rng.uniform(-2, K - 3))
    c = rng.choice(T) + l * (rng.random() - 0.5)
    d = np.abs(T - c)
    x = c - l / 2 + l * (np.arange(200) + 0.5) / 200
    inf = l * np.min(np.mean((T[None, :] - x[:, None]) ** -2.0, axis=1))
    tail = sum(2.0 ** (-k) * np.mean(d <= 2.0 ** (k - 1) * l) / (2.0 ** k * l) for k in range(0, 40))
    q.append(inf / tail)
print("  between %.3f and %.3f" % (min(q), max(q)))

print("(3) Remark 8, exact arithmetic")
for n in (1, 2, 3):
    bad = 0
    jm = 0
    for it in range(3000):
        D = 30                                                      # digits of the random point of C^n
        dig = rng.integers(0, 2, size=(n, D)) * 3
        if rng.random() < 0.3:
            dig[rng.integers(n), rng.integers(1, D):] = 3 * rng.integers(0, 2)   # also end points of cells
        x = [sum(Fr(int(dig[i, t]), 4 ** (t + 1)) for t in range(D)) for i in range(n)]
        l = Fr(int(rng.integers(1, 10 ** 6)), 10 ** 6) * Fr(4) ** int(rng.integers(-6, 3))
        z = [x[i] - l * Fr(int(rng.integers(1, 1000)), 1000) for i in range(n)]
        dist = min(min(x[i] - z[i], z[i] + l - x[i]) for i in range(n))
        if dist <= 0:
            continue
        j = 0
        while Fr(3, 4 ** j) > dist:
            j += 1
        jm = max(jm, j)
        for i in range(n):
            a = sum(int(dig[i, t]) * 4 ** (j - 1 - t) for t in range(j))
            assert Fr(a, 4 ** j) <= x[i] <= Fr(a + 1, 4 ** j)
            if not (z[i] <= Fr(a - 1, 4 ** j) and Fr(a + 2, 4 ** j) <= z[i] + l):
                bad += 1
            for b in range(a - 3, a + 4):                           # neighbours that are cells and meet [a-1,a+2)
                if b != a and 0 <= b < 4 ** j and set(np.base_repr(b, 4)) <= {"0", "3"} and b + 1 >= a - 1 and b < a + 2:
                    bad += 1
    print("  n=%d: 3000 cubes, largest generation used %d, violations %d" % (n, jm, bad))

print("(4) single operator R, n = 2: J, norm of the matrix, largest A_2 product")
for J in (2, 4, 6, 8):
    P, S, M = [], [], []
    for j in range(1, J + 1):
        r = 4.0 ** (-j) / 4
        for t in range(8):
            v = 0.9 * r * np.array([np.cos(np.pi * t / 4 + 0.1), np.sin(np.pi * t / 4 + 0.1)])
            P.append(np.array([10.0 ** j, 0]) + v)
            S.append(np.array([10.0 ** j + 1, 0]) + v[::-1])
            M.append(2.0 ** j / 8)
    P, S, M = np.array(P), np.array(S), np.array(M)
    d = S[:, None, :] - P[None, :, :]
    A = np.sqrt(M)[:, None] * d[:, :, 1] * np.sum(d ** 2, axis=2) ** (-1.5) * np.sqrt(M)[None, :]
    print("  J=%d  %.4f   %.1f" % (J, np.linalg.norm(A, 2), 4.0 ** (J - 2)))

print("(5) chain components of the Cantor set (n = 1), step s: (diameter, mass) must be (4^-j, 2^-j) for 4^-j/2 < s < 2 4^-j")
E = np.sort(np.concatenate([np.array(lefts(9)), np.array(lefts(9)) + 1]) / 4.0 ** 9)
for s in (0.6, 1.9, 0.2, 0.4, 0.04, 0.1):
    comp = np.split(E, np.where(np.diff(E) >= s)[0] + 1)
    print("  s=%.2f: %s" % (s, sorted({(float(round(c[-1] - c[0], 9)), float(round(len(c) / len(E), 9))) for c in comp})))
