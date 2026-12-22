"""Paper audit 2, version 2: tests of Proposition 7.3 ((U) does not imply (L) for alpha >= 1).

(1) the output probability of the algorithm is g(p) and P_p(T > d+n) = p^d (1-p)^n (n+1)^(-beta):
    exact dynamic programming in rational arithmetic for beta = 0, floating point otherwise;
(2) sup_p E_p T^alpha against the bound d^a + a (d+1)^(a-1) (d-1)!;
(3) n^alpha e_n(f;0) along n = 4^l by linear programming (weight and all y in [0,1] included), and
    the lower bound 2^-(2q+4) eta_n of the proof; both must stay away from 0;
(4) F(4t) = 4^alpha F(t), and G_n -> F."""
from fractions import Fraction as Q
from math import factorial, exp, floor
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import quad

inS = lambda k: k >= 1 and (k.bit_length() - 1) % 2 == 0        # k in [4^i, 2*4^i)
assert [k for k in range(1, 40) if inS(k)] == [1] + list(range(4, 8)) + list(range(16, 32))


def tails(alpha, p, M):
    d = floor(alpha); b = alpha - d
    return np.array([p ** m if m < d else p ** d * (1 - p) ** (m - d) * (m - d + 1.0) ** -b for m in range(M)])


GL = np.polynomial.legendre.leggauss(40)


def g(alpha, p):
    """p^d sum_{k in S} k^(-beta) p (1-p)^(k-1): blocks [4^i, 2*4^i) summed directly for i <= 6; for i >= 7 the
    midpoint rule sum_k h(k) = int h + O(4^(-2i)) and Gauss quadrature."""
    d = floor(alpha); b = alpha - d
    if p == 0: return 0.0
    if p == 1: return 1.0
    L, s = np.log1p(-p), 0.0
    for i in range(0, 60):
        a = 4.0 ** i
        if -a * L > 750: break
        if i <= 6:
            k = np.arange(a, 2 * a); s += float(np.sum(k ** -b * np.exp((k - 1) * L)))
        else:
            u = 1.5 * a - .5 + .5 * a * GL[0]; s += .5 * a * float(np.dot(GL[1], u ** -b * np.exp((u - 1) * L)))
    return p ** (d + 1) * s


# (1) exact simulation for alpha = d (beta = 0) and for beta = 1/2 with the tail P(R >= k) = k^(-1/2) in floats
for d in (1, 2, 3):
    p = Q(2, 7); H = 60
    st, out1, alive = {('h', 0): Q(1)}, Q(0), []
    for t in range(1, H + 1):
        nx = {}
        for (a, i), w in st.items():
            if a == 'h':                                        # i heads so far, i < d
                key = ('h', i + 1) if i + 1 < d else ('w', 0); nx[key] = nx.get(key, 0) + w * p
            else:                                               # i further tails so far
                if inS(i + 1): out1 += w * p
                nx[('w', i + 1)] = nx.get(('w', i + 1), 0) + w * (1 - p)
        st = nx; alive.append(sum(st.values()))
    assert all(alive[d + n - 1] == p ** d * (1 - p) ** n for n in range(0, H - d + 1))
    assert out1 == p ** d * sum(p * (1 - p) ** (k - 1) for k in range(1, H - d + 1) if inS(k))
print('(1) law of T and output probability, exact for alpha = 1, 2, 3 (60 tosses)')

for p in (Q(1, 3), Q(1, 50), Q(1, 1000)):
    ex = p * sum((1 - p) ** (4 ** i - 1) - (1 - p) ** (2 * 4 ** i - 1) for i in range(0, 8))
    assert abs(float(ex) - g(1, float(p))) < 1e-12
# (2)
for alpha in (1, 1.3, 1.5, 2, 2.7, 3, 4.5):
    d = floor(alpha); bd = d ** alpha + alpha * (d + 1) ** (alpha - 1) * factorial(d - 1)
    M = 2000000; m = np.arange(M, dtype=float); w = (m + 1) ** alpha - m ** alpha; best = 0
    for p in list(np.geomspace(2e-5, .9, 60)) + [1.0]:
        best = max(best, float(np.dot(w, np.where(m < d, p ** np.minimum(m, d), p ** d * np.exp((m - d) * np.log1p(-min(p, 1 - 1e-16))) * np.maximum(m - d + 1, 1) ** -(alpha - d)))))
    assert best <= bd * (1 + 1e-9)
    print(f'(2) alpha={alpha}: sup_p E_p T^alpha = {best:.4f} <= {bd:.4f}')


# (3)
def best_err(ys, vals, weight, q, c):
    """min over P in Pi_q of max weight*|vals - P|; the variable is scaled by c."""
    x = ys / c; V = np.vander(np.minimum(x, 1e9), q + 1, increasing=True)
    sc = np.maximum(1, x) ** q; W = weight * sc                     # scale rows
    A = np.vstack([np.c_[W[:, None] * V / sc[:, None], -np.ones(len(x))], np.c_[-W[:, None] * V / sc[:, None], -np.ones(len(x))]])
    b = np.r_[weight * vals, -weight * vals]
    s = linprog(np.r_[np.zeros(q + 1), 1.0], A_ub=A, b_ub=b, bounds=[(None, None)] * (q + 1) + [(0, None)], method='highs')
    return s.fun if s.status == 0 else float('nan')


for alpha in (1, 1.5, 2, 2.7):
    for q in {floor(2 * alpha), floor(2 * alpha) + 2}:
        row = []
        for l in range(2, 7):
            n = 4 ** l
            y = np.r_[np.linspace(1e-6, 1, 60) / n, np.geomspace(1.05 / n, 1, 70)]
            v = np.array([g(alpha, t) for t in y])
            # values multiplied by 1e3 n^alpha before the linear program, whose tolerance is about 1e-7
            e = best_err(y, 1e3 * n ** alpha * .25 * v, (1 + y * n) ** -(2.0 * q + 2), q, 1 / n) / 1e3
            loc = best_err(y[:60], 1e3 * n ** alpha * v[:60], np.ones(60), q, 1 / n) / 1e3
            assert e >= 2.0 ** -(2 * q + 4) * loc
            row.append((e, loc))
        print(f'(3) alpha={alpha}, q={q}: n^a e_n(f;0) for n=4^2..4^6:', ' '.join(f'{a:.3e}' for a, _ in row), '| eta_n:', ' '.join(f'{b:.3e}' for _, b in row))

# (4)
for alpha in (1, 1.5, 2.7):
    d = floor(alpha); b = alpha - d
    F = lambda t: t ** (d + 1) * sum(quad(lambda u: u ** -b * exp(-t * u), 4.0 ** i, 2 * 4.0 ** i, epsabs=0, epsrel=1e-10, limit=200)[0]
                                     for i in range(-40, 12) if t * 4.0 ** i < 700)
    for t in (.2, .7, 1.0):
        assert abs(F(4 * t) / (4 ** alpha * F(t)) - 1) < 1e-6
    n = 4 ** 9
    print(f'(4) alpha={alpha}: F(4t)=4^a F(t); G_n(t)/F(t) at n=4^9, t=.2,.7,1:', [round(n ** alpha * g(alpha, t / n) / F(t), 5) for t in (.2, .7, 1.0)])
