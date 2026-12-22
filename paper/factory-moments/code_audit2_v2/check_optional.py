"""Paper audit 2, version 2: numerical tests for optional.diff (evidence only; the proofs are in the diff).

(1) Lemma (angle distance): P(sqrt(n) d(x,Y) >= s) <= 2 exp(-s^2), E sqrt(n) d(x,Y) <= sqrt(pi), Y binomial / hypergeometric;
(2) barrier of the local sufficient condition: E Phi_n(J/n) - Phi_2n(x) >= (1-2^-s)/2 Phi_n(x), for random arrays e_m(y);
(3) 1+|z-x|/D_m(x) <= 9 (1+|z-y|/D_n(y)) if m <= n and d(x,y) <= 2 m^(-1/2);
(4) profiles with logarithmically growing width: E Psi(sqrt(n)(Y-xi)/c_{i+1}) >= (1-2(i+2)^-2) Psi(sqrt(2n)(x-xi)/c_i);
(5) sum_i 2^(-i a) Psi(2^(-i/2) u/c_i) <= C Omega(u), and it is not O((1+u)^(-2a));
(6) the complete one-bump sandwich with these profiles (practical constants): consistency, sandwich, coefficients, cost."""
import sys
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(5)
ang = lambda x: np.arcsin(np.sqrt(np.clip(x, 0, 1)))
lch = lambda n, k: gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)


def hyper(n, k):                      # law of J ~ H_{2n,n}(k, .): support and probabilities
    j = np.arange(max(0, k - n), min(k, n) + 1)
    return j, np.exp(lch(k, j) + lch(2 * n - k, n - j) - lch(2 * n, n))


def binom(n, p):
    j = np.arange(n + 1)
    if p in (0, 1): return j, (j == n * p).astype(float)
    return j, np.exp(lch(n, j) + j * np.log(p) + (n - j) * np.log1p(-p))


# (1)
worst, mean = 0, 0
for n in (1, 2, 3, 4, 5, 7, 8, 12, 16, 32, 64, 128, 256):
    laws = [(k / (2 * n), hyper(n, k)) for k in range(2 * n + 1)] + [(p, binom(n, p)) for p in np.r_[np.linspace(.001, .999, 60), 10. ** -np.arange(1, 9)]]
    for x, (j, pr) in laws:
        s = np.sqrt(n) * np.abs(ang(j / n) - ang(x)); o = np.argsort(-s); t = np.cumsum(pr[o])
        # P(s' >= s) at the atoms, ties included
        so = s[o]; last = np.r_[np.abs(np.diff(so)) > 1e-12, True]
        worst = max(worst, np.max((t[last] / (2 * np.exp(-so[last] ** 2))))); mean = max(mean, np.dot(pr, s))
assert worst <= 1 + 1e-9 and mean <= np.pi ** .5
print(f'(1) largest P(sqrt(n) d >= s)/(2 exp(-s^2)) = {worst:.4f}; largest E sqrt(n) d = {mean:.4f} <= {np.pi ** .5:.4f}')

# (2)
low = np.inf
for trial in range(12):
    alpha = rng.choice([.3, .5, 1, 1.7]); kap = rng.uniform(.05, .95) * 2 * alpha; eta = (2 * alpha - kap) / 4
    c = max(1, 4 * kap / (1 - 2 ** -eta)); ys = np.sort(np.r_[0, 1, rng.random(150), .5 + .01 * rng.random(50), 1e-3 * rng.random(50)])
    ms = 2 ** np.arange(0, 13); e = {m: m ** -alpha * rng.random(len(ys)) ** rng.choice([1, 8]) * (rng.random(len(ys)) < rng.choice([.05, 1])) for m in ms}
    ay = ang(ys)

    def Phi(n, x):
        d = np.abs(ang(np.atleast_1d(x))[:, None] - ay[None]); w = (1 + np.sqrt(n) * d / c) ** -kap
        return sum((m / n) ** eta * np.max(w * e[m][None], axis=1) for m in ms if m >= n)
    for n in (1, 2, 4, 16, 64):
        P = Phi(n, np.arange(n + 1) / n); P2 = Phi(2 * n, np.arange(2 * n + 1) / (2 * n)); Px = Phi(n, np.arange(2 * n + 1) / (2 * n))
        for k in range(2 * n + 1):
            j, pr = hyper(n, k); low = min(low, (np.dot(pr, P[j]) - P2[k]) / Px[k] / ((1 - 2 ** -eta) / 2))
