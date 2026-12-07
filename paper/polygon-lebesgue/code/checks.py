"""Numerical checks of exact identities and elementary lemmas of main.tex.  Output: checks.txt.

(1) Lemma 3.1(a),(b): {r/q} = w_0 + sum_k w_k e(-kr/q); bounds for |w_k|; Lambda_q <= (1+log q)/2.
(2) Lemma 7.1: the inhomogeneous exact formula, coefficientwise.
(3) Lemma 7.2: the carry identity {alpha j+theta} = {pj/q+theta} + gamma j - 1_{P+} + 1_{P-}.
(4) Lemma 2.6: d*||d p_n/q_n||*(A_n+2) >= 1 for 0 < d < q_n (convergents with q_n <= 2*10^5).
(5) Lemma 2.3(a): |{|sum a_k cot pi(t-phi_k)| > s}| = (2/pi) arctan(A/s).
(6) Lemma 6.2: the one-column formula, series truncated at |r| <= 10^6.
"""
import math
from fractions import Fraction

import numpy as np

from common import convergents

rng = np.random.default_rng(20261207)
out = []


def log(s):
    print(s)
    out.append(s)


def e(x):
    return np.exp(2j * np.pi * x)


def weights(q):
    K = [k for k in range(-((q - 1) // 2), q // 2 + 1) if k != 0]
    w = {k: 1.0 / (q * (e(k / q) - 1.0)) for k in K}
    return K, (q - 1) / (2 * q), w


# (1)
err = 0.0
for q in range(2, 61):
    K, w0, w = weights(q)
    for r in range(-q, 2 * q):
        val = w0 + sum(w[k] * e(-k * r / q) for k in K)
        err = max(err, abs(val - (r % q) / q))
log("(1) Lemma 3.1(a), 2 <= q <= 60, -q <= r < 2q: max error %.2e" % err)
worst_lo, worst_hi, worst_lam = 1e9, -1e9, -1e9
for q in range(2, 3001):
    K, w0, w = weights(q)
    lam_q = 0.0
    for k in K:
        a = abs(w[k])
        lam_q += a
        worst_lo = min(worst_lo, a * 2 * math.pi * abs(k))
        worst_hi = max(worst_hi, a / min(1 / (4 * abs(k)), 1 / (2 * math.pi * abs(k)) + 1 / (2 * q)))
    worst_lam = max(worst_lam, lam_q / (0.5 * (1 + math.log(q))))
log("    Lemma 3.1(b), 2 <= q <= 3000: min 2 pi |k||w_k| = %.6f (>= 1), "
    "max |w_k|/upper bound = %.6f (<= 1), max Lambda_q/((1+log q)/2) = %.4f (<= 1)"
    % (worst_lo, worst_hi, worst_lam))

# (2)
err = 0.0
for trial in range(200):
    q = int(rng.integers(2, 80))
    p = int(rng.integers(1, 4 * q))
    if math.gcd(p, q) != 1:
        continue
    theta = float(rng.uniform(-3, 3))
    j0 = math.floor(q * theta)
    b0 = q * theta - j0
    K, w0, w = weights(q)
    for j in range(0, 3 * q):
        lhs = (p * j / q + theta) % 1.0
        rhs = w0 + b0 / q + sum(w[k] * e(-k * j0 / q) * e(-k * p * j / q) for k in K)
        err = max(err, abs(lhs - rhs))
log("(2) Lemma 7.1, 200 random (p/q, theta), 0 <= j < 3q: max error %.2e" % err)

# (3)
bad = 0
checked = 0
ap_ok = True
for trial in range(300):
    N = int(rng.integers(5, 3000))
    alpha = Fraction(int(rng.integers(1, 10 ** 12)), 10 ** 12)
    theta = Fraction(int(rng.integers(0, 10 ** 9)), 10 ** 9) * int(rng.integers(-2, 3))
    best = None
    for q in range(1, N + 1):
        p = round(alpha * q)
        if abs(q * alpha - p) < Fraction(1, N):
            best = (p, q)
            break
    p, q = best
    g = math.gcd(p, q)
    p, q = p // g, q // g
    gamma = alpha - Fraction(p, q)
    assert abs(gamma) * N < Fraction(1, q)
    j0 = math.floor(q * theta)
    b0 = q * theta - j0
    Pp, Pm = [], []
    for j in range(N + 1):
        rj = (p * j + j0) % q
        if rj == q - 1 and gamma * j >= (1 - b0) / q:
            Pp.append(j)
        if rj == 0 and gamma * j < -b0 / q:
            Pm.append(j)
    sp, sm = set(Pp), set(Pm)
    for j in range(N + 1):
        lhs = (alpha * j + theta) % 1
        rhs = (Fraction(p * j, q) + theta) % 1 + gamma * j - (j in sp) + (j in sm)
        checked += 1
        bad += lhs != rhs
    for S in (Pp, Pm):
        if len(S) > 1 and any(S[i + 1] - S[i] != q for i in range(len(S) - 1)):
            ap_ok = False
log("(3) Lemma 7.2 carry identity (exact rational arithmetic), 300 random (alpha, theta, N): "
    "%d values, %d failures; P+ and P- are progressions with difference q: %s" % (checked, bad, ap_ok))

# (4)
tests = {
    "golden ratio": [1] + [1] * 40,
    "sqrt 2": [1] + [2] * 30,
    "e": [2] + sum(([1, 2 * k, 1] for k in range(1, 15)), []),
    "pi": [3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1],
    "[0;1,1,1,1,500,1,1,200,1,...]": [0, 1, 1, 1, 1, 500, 1, 1, 200] + [1] * 10,
}
for name, a in tests.items():
    conv = convergents(a)
    worst = 1e9
    count = 0
    for n in range(1, len(conv)):
        p, q = conv[n]
        if q < 2 or q > 2 * 10 ** 5:
            continue
        An = max(a[1:n + 1])
        d = np.arange(1, q, dtype=np.int64)
        r = (d * (p % q)) % q
        dist = np.minimum(r, q - r) / q
        worst = min(worst, float((d * dist).min()) * (An + 2))
        count += 1
    log("(4) Lemma 2.6, %-32s %2d convergents: min d*||d p/q||*(A_n+2) = %.4f" % (name, count, worst))

# (5)
G = 2 * 10 ** 7
t = (np.arange(G) + 0.5) / G
maxerr = 0.0
for trial in range(4):
    Kk = int(rng.integers(1, 7))
    ak = rng.uniform(0.1, 2.0, Kk)
    ph = rng.uniform(0, 1, Kk)
    f = np.zeros(G)
    for a_, p_ in zip(ak, ph):
        f += a_ / np.tan(np.pi * (t - p_))
    A = ak.sum()
    for s in (0.3, 1.0, 3.0, 10.0):
        meas = np.count_nonzero(np.abs(f) > s) / G
        maxerr = max(maxerr, abs(meas - 2 / np.pi * np.arctan(A / s)))
log("(5) Lemma 2.3(a), 4 random configurations, s in {0.3,1,3,10}, grid of 2*10^7 points: "
    "max |measure - (2/pi) arctan(A/s)| = %.1e" % maxerr)

# (6)
psi = lambda y: y - math.floor(y) - 0.5
R0 = 10 ** 6
r = np.concatenate([np.arange(-R0, 0), np.arange(1, R0 + 1)]).astype(np.float64)
maxerr = 0.0
cases = [(float(rng.uniform(-20, 20)), float(rng.uniform(0, 30)), float(rng.uniform(-0.5, 0.5))) for _ in range(6)]
cases += [(-3.0, 7.0, 0.37), (2.0, 2.0, -0.21), (-1.5, 4.0, 0.5), (0.0, 5.0, -0.5)]
for y1, ln, s in cases:
    y2 = y1 + ln
    lhs = sum(e(n * s) for n in range(math.ceil(y1), math.floor(y2) + 1))
    integral = (e(y2 * s) - e(y1 * s)) / (2j * np.pi * s)
    c = s / (2j * np.pi * r * (r + s))
    series = np.sum(c * (e(y2 * (r + s)) - e(y1 * (r + s))))
    rhs = integral - psi(y2) * e(y2 * s) - psi(-y1) * e(y1 * s) - series
    maxerr = max(maxerr, abs(lhs - rhs))
log("(6) Lemma 6.2, 10 cases (including integer endpoints), |r| <= 10^6: max error %.1e" % maxerr)

with open("checks.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")
