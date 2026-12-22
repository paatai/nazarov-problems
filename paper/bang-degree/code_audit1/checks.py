"""Paper audit 1 of paper/bang-degree, draft 1: independent numerical checks.  Evidence only; all proofs were read by hand.

1  Section 3.2, Case B: inequality (3.6) for random and adversarial data.
2  Theorem 1.1 for polynomials with real zeros in [0,1], in the smallest weight that contains them.
3  Lemma 3.1, both cases: the extremal solutions of the recursion (3.1).
4  Theorem 1.3: formula (6.1), Markov's inequality for random polynomials, asymptotics (1).
5  Theorem 1.4: the two-sided bound for N_A in the Cauchy classes.
6  Lemma 8.1: the quantity max |P_j(B')| j!/B^j for phi = x+x(1-x)/10 against kappa^j.
7  Lemma 8.2 for random pairs of weights.
8  Theorem 1.12(3), explicit map: W_j <= (8/5)^j M_j, admissibility of A', and N' <= C(N+1).
9  The examples of Section 1.4 and of Theorem 1.6.
Run: nice -n 10 python3 checks.py   (one core, about two minutes)"""
import math
import random
from fractions import Fraction as Q
import numpy as np
import mpmath as mp

random.seed(3)
rng = np.random.default_rng(3)
E = math.e


def NA(inv, l, theta=E, nmax=10**7):
    """largest N with sum_{l<j<=N} inv(j) < theta (inv = 1/A)"""
    j, s = math.floor(l), 0.
    while j < nmax:
        s += inv(j + 1)
        if s >= theta:
            return j
        j += 1
    return math.inf


# ---------------------------------------------------------------- 1
worst, cnt = -9., 0
for _ in range(400000):
    n = random.randint(1, 25)
    K = random.randint(0, 30)
    kind = random.random()
    steps = [random.expovariate(1) * (random.random() < (.3 if kind < .5 else 1)) for _ in range(n)]
    y = [1.]
    for s in steps[:-1]:
        y.append(y[-1] * math.exp(s * random.choice((.05, .5, 2))))
    y = y[::-1]                                   # y_1 >= ... >= y_n = 1
    z = random.random() if kind < .7 else 1 - 10**random.uniform(-6, 0)
    if z <= 0 or z >= 1:
        continue
    if n > K and sum(y[K:]) >= z * n:             # the end-point estimate on [0,x_*] is violated: excluded
        continue
    t = K + n * math.log(z) - sum(map(math.log, y))
    k = math.ceil(t) - 1                          # the largest integer k < t
    if k < 0:
        continue
    cnt += 1
    s = sum(y[K:n]) if n > K else 0.
    s += max(0, n + k - max(K, n))                # u_j <= u_n for j > n: worst case u_j = u_n
    worst = max(worst, s - z * n)
print("1  (3.6): %d admissible cases, max of (sum - D)/u_n = %.2e (must be <= 0)" % (cnt, worst))
assert worst <= 1e-9

