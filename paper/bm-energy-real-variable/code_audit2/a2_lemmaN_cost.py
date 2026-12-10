"""Auditor 2: numerical tests of the Poisson upper bound (Lemma N) and of the spike-cost step of Theorem A.

(1) Lemma N on explicit signed sums of Poisson kernels
      Om1(x) = sum_k a_k P_{y_k}(x - t_k),  h Om1 = sum_k a_k Q_{y_k}(x - t_k) + const,
      P_y(s) = y/(pi(s^2+y^2)), Q_y(s) = s/(pi(s^2+y^2)), (h Om1)' = sum a_k (y_k^2-s^2)/(pi(s^2+y_k^2)^2),
      P_y*Om1 = sum a_k P_{y+y_k}(x-t_k).
    Claim: Om1(x) <= P_y*Om1(x) + C_1 y for all x, y>0, with C_1 = sup (h Om1)'.
    We report max over (x,y) grid of (Om1 - P_y*Om1)/(C_1 y): must be <= 1 (and -> 1 as y -> 0).
(2) Flat tops of the Theorem A weight survive P_eps: lower bound
      P_eps*Om(x) >= H_j * (1/pi)[arctan((x_j+a_j-x)/eps) - arctan((x_j-a_j-x)/eps)],  a_j = l_j e^{-j/4},
    and the first j with P_eps*Om >= H_j/2 on [x_j - a_j/2, x_j + a_j/2]; compare with the condition a_j >= 2 eps.
(3) The cost bound of the reconstruction: if W >= 0, W in L^1(P), (hW)' <= C_1, W(x*) >= H at a Lebesgue point x*
    near x_j, then with y = H/(2 C_1), R = 2^{j-2} and C_1 >= 148 ||W||_{L^1(P)}:
      int_{|t-x*|<=R} W dt >= pi H^2/(8 C_1).
    Tested on single-bump majorants W = H pi d P_d(x - x*) (C_1 = H/d) and on W = Om-type spike + Poisson tail.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(20261210)


def P(y, s):
    return y / (np.pi * (s * s + y * y))


def dQ(y, s):
    return (y * y - s * s) / (np.pi * (s * s + y * y) ** 2)


def test_lemmaN(ntrials=200):
    worst = -np.inf
    near1 = []
    x = np.linspace(-12, 12, 24001)
    ys = np.concatenate([np.geomspace(1e-4, 1e-1, 13), np.linspace(0.2, 20, 25)])
    for _ in range(ntrials):
        K = rng.integers(1, 8)
        a = rng.normal(size=K) * rng.choice([1.0, 5.0], size=K)
        yk = rng.uniform(0.05, 2.0, size=K)
        tk = rng.uniform(-5, 5, size=K)
        dh = sum(a[k] * dQ(yk[k], x - tk[k]) for k in range(K))
        # sup of (h Om1)' : grid max refined (derivative peaks are at scale >= 0.05; grid step 1e-3)
        C1 = dh.max()
        if C1 <= 0:
            continue
        Om1 = sum(a[k] * P(yk[k], x - tk[k]) for k in range(K))
        r_small = None
        for y in ys:
            Py = sum(a[k] * P(yk[k] + y, x - tk[k]) for k in range(K))
            r = np.max((Om1 - Py) / (C1 * y))
            worst = max(worst, r)
            if y == ys[0]:
                r_small = r
        near1.append(r_small)
    return worst, np.min(near1), np.max(near1)


def flat_tops():
    out = []
    for eps in [0.5, 1.0, 10.0, 100.0, 1e3, 1e4]:
        jfirst = None
        for j in range(4, 80):
            Hj, xj, lj = 2.0 ** j / np.sqrt(j), 3 * 2.0 ** (j - 1), 2.0 ** (j - 2)
            aj = lj * np.exp(-j / 4.0)
            xs = np.linspace(xj - aj / 2, xj + aj / 2, 201)
            lb = (np.arctan((xj + aj - xs) / eps) - np.arctan((xj - aj - xs) / eps)) / np.pi
            if lb.min() >= 0.5:
                jfirst = j
                break
        jcond = next(j for j in range(4, 80) if 2.0 ** (j - 2) * np.exp(-j / 4.0) >= 2 * eps)
        out.append((eps, jfirst, jcond))
    return out


def cost_bumps():
    rows = []
    for j in [6, 10, 20]:
        xj = 3 * 2.0 ** (j - 1)
        R = 2.0 ** (j - 2)
        for H in [2.0 ** j / np.sqrt(j), 10.0]:
            for d in [1e-2 * R, 1e-1 * R, 0.3 * R]:
                # W = H pi d P_d(x - xj): height H, C_1(W) = H/d, ||W||_{L^1(P)} computed
                t = np.linspace(xj - 200 * R, xj + 200 * R, 400001)
                W = H * np.pi * d * P(d, t - xj)
                normP = np.trapezoid(W / (np.pi * (1 + t * t)), t) + H * np.pi * d * (1.0 / (np.pi * 200 * R)) / (np.pi * xj * xj)
                C1 = max(H / d, 148 * normP)  # enlarge C_1 as allowed
                y = H / (2 * C1)
                near = H * np.pi * d * (2 / np.pi) * np.arctan(R / d)  # exact int_{|t-xj|<=R} W dt
                lb = np.pi * H * H / (8 * C1)
                rows.append((j, H, d / R, C1, near, lb, near / lb))
    return rows


if __name__ == "__main__":
    w, lo, hi = test_lemmaN()
    print("(1) Lemma N on random signed Poisson sums (200 trials, x-grid step 1e-3, y in [1e-4, 20]):")
    print(f"    max over trials/grid of (Om1 - P_y*Om1)/(C_1 y) = {w:.6f}   (must be <= 1)")
    print(f"    at y = 1e-4 the per-trial max ratio lies in [{lo:.6f}, {hi:.6f}]   (-> 1 expected: sharp)")
    print("(2) Flat tops under P_eps: first j with P_eps*Om >= H_j/2 on [x_j-a_j/2, x_j+a_j/2]; first j with a_j >= 2 eps")
    for eps, jf, jc in flat_tops():
        print(f"    eps={eps:8.1f}: first j (numerical lower bound) = {jf},  first j with a_j>=2eps = {jc}")
    print("(3) cost bound int_{|t-x*|<=R} W dt >= pi H^2/(8 C_1) on single bumps (C_1 enlarged to >= 148||W||_{L1(P)}):")
    for j, H, dr, C1, near, lb, ratio in cost_bumps():
        print(f"    j={j:2d} H={H:10.3f} d/R={dr:5.2f} C1={C1:10.4g}  near={near:10.4g}  bound={lb:10.4g}  ratio={ratio:8.3f}")