assert low >= 1
print(f'(2) smallest (E Phi_n(J/n) - Phi_2n(x)) / ((1-2^-eta)/2 Phi_n(x)) = {low:.4f} (must be >= 1), 12 random arrays')

# (3)
D = lambda n, x: np.maximum(np.sqrt(x * (1 - x) / n), 1 / n)
r = 0
for _ in range(400):
    m = 2 ** rng.integers(0, 15); n = m * 2 ** rng.integers(0, 10); a = rng.random(2000) ** rng.choice([1, 4, 12]) * np.pi / 2
    b = np.clip(a + rng.uniform(-2, 2, 2000) / m ** .5, 0, np.pi / 2); x, y = np.sin(a) ** 2, np.sin(b) ** 2
    z = np.where(rng.random(2000) < .5, rng.random(2000), np.clip(y + rng.normal(size=2000) * D(n, y) * 3, 0, 1))
    r = max(r, np.max((1 + np.abs(z - x) / D(m, x)) / (1 + np.abs(z - y) / D(n, y))))
assert r <= 9
print(f'(3) largest ratio {r:.3f} <= 9')

# (4)
Psi = lambda r, be: np.maximum(1, np.abs(r)) ** -be
C0 = 4.0; cc = lambda i: C0 * np.sqrt(np.log(i + 2))
low = np.inf
for be in (2, 3, 5):
    for n in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512):
        for k in range(0, 2 * n + 1, max(1, n // 64)):
            j, pr = hyper(n, k); x = k / (2 * n)
            for xi in (.5, .3, .26):
                i = np.arange(0, 40)[:, None]
                L = (Psi(np.sqrt(n) * (j[None] / n - xi) / cc(i + 1), be) * pr[None]).sum(1); R = Psi(np.sqrt(2 * n) * (x - xi) / cc(i[:, 0]), be)
                low = min(low, np.min(L / R - (1 - 2 / (i[:, 0] + 2.) ** 2)))
assert low >= -1e-12
print(f'(4) smallest margin {low:.4e} >= 0 (c_i = 4 sqrt(log(i+2)), n <= 512, i < 40)')
rho = np.cumprod(1 / (1 - 2 / (np.arange(1, 200000) + 2.) ** 2)); print(f'    rho_infinity = {rho[-1]:.4f} < 3')

# (5)
for al in (.5, 1.5):
    be = np.floor(2 * al) + 1; out = []
    for lu in (0, 1, 3, 10, 30, 100, 300, 1000, 3000, 10000):          # u = e^lu
        i = np.arange(1, int(2 * lu / np.log(2)) + 400); lr = lu - i / 2 * np.log(2) - np.log(cc(i))
        lt = -i * al * np.log(2) - be * np.maximum(0, lr); s = lt.max() + np.log(np.exp(lt - lt.max()).sum())
        l1 = np.logaddexp(0, lu); lom0 = -2 * al * l1; lom = lom0 + al * np.log(1 + np.log(1 + l1)); out.append((np.exp(s - lom), np.exp(s - lom0)))
    print(f'(5) alpha={al}: sum/Omega(u):', ' '.join(f'{a:.2f}' for a, _ in out), '| sum/(1+u)^(-2a):', ' '.join(f'{b:.2f}' for _, b in out))


# (6)
def psi(t):
    o = np.zeros_like(t, dtype=float); m = np.abs(t) < 1; o[m] = np.exp(1 - 1 / (1 - t[m] ** 2)); return o


def elevate(c):                       # degree n -> 2n through the exact laws H_{2n,n}(k, .)
    n = len(c) - 1; o = np.empty(2 * n + 1)
    for k in range(2 * n + 1): j, pr = hyper(n, k); o[k] = np.dot(pr, c[j])
    return o


def ev(c, y):
    n = len(c) - 1; return np.array([np.dot(binom(n, p)[1], c) for p in y])


def one_bump(alpha, w, xi):
    be, th, cs = 2, 1., 1.; a = w ** (2 * alpha); b = lambda y: a * psi((y - xi) / w)          # q = 1, QI_n = B_n, eps = 1
    W = lambda y: a * w ** -be * (1 + np.abs(y - xi) / w) ** -be; phi = lambda n, y: th * n ** -be + y * (1 - y) / n
    Nb = next(2 ** l for l in range(1, 40) if 2 ** l >= (cs * w) ** -2); Ls = [2 ** l for l in range(1, 40) if 2 ** l <= 8 * Nb]
    y = np.unique(np.clip(np.r_[np.linspace(0, 1, 301), xi + w * np.linspace(-3, 3, 241)], 0, 1)); g = lambda n: np.arange(n + 1) / n
    need = 0
    for n in Ls:
        if n < Nb: continue
        need = max(need, np.max(np.abs(ev(b(g(n)), y) - b(y)) / ev(W(g(n)) * phi(n, g(n)), y)))
        if 2 * n in Ls:
            br = elevate(W(g(n)) * phi(n, g(n))) - W(g(2 * n)) * phi(2 * n, g(2 * n)); assert br.min() > 0
            need = max(need, np.max(np.abs(b(g(2 * n)) - elevate(b(g(n)))) / br))
    DD = 1.25 * need; A = 2 * (3 ** be + DD * (th + 1)); rh = [1, 1]
    for i in range(1, 60): rh.append(rh[-1] / (1 - 2 / (i + 2) ** 2))

    def co(n):
        x = g(n)
        if n < Nb: i = int(round(np.log2(Nb / n))); F = A * a * rh[i] * Psi((x - xi) * np.sqrt(n) / cc(i), be); return -F, F
        return b(x) - DD * W(x) * phi(n, x), b(x) + DD * W(x) * phi(n, x)
    s1 = s2 = np.inf; mc = 0; ps = xi + w * np.array([0, 1, 2, 4, 8, 16, 32]); ps = ps[ps <= 1]; mom = np.zeros(len(ps))
    for n in Ls:
        G, H = co(n); mc = max(mc, np.abs(G).max(), np.abs(H).max()); s1 = min(s1, (b(y) - ev(G, y)).min() / a, (ev(H, y) - b(y)).min() / a)
        mom += n ** alpha * ev(H - G, ps)
        if 2 * n in Ls: G2, H2 = co(2 * n); s2 = min(s2, (G2 - elevate(G)).min() / a, (elevate(H) - H2).min() / a)
    assert s1 > -1e-9 and s2 > -1e-9
    de = np.abs(ps - xi) / w; Om = (1 + de) ** (-2 * alpha) * (1 + np.log(1 + np.log(1 + de))) ** alpha
    print(f'(6) alpha={alpha}, w=1/{round(1 / w)}, xi={xi}, N_b={Nb}: min margins (S1) {s1:.2e}, (S2) {s2:.2e} (times a); max coefficient/a = {mc / a:.1f} <= 3A = {3 * A:.1f};'
          f' cost/Omega(delta/w) for delta/w=0,1,2,4,..:', ' '.join(f'{m / o:.0f}' for m, o in zip(mom, Om)))


if '--bump' in sys.argv:
    for al, w, xi in ((.5, 1 / 16, .5), (.5, 1 / 32, .5), (.5, 1 / 32, .3), (.25, 1 / 32, .5)): one_bump(al, w, xi)