# ---------------------------------------------------------------- 2
bad, ratio = 0, 0.
xs = np.linspace(0, 1, 4001)
for _ in range(1500):
    N = random.randint(1, 14)
    mode = random.random()
    if mode < .3:
        roots = np.sort(rng.random(N))
    elif mode < .6:
        a = rng.random()
        roots = np.sort(np.concatenate((a * rng.random(N // 2) * .3, 1 - .3 * rng.random(N - N // 2))))
    elif mode < .8:
        roots = np.repeat(rng.random(), N)
    else:
        roots = (1 + np.cos(np.pi * (np.arange(N) + .5) / N)) / 2
    P = np.poly1d(roots, True)
    norms, D = [], P
    for j in range(N + 1):
        r = D.deriv().roots if D.order > 0 else []
        r = [x.real for x in np.atleast_1d(r) if abs(np.imag(x)) < 1e-9 and 0 <= x.real <= 1]
        norms.append(max([np.abs(D(xs)).max()] + [abs(D(x)) for x in r]))
        D = D.deriv()
    c = math.exp(-random.choice((0, .3, 1, 1.7, 3, 8)) * random.random()) / norms[0]
    logs = [0.] + [math.log(c * x) for x in norms[1:]]
    # smallest log-convex majorant with M_0 = 1: A(j) = the smallest nondecreasing sequence with M_j >= c*norms[j]
    # (greedy from above is not unique; take slopes of the least concave ... here: A constant from the right maximum)
    A = [0.] * (N + 1)
    lm = 0.
    for j in range(1, N + 1):
        need = max((logs[i] - lm) / (i - j + 1) for i in range(j, N + 1)) if random.random() < .5 else logs[j] - lm
        A[j] = max(need, A[j - 1] if j > 1 else -math.inf)
        lm += A[j]
    ok, lm = True, 0.
    for j in range(1, N + 1):
        lm += A[j]
        ok &= lm >= logs[j] - 1e-12
    assert ok
    inv = lambda j: math.exp(-A[min(j, N)])
    n = NA(inv, math.log(1 / (c * norms[0])))
    ratio = max(ratio, N / n if n else 0)
    bad += N > n
print("2  Theorem 1.1: 1500 polynomials with N <= 14 zeros in [0,1]: %d violations, max N/n_f = %.3f" % (bad, ratio))
assert bad == 0

# ---------------------------------------------------------------- 3
worst1 = worst2 = -9.
for _ in range(300):
    N = random.randint(1, 9)
    Ls = random.choice((1.0, 1.5, 4., 50.))
    A = [None, random.uniform(.2, 3)]
    for j in range(2, N + 2):
        A.append(A[-1] * random.uniform(1, Ls))
    h = [sum(1 / A[j] for j in range(i + 1, N + 1)) / E for i in range(N + 1)]
    m = 6000
    grid = np.linspace(0, h[0], m + 1)
    dx = h[0] / m
    for case in (1, 2):
        L = max([A[j + 1] / A[j] for j in range(1, N + 1)] + [1.])
        init = [0.] * N + [1.] if case == 1 else [math.exp(j - N) / (6 * L) for j in range(N + 1)]
        v = np.ones(m + 1) if case == 1 else np.minimum(1, init[N] + A[N + 1] * grid)
        for j in range(N - 1, -1, -1):
            low = np.concatenate(([0.], np.cumsum((v[1:] + v[:-1]) / 2) * dx))
            v = np.minimum(1, init[j] + A[j + 1] * low)
        w = max(float(np.interp(h[k - 1], grid, v)) * math.exp(k) for k in range(1, N + 1))
        if case == 1:
            worst1 = max(worst1, w)
        else:
            worst2 = max(worst2, w)
print("3  Lemma 3.1: max of e^k v_0(h_{k-1}): case (1) %.4f, case (2) %.4f (claimed <= 1; discretization error about 1e-3)" % (worst1, worst2))
assert worst1 <= 1.002 and worst2 <= 1.002

# ---------------------------------------------------------------- 4
def T_deriv(d):
    """T_d^{(j)}(1), j=0..d, exactly"""
    t = [Q(1)]
    for i in range(d):
        t.append(t[-1] * (d * d - i * i) / (2 * i + 1))
    return t


for d in (1, 2, 5, 9):
    c = np.polynomial.chebyshev.cheb2poly([0] * d + [1])
    p = np.poly1d(c[::-1])
    for j in range(d + 1):
        assert abs(p.deriv(j)(1.) - float(T_deriv(d)[j])) <= 1e-9 * max(1, float(T_deriv(d)[j]))
        assert T_deriv(d)[j] * 2**j / math.factorial(j) == Q(4)**j * Q(d, d + j) * math.comb(d + j, 2 * j)
viol = 0.
for _ in range(400):
    d = random.randint(1, 9)
    p = np.poly1d(np.polynomial.chebyshev.cheb2poly(rng.normal(size=d + 1) * rng.integers(0, 2, d + 1) + 1e-3)[::-1])
    x = np.linspace(-1, 1, 3001)
    n0 = np.abs(p(x)).max()
    for j in range(1, d + 1):
        viol = max(viol, np.abs(p.deriv(j)(x)).max() / (float(T_deriv(d)[j]) * n0))
print("4  Markov: max of |p^{(j)}|/(T_d^{(j)}(1)|p|) for random p = %.6f (<= 1)" % viol)
for r in (.25, 1., 3.):
    for d in (50, 400, 3000):
        lg = [0.]
        for i in range(d):
            lg.append(lg[-1] + math.log(2 * (d * d - i * i) / (2 * i + 1) / ((i + 1) / r)))
        La = max(lg)
        n = NA(lambda j: r / j, La) if d <= 400 or r <= 1 else None
        print("   r=%.2f d=%4d: Lambda = %.3f, 2 arcsinh(sqrt r) d = %.3f, difference/log d = %.3f%s"
              % (r, d, La, 2 * math.asinh(math.sqrt(r)) * d, (La - 2 * math.asinh(math.sqrt(r)) * d) / math.log(d),
                 "" if n is None else ", max of the Bang degree / d = %.3f, predicted %.3f" % (n / d, math.exp(E / r) * 2 * math.asinh(math.sqrt(r)))))

# ---------------------------------------------------------------- 5
ok = True
for r in (.7, 1., 2.5):
    for l in list(np.arange(0, 12, .37)) + [50., 200.5]:
        n = NA(lambda j: r / j, l)
        ok &= math.exp(E / r) * math.floor(l) - 1 <= n < math.exp(E / r) * (math.floor(l) + 1)
print("5  Theorem 1.4: bounds for N_A hold for all tested l:", ok)
assert ok

# ---------------------------------------------------------------- 6
mp.mp.dps = 60
kap = mp.mpf(11) / 10                              # x_0 = 0, phi(z) - phi(0) = 1.1 z - 0.1 z^2
def Pj(j, B):
    """coefficient of z^j in exp(iB(1.1 z - 0.1 z^2))"""
    a, b = 1j * B * kap, -1j * B / 10
    return mp.fsum(a**(j - 2 * m) * b**m / (mp.factorial(j - 2 * m) * mp.factorial(m)) for m in range(j // 2 + 1))


print("6  Lemma 8.1 for phi = x+x(1-x)/10, kappa = 1.1: (max_{B'} |P_j(B')| j!/B^j)^{1/j}, B' in [3B/4,B]")
for R in (.5, 2, 10, 100):
    row = []
    for j in (20, 60, 120):
        B = mp.mpf(R) * j
        best = max(abs(Pj(j, B * (1 - mp.mpf(i) / 160))) for i in range(41))
        row.append(float((best * mp.factorial(j) / B**j) ** (mp.mpf(1) / j)))
    print("   B/j = %5.1f: j=20 %.4f, j=60 %.4f, j=120 %.4f" % (R, *row))

# ---------------------------------------------------------------- 7
worst = -9.
for _ in range(20000):
    N = random.randint(3, 60)
    A = np.sort(np.exp(rng.normal(size=N) * random.choice((.1, 1, 3))) * np.arange(1, N + 1) ** random.choice((0, 1, 1.5)))
    Ap = np.sort(A * np.exp(rng.normal(size=N) * random.choice((.05, .5, 2))) * random.uniform(.5, 2))
    q = random.uniform(.3, 3)
    d = np.cumsum(np.log(q * A / Ap))
    D = max(0., d.max())
    L = random.randint(1, N - 1)
    lhs = (1 / Ap[L:]).sum()
    rhs = (1 / A[L:]).sum() / q + math.exp(D / L) * L / (E * q * math.exp(np.log(A[:L]).sum() / L))
    worst = max(worst, lhs / rhs)
print("7  Lemma 8.2: max of (left side)/(right side) = %.6f (<= 1)" % worst)
assert worst <= 1 + 1e-12

# ---------------------------------------------------------------- 8
R_ = [None, 1, 3]
J = [None, 2000, None]
L_ = [0, 8 * R_[1] * J[1]]
J[2] = 2000 * (L_[1] + 1)
L_.append(8 * R_[2] * J[2])
top = L_[2]
j = np.arange(1, top + 1, dtype=float)
A = np.empty(top)
Ap = np.empty(top)
for i in (1, 2):
    s = (j > L_[i - 1]) & (j <= L_[i])
    A[s] = np.where(j[s] <= J[i], j[s] / 8, R_[i] * J[i])
    Ap[s] = np.where(j[s] <= J[i] / 20, 1.6 * j[s], np.where(j[s] <= J[i], .08 * J[i], 1.6 * R_[i] * J[i]))
Em = np.cumsum(np.log(Ap) - np.log(1.6 * A))
assert (np.diff(A) >= 0).all() and (np.diff(Ap) >= -1e-9 * Ap[1:]).all() and Em.min() >= 0
SA, SAp = np.concatenate(([0.], np.cumsum(1 / A))), np.concatenate(([0.], np.cumsum(1 / Ap)))
p = np.unique(np.concatenate((np.arange(0, 40000), np.geomspace(1, top / 90, 4000).astype(int), np.linspace(J[2] * .7, J[2] * 1.05, 2000).astype(int))))
p = p[p < top / 90 + (p > J[2] * .5) * top]
n = np.searchsorted(SA, SA[p] + E, side='left') - 1
np_ = np.searchsorted(SAp, SAp[p] + E, side='left') - 1
good = (np_ < top) & (n < top)
print("8  explicit map: min E_j = %.3f >= 0; max of (N'+1)/(N+1) over %d values of p = %.1f (finite range J_1=2000, J_2=%d)"
      % (Em.min(), good.sum(), ((np_[good] + 1) / (n[good] + 1)).max(), J[2]))
c = [Q(0)] * 40
for m_ in range(40):                              # [t^j] 80/(80-11t-t^2) by its recursion
    c[m_] = (Q(80) if m_ == 0 else Q(0)) / 80 + (Q(11) * c[m_ - 1] / 80 if m_ else 0) + (c[m_ - 2] / 80 if m_ > 1 else 0)
assert all(c[m_] <= Q(1, 5)**m_ for m_ in range(40))

# ---------------------------------------------------------------- 9
f = lambda x: 4 / E * x * (1 - x)
assert abs(f(.5) - 1 / E) < 1e-15 and 4 / E <= 2 and 8 / E <= 4
assert NA(lambda j: E / j * (1 + 1e-15), math.log(1 / .8)) == 0 and .3 <= 1 / E
assert NA(lambda j: E, math.log(1 / (.99 * E**-2 * 2.5))) == 1 and .99 * E**-2 * 2 <= 1 / E
for t in (.02, .05, .1):
    M = [1., 3 * math.sqrt(3) / (8 * t)]
    n = math.exp(E / (5 * t) - 1) - 1
    print("9  quotient example t=%.2f: exp(e/(5t)-1)-1 = %.3g, e^{1/(4t)} = %.3g" % (t, n, math.exp(1 / (4 * t))))
print("all assertions hold")
