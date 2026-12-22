"""Checks for optional_1.diff (Remez inequality for all weights).

(a) Lemma 3.1 with the parameter t: extremal recursion for random weights, also with large jumps.
(b) Lemma on paths with almost-zeros: Abel-Goncharov type polynomials in their smallest class.
(c) The interpolation step: bounds for P^(j), Rolle points, and the numerical constant 200.
(d) The inequality itself for polynomials in their smallest class.
"""
import math
import numpy as np
from numpy.polynomial import polynomial as Po

rng = np.random.default_rng(5)
e = math.e


def recursion(A, t, m=400):
    """extremal v_j on a grid: v_N = 1, v_j = min(1, delta_j + A(j+1) int v_{j+1}); returns max_k v_0(h_{k-1}) e^k"""
    N = len(A)
    b = 1 / A - t
    h = np.array([b[i:].sum() / e for i in range(N + 1)])        # h_0 > ... > h_N = 0
    grid = np.unique(np.concatenate([np.linspace(h[i + 1], h[i], m + 1) for i in range(N)]))
    v = np.ones_like(grid)
    worst = 0.0
    for j in range(N - 1, -1, -1):
        delta = t * A[j] * math.exp(j - N - 1)
        integral = np.concatenate([[0.0], np.cumsum(np.diff(grid) * (v[1:] + v[:-1]) / 2)])
        v = np.minimum(1.0, delta + A[j] * integral)
        worst = max(worst, max(np.interp(h[k - 1], grid, v) * math.exp(k - j) for k in range(j + 1, N + 1)))
    return worst


w = 0.0
for _ in range(3000):
    N = int(rng.integers(1, 13))
    kind = rng.integers(0, 4)
    if kind == 0:
        A = np.cumsum(rng.random(N)) + 0.1
    elif kind == 1:
        A = np.cumprod(np.exp(rng.exponential(2.0, N)))
    elif kind == 2:
        A = np.repeat(1.0, N)
    else:
        A = np.sort(np.exp(rng.normal(0, 4, N)))
    t = rng.choice([0.0, rng.random(), rng.random() ** 4, 1 - 1e-6]) / A[-1]
    w = max(w, recursion(A, t))
print("(a) max of v_j(h_{k-1}) e^{k-j}: %.5f (must be <= 1 up to the grid error)" % w)
assert w < 1 + 1e-4


def smallest_class(p, extra=0):
    """smallest log-convex M_j >= ||p^(j)|| on [0,1], M_0 = 1 after scaling p; returns p and A"""
    d = len(p) - 1
    x = np.linspace(0, 1, 2001)
    nrm = [np.abs(Po.polyval(x, Po.polyder(p, j) if j else p)).max() for j in range(d + 1)]
    return np.array(nrm)


def weight_for(nrm, scale):
    """A nondecreasing with scale*nrm[j] <= M_j, M_0 = 1; greedy: smallest possible A(1), A(2), ..."""
    d = len(nrm) - 1
    L = np.log(scale * nrm)
    A = []
    cur, low = 0.0, -np.inf
    for j in range(1, d + 1):
        # smallest slope s_j >= low such that later constraints can be met with nondecreasing slopes is not needed:
        s = max(low, L[j] - cur)
        A.append(s)
        cur += s
        low = s
    return np.exp(np.array(A))


# (b) path lemma: f with f^(j)(xi_j) small, xi_0 <= ... <= xi_{N-1}, end point x_* = 0
cnt = 0
worst = -np.inf
for _ in range(4000):
    N = int(rng.integers(1, 9))
    xi = np.sort(rng.random(N)) * rng.random() ** 0.5
    if rng.random() < 0.3:
        xi[:] = xi[-1]
    # Goncharov polynomial: f^(N) = const, f^(j)(xi_j) = eta_j
    p = np.array([1.0])
    for j in range(N - 1, -1, -1):
        q = Po.polyint(p)
        q[0] -= Po.polyval(xi[j], q)
        q[0] += rng.normal() * 10.0 ** (-rng.uniform(1, 6)) * np.abs(q).max()
        p = q
    nrm = smallest_class(p)
    scale = 1 / nrm[0] * rng.choice([1.0, rng.random(), rng.random() ** 3])
    A = weight_for(nrm, scale)
    f = p * scale
    M = np.concatenate([[1.0], np.cumprod(A)])
    assert np.all(scale * nrm <= M * (1 + 1e-9))
    # smallest admissible t from the almost-zero condition
    need = [abs(Po.polyval(xi[j], Po.polyder(f, j) if j else f)) / (math.exp(j - N - 1) * M[j + 1]) for j in range(N)]
    t = max(need)
    if t >= 1 / A[-1]:
        continue
    H = xi[-1]
    val = abs(f[0])
    for k in range(1, N + 1):
        if H <= (1 / A[k - 1:] - t).sum() / e:
            cnt += 1
            worst = max(worst, math.log(max(val, 1e-300)) + k)
