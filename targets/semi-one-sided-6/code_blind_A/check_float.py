# Curated by Paata Ivanisvili
# Floating point tests of Statements 5, 6, 7 and of Lemmas 5-7 of the report (evidence only).
# Statement 6: zero-free functions delta = exp(-2 sum mu^(q) z^q) with discrete or absolutely continuous mu, and polynomials with zeros in 1/2<|z|<1.
# Statements 5 and 7: the exact extremal value of |h^(N)| under ||h||<=1, int_F |h|^2 <= rho^2 and the condition on the spectrum (frequencies up to N+M)
#   is min_{t>=0} (1+t rho^2) <(1+tQ)^{-1} e_N, e_N>, Q = Gram matrix of the exponentials on F (S-lemma for two Hermitian forms).
import numpy as np, sys
from scipy.optimize import minimize_scalar
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def expser(p, n):                                     # coefficients of exp(sum_{k>=1} p_k z^k)
    e = np.zeros(n + 1, complex); e[0] = 1
    for k in range(1, n + 1): e[k] = sum(j * p[j] * e[k - j] for j in range(1, k + 1)) / k
    return e
def cost(c, K):
    K = sorted(K)
    if not K: return 1.
    n = K[-1]; c = np.concatenate([c, np.zeros(max(0, n + 1 - len(c)))]); R = np.array([[c[k - m] if m <= k else 0 for m in range(n + 1)] for k in K] + [[1] + [0] * n])
    return np.linalg.norm(np.linalg.lstsq(R, np.array([0] * len(K) + [1], complex), rcond=1e-14)[0])
def clusters(q, L, wide):
    Ks, last = [], L
    for j in range(q):
        x = last + 1 + int(rng.choice([0, 0, 1, 2, 5, rng.integers(0, 15)])); w = int(rng.integers(0, 6 if wide[j] else 2)); K = {x} | {x + i for i in range(1, w + 1) if rng.random() < .8}; Ks.append(K); last = max(K)
    return Ks
def least_r(Ks, J):                                   # least r for the condition of Statement 6 on the clusters with index in J
    xs = [min(K) for K in Ks]; m = len(J)
    for r in range(1, m + 1):
        if all(xs[J[i]] - max(Ks[J[i] - 1]) - 1 >= xs[J[i - r]] for i in range(r, m)): return r
    return 1

n6 = n7l = 0; worst = 0; wl = 0
for _ in range(1500):
    kind = rng.integers(0, 3); n = 80; zz = np.exp(2j * np.pi * np.arange(4096) / 4096)
    if kind == 0:                                     # discrete mu; a = e^M, b computed on |z| = 1/2
        k = rng.integers(1, 4); ze = np.exp(2j * np.pi * rng.random(k)); mm = rng.random(k) * rng.choice([.3, 1.5]); M = mm.sum()
        c = expser(np.array([0] + [-2 * (mm * ze.conj() ** j).sum() for j in range(1, n + 1)]), n); a = np.exp(M); P = lambda z: (mm[None, :] * (1 - abs(z[:, None]) ** 2) / abs(ze[None, :] - z[:, None]) ** 2).sum(1); b = np.exp(P(zz / 2) - M).max()
        assert b <= np.exp(2 * M) * (1 + 1e-9)
    elif kind == 1:                                   # |delta| = e^phi, phi trigonometric polynomial with mean 0
        p = np.zeros(n + 1, complex); j = int(rng.integers(1, 7)); p[1:j + 1] = (rng.normal(size=j) + 1j * rng.normal(size=j)) * rng.choice([.2, .8]); c = expser(p, n); f = lambda z: np.exp(np.polyval(p[::-1], z)); a = abs(f(zz)).max(); b = (1 / abs(f(zz / 2))).max()
    else:                                             # polynomial with zeros in 1/2 < |z| < 1.5
        ro = rng.uniform(.52, 1.5, rng.integers(1, 5)) * np.exp(2j * np.pi * rng.random(1)); c = np.poly(ro)[::-1]; c = c / c[0]; a = abs(np.polyval(c[::-1], zz)).max(); b = (1 / abs(np.polyval(c[::-1], zz / 2))).max()
    nor = np.linalg.norm(c); L = int(rng.choice([0, 0, 1, 3])); q = int(rng.integers(1, 5)); inP = rng.random(q) < .5; Ks = clusters(q, L, inP)
    if max(Ks[-1]) > 40: continue
    J = [j for j in range(q) if not inP[j]]; m = len(J); w = max([max(Ks[j]) - min(Ks[j]) for j in J] + [0]); r = least_r(Ks, J); s = [max(K) - min(K) + 1 for K in Ks]
    base = set(range(1, L + 1)); co = cost(c, base); lhs = cost(c, base.union(*Ks)); rhs = co * np.prod([2. ** (s[j] - 1) * a * b for j in range(q) if inP[j]]) * nor ** (min(m, r) * (w + 1))
    assert lhs <= rhs * (1 + 1e-7), (kind, Ks, L, lhs, rhs); n6 += 1; worst = max(worst, lhs / rhs)
    A = base; cA = co                                 # Lemma 7 for every cluster in the chain
    for j in range(q):
        B = A | Ks[j]; cB = cost(c, B); assert cB <= 2. ** (s[j] - 1) * a * b * cA * (1 + 1e-7); wl = max(wl, cB / (2. ** (s[j] - 1) * a * b * cA)); A, cA = B, cB; n7l += 1
