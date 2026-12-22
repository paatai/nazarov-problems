# Curated by Paata Ivanisvili
# Hostile audit A of targets/semi-one-sided-4: independent tests of
#  (I)   the separation indices of Corollary 3 (exact integers);
#  (II)  Steps 1 and 3 of the proof of Theorem 4 (exact rational arithmetic, random intervals, both signs of lambda):
#        (a) t_i >= theta'(t_{i-1}+l_{i-1}) for i >= max(i0,2); (b) t_{i0} >= theta' Lambda'; (c) the inclusion of the exceptional set;
#        at most one lattice point per interval; k_1 >= theta' L/2; k_i-k_{i-1} > kappa_{i-r} with r of Theorem 4 and kappa_0 = L;
#  (III) Proposition 6: the least norm of a correction W and the supremum over polynomials c (generalized eigenvalue).
import math, random
from fractions import Fraction as Fr
import numpy as np

def sep(ks):
    r = 1
    while not all(ks[i] - (ks[i - 1] if i else 0) > (ks[i - r] if i >= r else 0) for i in range(len(ks))): r += 1
    return r
a = sorted({(3 ** j) // (2 ** j) for j in range(1, 401)}); fib = [1, 2]
while len(fib) < 300: fib.append(fib[-1] + fib[-2])
R = lambda th: next(r for r in range(1, 10 ** 4) if (th - 1) * th ** (r - 1) > 1)
print('(I) floor((3/2)^j), j<=400: least r =', sep(a), '; Fibonacci (300 terms): least r =', sep(fib),
      '; R(3)=%d R(2)=%d R(8/5)=%d R(3/2)=%d R(5/4)=%d' % tuple(R(Fr(x)) for x in ('3', '2', '8/5', '3/2', '5/4')))
random.seed(5); worst = 0
for _ in range(3000):                                       # random lacunary integer sequences: least r <= R(theta)
    th = Fr(random.randint(105, 300), 100); k = [random.randint(1, 6)]
    while k[-1] < 10 ** 9: k.append(math.ceil(th * k[-1]) + random.choice([0, 0, 0, 1, random.randint(0, k[-1])]))
    assert sep(k) <= R(th); worst += sep(k) == R(th)
print('    3000 random theta-lacunary sequences: least r <= R(theta) always, equality in', worst, 'cases')

random.seed(6); n_cases = n_pts = 0; heads = []
for _ in range(4000):
    th = Fr(random.choice([110, 125, 150, 200, 300, 500]), 100); tp = (1 + th) / 2
    r = next(q for q in range(2, 1000) if (tp - 1) * tp ** (q - 1) > 2)
    ak = Fr(random.randint(1, 40), random.randint(1, 3)); c = Fr(1, 8 * (r + 3)); lam = Fr(random.randint(-300, 300), 10)
    Lam = 2 * abs(lam) + Fr(random.randint(1, 200), 10)      # "k large": Lambda_k >= 2|lambda|, c/a_k <= 1
    t = Fr(random.randint(0, 50), 10); iv = []
    for i in range(random.randint(1, 60)):
        l = c / ak * random.choice([0, 1, Fr(random.randint(0, 100), 100)]); iv.append((t, l)); t = th * (t + l) + random.choice([0, 0, Fr(random.randint(0, 30), 10), t / 3])
    W = Lam + abs(lam); T = [(x + lam, l) for x, l in iv]
    i0 = next((i for i, (x, l) in enumerate(T) if x >= tp * W), None)
    near = T if i0 is None else T[:i0]
    Lp = max([W] + [x + l for x, l in near if x + l > 0])
    assert Lp <= tp * W + 1
    if i0 is None: continue
    for i in range(max(i0, 1), len(T)): assert T[i][0] >= tp * (T[i - 1][0] + T[i - 1][1])      # (a), 0-based index
    assert T[i0][0] >= tp * Lp                                                                 # (b)
    for _2 in range(20):                                                                       # (c) random points beyond the window
        xi = -(Lp + Fr(random.randint(1, 10 ** 6), 10 ** 6) * T[-1][0])
        if not any(x <= -xi <= x + l for x, l in T[i0:]):
            y = xi + lam; assert y < 0 and not (-Lam <= y < 0) and not any(x <= -y <= x + l for x, l in iv)
    ap = (r + 3) * ak; om = (1 + Fr(random.randint(0, 1000), 1000)) / (4 * ap); L = math.floor(4 * ap * Lp); ks = []
    for x, l in T[i0:]:
        lo, hi = math.ceil(x / om), math.floor((x + l) / om); assert hi - lo <= 0
        if hi == lo and lo > L: ks.append(lo)                     # Lemma 2.6: the head consists of m <= -L-1 only; |m| <= L is the near block
    n_cases += 1; n_pts += len(ks)
    if ks:
        assert ks[0] > L and ks[0] >= tp * L / 2
        kap = lambda j: 0 if j < 0 else (L if j == 0 else ks[j - 1])
        for i in range(1, len(ks) + 1): assert ks[i - 1] - kap(i - 1) > kap(i - r)
        heads.append(len(ks))
print(f'(II) {n_cases} random spectral sets with a far part, {n_pts} lattice points, largest head {max(heads)}: (a), (b), (c), k_1 >= theta\' L/2 and the hypothesis of Theorem 2 hold in all cases')

rng = np.random.default_rng(8); bad = 0; mx = 0
for _ in range(400):
    kap, s = int(rng.integers(0, 7)), int(rng.integers(1, 6)); A = kap + int(rng.integers(0, 9)); Q = A + s
    d = np.r_[1.0, (rng.normal(size=Q) + 1j * rng.normal(size=Q)) * rng.uniform(.2, 2) * np.exp(rng.uniform(-.3, .3) * np.arange(Q))]
    v = np.r_[1.0, rng.normal(size=kap) + 1j * rng.normal(size=kap)]
    D = lambda k, m: d[k - m] if 0 <= k - m <= Q else 0
    M = np.array([[D(A + j, m) for m in range(kap + 1, A + s + 1)] for j in range(1, s + 1)]); Rj = np.array([sum(v[m] * D(A + j, m) for m in range(kap + 1)) for j in range(1, s + 1)])
    W = -np.linalg.pinv(M) @ Rj; assert np.abs(M @ W + Rj).max() < 1e-8
    C = np.array([[D(q, s - j) for j in range(1, s + 1)] for q in range(Q + 1)])          # coefficients of (c*delta), c = sum c_j z^{s-j}
    full, low = C.conj().T @ C, C[:Q - kap].conj().T @ C[:Q - kap]
    sup = math.sqrt(max(np.linalg.eigvals(np.linalg.solve(low, full)).real)); ratio = math.sqrt(1 + np.linalg.norm(W) ** 2 / np.linalg.norm(v) ** 2)
    bad += ratio > sup * (1 + 1e-7); mx = max(mx, ratio / sup)
print(f'(III) Proposition 6: 400 random cases, violations {bad}, largest ratio to the bound {mx:.4f}')
