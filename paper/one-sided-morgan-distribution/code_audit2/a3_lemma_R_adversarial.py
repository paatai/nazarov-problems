"""Audit 2, check A3: Lemma R and its applied form (2.2) against adversarial rearrangements.

(i)  Exhaustive: on 8 unit cells, every arrangement of non-decreasing levels v_0 <= ... <= v_7 (with ties and +inf)
     satisfies the hypothesis of Lemma R with psi(s) = v_floor(s); for 50 random non-increasing weights (with plateaus)
     all 8! arrangements are compared with the bound int w(x) psi(x - c) dx.
(ii) Hill-climbing adversary: on 400 cells, start from a random arrangement of levels that dominate psi in distribution
     and accept every swap that lowers int w h; the adversary cannot go below the bound.
(iii) The applied form (2.2): g = hat f_X = phi + delta phi(. + X) of Example 6.3 has the distribution majorant
     2 e^{-pi t^2/9} on R_- for all t > 0 (C_0 = 2, B' = pi/9, q = 2). For the weights used in the paper (m_R of Step 6
     on (1, R), r^{-3} on (1, R) as in Remark 4.4, 1/(1+r^2) on (0, R) as in Propositions 4.2 and 7.2) we compare
     int w log^-|g(-r)| dr with int_{c+t_0}^d w(r)(B'(r-c)^2 - log 2) dr, t_0 -> 0, with the bump at the place where
     the weight is largest (X close to c) and far away.
"""
import itertools
import math
import random

import numpy as np
from scipy import integrate

rng = random.Random(20261210)


def part_i():
    worst = math.inf
    count = 0
    for trial in range(50):
        w = sorted([rng.choice([0.0, 0.5, 1.0, 1.0, 2.0, rng.random() * 3]) for _ in range(8)], reverse=True)
        v = sorted([rng.choice([0.0, 0.0, 1.0, rng.random() * 5, rng.random() * 5]) for _ in range(8)])
        if trial % 5 == 0:
            v[-1] = math.inf
        bound = sum(wk * vk if wk > 0 else 0.0 for wk, vk in zip(w, v))
        for perm in itertools.permutations(range(8)):
            lhs = sum(w[k] * v[perm[k]] if w[k] > 0 else 0.0 for k in range(8))
            count += 1
            if math.isinf(bound):
                continue
            worst = min(worst, lhs - bound)
    print(f"  (i) {count} arrangements: min(int w h - bound) = {worst:.3e} (>= 0 up to round-off)")


def part_ii():
    n = 400
    dx = 0.05
    xs = (np.arange(n) + 0.5) * dx
    exact, perturbed = [], []
    for trial in range(40):
        Bp = rng.uniform(0.2, 3.0)
        q = rng.choice([1.25, 1.5, 2.0, 3.0])
        logC0 = rng.uniform(-1, 2)
        psi = np.maximum(0.0, Bp * (np.arange(n) * dx) ** q - logC0)
        if trial % 2 == 0:
            levels = psi.copy()
        else:
            levels = psi + np.array([rng.choice([0.0, 0.0, 0.0, rng.random()]) for _ in range(n)])
        if trial % 4 < 2:
            w = np.sort(np.array([rng.choice([1.0, rng.random()]) * math.exp(-rng.random() * x) for x in xs]))[::-1]
        else:
            R = 1 + n * dx
            r = 1 + xs
            w = (q / math.pi) * np.maximum(0.0, r ** (q - 1) * (1 / (1 + r ** (2 * q)) - R ** (-2 * q)))
        bound = float(np.sum(w * psi) * dx)
        h = levels.copy()
        rng.shuffle(h)
        lhs = float(np.sum(w * h) * dx)
        for _ in range(200000):
            i, j = rng.randrange(n), rng.randrange(n)
            delta = (w[i] - w[j]) * (h[j] - h[i]) * dx
            if delta < 0:
                h[i], h[j] = h[j], h[i]
                lhs += delta
        (exact if trial % 2 == 0 else perturbed).append((lhs - bound) / max(bound, 1e-300))
    print(f"  (ii) 40 hill-climbing runs (200000 proposed swaps each; weights random non-increasing or m_R of Step 6):")
    print(f"       levels = psi exactly:  min relative slack (int w h - bound)/bound = {min(exact):.3e}")
    print(f"       levels above psi:      min relative slack = {min(perturbed):.3e}")


def part_iii():
    Bp, logC0 = math.pi / 9, math.log(2)

    def logminus_g(r, X, delta):
        logval = np.logaddexp(-math.pi * r * r, math.log(delta) - math.pi * (r - X) ** 2)
        return max(0.0, -float(logval))

    print("  (iii) applied form (2.2) for g = phi + delta phi(. + X), majorant 2 exp(-pi t^2/9), t_0 -> 0:")
    overall = math.inf
    for name, c, wfun_maker in [
        ("m_R (Step 6), q=2, on (1,R)", 1.0,
         lambda R: (lambda r: (2 / math.pi) * max(0.0, r * (1 / (1 + r ** 4) - 1 / R ** 4)))),
        ("r^-3 (Remark 4.4), on (1,R)", 1.0, lambda R: (lambda r: r ** -3)),
        ("1/(1+r^2) (Props 4.2, 7.2), on (0,R)", 0.0, lambda R: (lambda r: 1 / (1 + r * r))),
    ]:
        for R in [10.0, 60.0]:
            wf = wfun_maker(R)
            rhs = integrate.quad(lambda r: wf(r) * (Bp * (r - c) ** 2 - logC0), c, R, limit=400)[0]
            worst = math.inf
            for X in [c + 0.05, c + 0.3, c + 1.0, 3.0, 10.0, 0.5 * R]:
                for delta in [0.5, 0.1]:
                    pts = sorted(set([c, R, min(max(X, c), R)]))
                    lhs = 0.0
                    for a, b in zip(pts[:-1], pts[1:]):
                        lhs += integrate.quad(lambda r: wf(r) * logminus_g(r, X, delta), a, b, limit=400)[0]
                    worst = min(worst, lhs - rhs)
            overall = min(overall, worst)
            print(f"      {name}, R={R:g}: rhs = {rhs:.4f}; min over bump positions and delta of (lhs - rhs) = {worst:.4f}")
    print(f"      overall min(lhs - rhs) = {overall:.4f} (>= 0; this g decays much faster than its majorant)")


def main():
    print("A3. Lemma R and (2.2) against adversarial rearrangements")
    part_i()
    part_ii()
    part_iii()


if __name__ == "__main__":
    main()