print(f"Statement 6: {n6} random cases hold, largest quotient {worst:.4f}; Lemma 7: {n7l} cases, largest quotient {wl:.4f}")

def extremal(N, K, arcs, rho, M=60):
    idx = np.array([N - k for k in sorted(K, reverse=True)] + list(range(N, N + M + 1))); d = idx[:, None] - idx[None, :]; Q = np.zeros(d.shape, complex)
    for u, v in arcs:
        with np.errstate(all='ignore'): Q += np.where(d == 0, v - u, (np.exp(2j * np.pi * d * v) - np.exp(2j * np.pi * d * u)) / (2j * np.pi * np.where(d == 0, 1, d)))
    lam, E = np.linalg.eigh(Q); lam = np.clip(lam, 0, 1); e2 = abs(E[list(idx).index(N)]) ** 2
    g = lambda lt: (1 + np.exp(lt) * rho ** 2) * (e2 / (1 + np.exp(lt) * lam)).sum()
    best = min((minimize_scalar(g, bounds=(u, u + 6), method='bounded').fun for u in range(-20, 40, 5)), default=1); return min(best, 1.) ** .5
n57 = 0; rows = []
for _ in range(400):
    nu = rng.choice([.6, .8, .9, .97]); k = int(rng.integers(1, 4)); cuts = np.sort(rng.random(k)); gap = (1 - nu) / k                      # complement of F: k arcs
    arcs = []; pos = 0.
    ok = all(cuts[i + 1] - cuts[i] > gap for i in range(k - 1)) and cuts[-1] + gap < 1
    if not ok: continue
    for u in cuts: arcs.append((pos, u)); pos = u + gap
    arcs.append((pos, 1.)); assert abs(sum(v - u for u, v in arcs) - nu) < 1e-9
    rho = 10. ** -rng.uniform(.5, 5); L = int(rng.choice([0, 0, 1, 2])); q = int(rng.integers(1, 5)); inP = rng.random(q) < .4; Ks = clusters(q, L, inP); N = max(Ks[-1]) + int(rng.integers(0, 4))
    if N > 50: continue
    J = [j for j in range(q) if not inP[j]]; m = len(J); p = q - m; w = max([max(Ks[j]) - min(Ks[j]) for j in J] + [0]); r = least_r(Ks, J); s = [max(K) - min(K) + 1 for K in Ks]; eps = 1 if L else 0
    val = extremal(N, set(range(1, L + 1)).union(*Ks), arcs, rho); ex7 = nu - (2 * eps + 3 * p + min(m, r) * (w + 1)) * (1 - nu); b7 = 2 ** .5 * 2. ** (L + sum(s[j] - 1 for j in range(q) if inP[j])) * rho ** ex7
    wa = max(max(K) - min(K) for K in Ks); ra = least_r(Ks, list(range(q))); sa = min(q, ra); ex5 = nu - (sa * (wa + 1) + 2 * eps) * (1 - nu); b5 = 2 ** .5 * 2. ** L * rho ** ex5
    assert val <= b7 * (1 + 1e-6) and val <= b5 * (1 + 1e-6), (nu, rho, Ks, L, val, b5, b7); n57 += 1
    if ex5 > 0: rows.append((val / b5, nu, rho, L, sa, wa, val, b5))
rows.sort(reverse=True)
print(f"Statements 5 and 7: exact extremal value below both bounds in {n57} cases, {len(rows)} of them with a positive exponent in Statement 5; the largest quotients:")
for x in rows[:4]: print("   value/bound %.3f: nu=%.2f rho=%.1e L=%d s=%d w=%d value %.4e bound %.4e" % x)
