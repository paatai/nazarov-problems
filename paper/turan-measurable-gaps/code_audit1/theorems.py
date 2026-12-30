# Curated by Paata Ivanisvili
# Theorems 1.1, 1.2 and 1.4 of turan-measurable-gaps against linear programming (paper audit 1). I = [0,1].
# value = max |p(x)| subject to |p| <= 1 on a fine grid of E (|.| replaced by a regular 24-gon that contains the disc of radius cos(pi/24)): a lower bound for the true extremal value up to the grid.
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(1290)
def cn(n, r):
    x = 2*r - 1; p0, p1, t = 1., x, 1.
    for k in range(1, n): t += (2*k + 1)*p1**2; p0, p1 = p1, ((2*k + 1)*x*p1 - k*p0)/(k + 1)
    return t**.5
def random_E(k):
    c = np.sort(rng.random(2*k)); c[1::2] = c[0::2] + (c[1::2] - c[0::2])*rng.uniform(.1, 1, k)**2; return [(c[2*i], c[2*i + 1]) for i in range(k) if c[2*i + 1] - c[2*i] > 1e-3]
def grid(E, N=240):
    L = sum(b - a for a, b in E); return np.concatenate([(a + b)/2 - (b - a)/2*np.cos(np.linspace(0, np.pi, max(12, int(N*(b - a)/L)))) for a, b in E])
def extremal(L, E, x):
    t = grid(E); L = L - L.mean(); A = np.exp(1j*np.outer(t, L)); U, s, V = np.linalg.svd(A, full_matrices=False)
    if s[-1] < 1e-9*s[0]: return None
    T = V.conj().T/s; A = A @ T; a = np.exp(1j*L*x) @ T; th = np.exp(-2j*np.pi*np.arange(24)/24); rows = np.concatenate([np.hstack([(w*A).real, -(w*A).imag]) for w in th]); sc = np.abs(a).max()
    r = linprog(-np.concatenate([a.real, -a.imag])/sc, A_ub=rows, b_ub=np.full(len(rows), np.cos(np.pi/24)), bounds=(None, None), method='highs'); return -r.fun*sc if r.status == 0 else None
def run(sym, H, trials):
    m = [0, 0, None]; done = 0
    while done < trials:
        n = int(rng.integers(2, 7)); g = H*np.where(rng.random(n - 1) < .6, 1, rng.random(n - 1)); g = np.maximum(g, g[::-1]) if sym else g; L = np.concatenate([[0], np.cumsum(g)]); E = random_E(int(rng.integers(1, 4)))
        if not E: continue
        r = 1/sum(b - a for a, b in E); x = rng.choice([0., 1., rng.random()])
        if any(a <= x <= b for a, b in E) or r > 12: continue
        v = extremal(L, E, x)
        if v is None: continue
        done += 1; q = v/cn(n, r); m = [max(m[0], q), max(m[1], v/(21*r)**(n - 1)), (n, round(r, 2)) if q > m[0] else m[2]]
    return m
print('Theorem 1.2 (symmetric, gaps <= pi): max value/c_n(r) = %.4f, value/(21 r)^(n-1) = %.4f, at %s' % tuple(run(True, np.pi, 400)))
print('Theorem 1.1 (gaps <= 2.19): max value/c_n(r) = %.4f (allowed: n), value/(21 r)^(n-1) = %.4f, at %s' % tuple(run(False, 2.19, 400)))
print('gaps up to 12, no theorem with 4 (only Theorem 1.4): max value/c_n(r) = %.4f, value/(21 r)^(n-1) = %.4f, at %s' % tuple(run(False, 12., 400)))
