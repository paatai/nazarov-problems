# Curated by Paata Ivanisvili
"""Hostile audit A2: separate tests of the new lemmas (floating point, evidence only).  (1) Lemmas 6 and 8 for random even densities f with f^{1/(n-1)} concave, n = 5, for each single density (not only in the mean);
(2) Lambda >= (j/beta)^2 - (n-1)(n-2)/6 against the exact first Dirichlet eigenvalue of a cap of S^{n-1}; (3) the kernel bound kappa_f against R^2 of the indicator of a pair of caps;
(4) numbers quoted in the text; (5) comparison of the stored certificates with a new run."""
import sys, json, numpy as np
sys.path.insert(0, '../code_audit_A')
from attack import gl
from attack5 import tables, Cbeta
from math import pi, sqrt
rng = np.random.default_rng(7); n = 5; m = 4; phi, chi, ph = tables(n, 20000); CB = {p: Cbeta(n, p, 20001) for p in (1, 3, 4, 6, 8, 12)}; from attack import eps_dual
low = {}; x, w = gl(40)
for it in range(20000):
    k = rng.integers(1, 6); t = np.sort(np.r_[0, rng.random(k - 1), 1]); sl = np.sort(rng.exponential(1, k) * (rng.random(k) < .8)); v = np.r_[1, 1 - np.cumsum(sl * np.diff(t))]
    if v[-1] < 0: v = (v - v[-1]) if rng.random() < .5 else np.maximum(1 - (1 - v) / (1 - v[-1]) * rng.random(), 0)
    v = v / v[0]; M = {}
    for p in (0, 2, 1, 3, 4, 6, 8, 12):
        M[p] = 2 * sum(np.sum(w / 2 * (b - a) * (a + (b - a) * (x + 1) / 2) ** p * (va + (vb - va) * (x + 1) / 2) ** m) for a, b, va, vb in zip(t[:-1], t[1:], v[:-1], v[1:]))
    q = sqrt(M[2] / M[0]); y = q / M[0] / ph; i = np.searchsorted(phi, y * (1 - 1e-10), side='right') - 1; low['Lemma 6'] = min(low.get('Lemma 6', 9), 1 / q - (chi[i] if i >= 0 else sqrt(3)))
    for p, (P, C) in CB.items():
        c = M[p] / M[0] / q ** p / (eps_dual(n, p) * n / (n + p) * (n + 2) ** (p / 2)); b = np.interp(y * ph, P[::-1], C[::-1]); low['Lemma 8 p=%d' % p] = min(low.get('Lemma 8 p=%d' % p, 9), (b - c) / c * (1 if p > 2 else -1))
print('(1) 20000 random densities; smallest slack:', ', '.join('%s: %.1e' % kv for kv in low.items()))
def lam1(be, d=4, N=4000):                                                                    # first Dirichlet eigenvalue of the cap of angle be in S^d, finite differences
    from scipy.linalg import eigh_tridiagonal
    h = be / N; th = (np.arange(N) + .5) * h; wt = np.sin(th) ** (d - 1); wf = np.sin(np.arange(1, N) * h) ** (d - 1); D = np.r_[0, wf] + np.r_[wf, 2 * np.sin(be) ** (d - 1)]; return eigh_tridiagonal(D / h ** 2 / wt, -wf / h ** 2 / np.sqrt(wt[:-1] * wt[1:]), select='i', select_range=(0, 0))[0][0]
print('(2) beta, eigenvalue of the cap, lower bound:', [(b, round(lam1(b), 2), round((3.8317 / b) ** 2 - 2, 2)) for b in (.1, .3, .6, 1.)])
def R2cap(be, w0, K=200001):                                                                  # R^2 of the indicator of {theta < be or > pi-be} at a point at angle w0 from the axis; Monte Carlo
    z = rng.normal(size=(K, 5)); a = np.array([np.cos(w0), np.sin(w0), 0, 0, 0]); zeta = z - np.outer(z @ a, a); zeta /= np.linalg.norm(zeta, axis=1)[:, None]; g = rng.normal(size=(K, 5)); g -= np.sum(g * zeta, 1)[:, None] * zeta; g /= np.linalg.norm(g, axis=1)[:, None]; return np.mean(abs(g[:, 0]) > np.cos(be))
for be in (.15, .25):
    S = 2 * (2 - 3 * np.cos(be) + np.cos(be) ** 3) / 4; si = lambda t: (t - np.sin(t) * np.cos(t)) / 2; s3 = lambda t: (2 - 3 * np.cos(t) + np.cos(t) ** 3) / 3; t = np.linspace(.02, 1.55, 500); kf = np.min(8 / (3 * pi) * (S / np.sin(t) + 2 * (si(t) - s3(t) / np.sin(t)) * 3 / 4)); print('(3) pair of caps of angle %.2f, measure %.5f: sup R^2 f ~ %.4f (Monte Carlo) <= kappa = %.4f' % (be, S, max(R2cap(be, 0), R2cap(be, be / 2)), kf))
# (Lemma 6: near the double cone phi(1) - phi(tau) is of order (1-tau)^5, so a rounding error 1e-12 of f(0) q moves chi by 1e-2; therefore y is lowered by 1e-10 here; verify5.cpp uses rigorous one-sided bounds)
P, C = CB[4]; print('(4) C_4 at Phi = phi_B: %.3f; G-quotient at M_5: %.2f' % (np.interp(ph, P[::-1], C[::-1]), sum(j * 1.5396007 ** (j - 1) for j in range(1, 6)) / 5))
try:
    A, B_ = json.load(open('../code_A2/p8_n5_certificates.json')), json.load(open('/tmp/work/n113_p8n5/code_A2/p8_n5_certificates.json')); d = 0
    def fl(c): return [c] if isinstance(c, (int, float)) and not isinstance(c, bool) else sum((fl(z) for z in (c.values() if isinstance(c, dict) else c)), []) if isinstance(c, (dict, list)) else []
    same = len(A) == len(B_) and all(len(fl(a)) == len(fl(b)) for a, b in zip(A, B_)); print('(5) new run of p8_n.py: same structure %s, largest difference of a number: %.1e' % (same, max(abs(u - v) for a, b in zip(A, B_) for u, v in zip(fl(a), fl(b))) if same else -1))
except Exception as e: print('(5)', e)