print("(b) path lemma: %d cases, max of log|f(x_*)| + k: %.4f (must be <= 0)" % (cnt, worst))
assert cnt > 500 and worst <= 1e-9

# (c) interpolation step
worst = 0.0
for _ in range(2000):
    N = int(rng.integers(2, 11))
    a = rng.random()
    # random compact E' in an interval of length a: union of small intervals, represented by its points
    m = 4000
    x = np.linspace(0, a, m)
    mask = np.zeros(m, bool)
    for _ in range(int(rng.integers(1, 6))):
        c, wd = rng.random() * a, rng.random() ** 3 * a
        mask |= np.abs(x - c) <= wd
    E = x[mask]
    if len(E) < 50 * N:
        continue
    mE = len(E) * a / m
    z = np.array([E[min(len(E) - 1, int(round(i * (len(E) - 1) / (N - 1))))] for i in range(N)])
    dQ = np.array([np.prod(np.abs(z[i] - np.delete(z, i))) for i in range(N)])
    worst = max(worst, (1 / dQ).sum() / (2 * e / mE) ** (N - 1))
    lag = [Po.polyfromroots(np.delete(z, i)) / dQ[i] for i in range(N)]
    y = np.linspace(z[0], z[-1], 201)
    for j in range(N):
        s = sum(np.abs(Po.polyval(y, Po.polyder(q, j) if j else q)) for q in lag).max()
        bound = math.factorial(j) * a ** (-j) * (4 * e * a / mE) ** (N - 1)
        assert s <= bound * (1 + 1e-6), (N, j, s, bound)
print("(c) max of sum 1/|Q'| over its bound: %.4f; bounds for P^(j) hold" % worst)
assert worst <= 1 + 1e-2
for nu in range(1, 400):
    lhs = (nu - 1) * math.log(16 * e) + math.log(1 + 4 * nu * math.exp(nu + 1))
    assert lhs <= nu * math.log(200)
print("    (16e)^{nu-1}(1+4 nu e^{nu+1}) <= 200^nu for nu < 400; 4e^4 = %.2f" % (4 * e ** 4))
print("    smallest constant from this proof: %.1f" % max(math.exp(((nu - 1) * math.log(16 * e) + math.log(1 + 4 * nu * math.exp(nu + 1))) / nu) for nu in range(1, 400)))


# (d) the inequality for polynomials in their smallest class
def bang(A, l):
    S, K = 0.0, math.floor(l)
    j = K
    while True:
        j += 1
        Aj = A[j - 1] if j <= len(A) else A[-1] * 1.0
        S += 1 / Aj
        if S >= e:
            return j - 1


worst = -np.inf
for _ in range(3000):
    d = int(rng.integers(1, 9))
    kind = rng.integers(0, 3)
    if kind == 0:
        p = Po.polyfromroots(rng.random(d))
    elif kind == 1:
        p = Po.polyfromroots(np.repeat(rng.choice([0.0, 0.5, 1.0]), d) + 0.02 * rng.normal(size=d))
    else:
        p = rng.normal(size=d + 1)
    nrm = smallest_class(p)
    scale = 1 / nrm[0] * rng.choice([1.0, rng.random(), rng.random() ** 4])
    A = weight_for(nrm, scale)
    f = p * scale
    n = bang(A, -math.log(scale * nrm[0]) if scale * nrm[0] < 1 else 0.0)
    c, a = rng.random(), rng.random() ** 2
    lo, hi = max(0, c - a / 2), min(1, c + a / 2)
    lam = rng.random() ** 2
    s = lo + rng.random() * (1 - lam) * (hi - lo)
    fI = np.abs(Po.polyval(np.linspace(lo, hi, 2001), f)).max()
    fE = np.abs(Po.polyval(np.linspace(s, s + lam * (hi - lo), 2001), f)).max()
    # the smallest constant c with ||f||_I <= (c/lam)^{n+1} ||f||_E
    worst = max(worst, lam * (fI / fE) ** (1 / (n + 1)))
print("(d) largest constant needed for the tested polynomials: %.3f (the theorem has 200)" % worst)
assert worst < 200
print("all assertions hold")
