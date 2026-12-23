"""Curated by Paata Ivanisvili
Audit A2, check 4: the auditor's construction without the density condition (Section 5 of audit_hostile_A2.md), for sets with large gaps.
For the block J_k: Omega = {M_k > th}, its components omega_i with elements of J_k, free points W_i to the left of omega_i, weights from the function
tan(pi w/6), multipliers M_i, functions F_i, E = sum M_i F_i.  Output: bounded Hilbert sums, op, sup, L1 norm, decay, interpolation error, type."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
from common import *
def weights(W, delta=.5):
    """p_w = int over the cell of rho / int rho, rho = Re tan(pi w/6), w = 1_e + i h, e = union of (w-delta/4, w+delta/4); int rho = pi |e|/6 exactly"""
    W = np.sort(W); a, b = W - delta / 4, W + delta / 4; g, gw = np.polynomial.legendre.leggauss(24); s = W[:, None] + g * delta / 4
    s_ = s.ravel(); h = np.zeros(len(s_))
    for i in range(0, len(s_), 2000): h[i:i + 2000] = (np.log(np.abs(s_[i:i + 2000, None] - a)) - np.log(np.abs(s_[i:i + 2000, None] - b))).sum(1) / np.pi
    rho = (np.sqrt(3) / 2) / (.5 + np.cosh(np.pi * h / 3)); m = (rho.reshape(s.shape) * gw).sum(1) * delta / 4; return m / m.sum(), m.sum() / (np.pi / 6 * len(W) * delta / 2)
def components(lamk, th):
    """components of {x : sup_{s>=1} #(lamk in (x-s,x+s))/2s > th}, computed on a grid of step 1/4"""
    n = len(lamk); R = n / (2 * th) + 2; lo, hi = lamk[0] - R, lamk[-1] + R; x = np.arange(np.floor(lo), np.ceil(hi), .25); M = np.zeros(len(x)); s = 1.0
    while s <= R: M = np.maximum(M, (np.searchsorted(lamk, x + s, 'left') - np.searchsorted(lamk, x - s, 'right')) / (2 * s)); s *= 1.1
    on = M > th; d = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])); return [(x[i], x[j - 1]) for i, j in zip(d[::2], d[1::2])], on.sum() * .25
def build(lam, a, k, th=1 / 12, H=4):
    n = len(lam); r = np.arange(1, n + 1); J = (r >= 2 ** k) & (r < 2 ** (k + 1)); lamk = lam[r < 2 ** (k + 1)]; comp, om = components(lamk, th)
    comp = [(p, q) for p, q in comp if np.any((lam[J] > p) & (lam[J] < q))]; left = int(max((H + 1) * (q - p) for p, q in comp)) + 40; pad = 60
    z, pos, f = complete(lam, a, left, int(lam[-1] - lam[0]) + pad); free = np.setdiff1d(np.arange(len(z)), pos); G = np.sinc(z[:, None] - z[None, :]); LU = np.linalg.inv(G)
    ys = np.arange(np.floor(z[0]), np.ceil(z[-1])) + .5 + .013; E = np.zeros((len(ys), J.sum())); yt = np.random.default_rng(0).uniform(z[0] * .8 + z[-1] * .2, z[-1], 30); Et = np.zeros((30, J.sum())); El = np.zeros((n, J.sum())); hs = 0; mass = []; l1 = 0
    jl = np.flatnonzero(J)
    for p, q in comp:
        l = q - p; W = z[free][(z[free] >= p - H * l) & (z[free] <= p - l)]; assert len(W) >= l, (len(W), l)
        half = len(W) // 2; Ws = [W[:half], W[half:]]; ps = []
        for w in Ws: pw, ms = weights(w); ps.append(pw); mass.append(ms)
        def Mult(y):
            out = np.ones(len(y))
            for w, pw in zip(Ws, ps): out = out * (pw * (p - w) / (y[:, None] - w)).sum(1)
            return out
        yy = np.random.default_rng(1).uniform(p - (H + 1) * l, q + l, 1500)
        for w, pw in zip(Ws, ps): hs = max(hs, (np.abs((pw / (yy[:, None] - w)).sum(1)) * len(w) / (1 + 1 / np.abs(yy[:, None] - w).min(1))).max())
        idx = [i for i in jl if p < lam[i] < q]; c = LU[:, pos[idx]] / Mult(lam[idx]); col = [np.searchsorted(jl, i) for i in idx]
        ev = lambda y: Mult(y)[:, None] * (np.sinc(y[:, None] - z[None, :]) @ c)
        A = ev(ys); E[:, col] += A; Et[:, col] += ev(yt); El[:, col] += ev(lam + 1e-8)
    t = np.linspace(-.5, .5, 801); psi = np.exp(-2j * np.pi * np.outer(t, ys)) @ E; sup = 2.0 ** -k * np.abs(psi).sum(1).max(); op = np.linalg.norm(E, 2)
    typ = np.abs(np.sinc(yt[:, None] - ys[None, :]) @ E - Et).max(); I = np.zeros((n, J.sum())); I[jl, np.arange(len(jl))] = 1; dec = 0
    if n >= 2 ** (k + 2): y0 = lam[2 ** (k + 2) - 1]; dec = 4 ** 2 * np.linalg.norm(E[ys >= y0], 2)
    flat = 2.0 ** (k / 2) * 2.0 ** -k * max(np.linalg.norm(E @ np.exp(2j * np.pi * np.random.default_rng(i).random(len(jl)))) for i in range(20))
    return len(comp), om / 2 ** k, hs, (min(mass), max(mass)), op, flat, sup, dec, np.abs(El - I).max(), typ
if __name__ == "__main__":
    rnd = np.random.default_rng(11)
    for name in ("isolated far points", "clusters of random length and distance", "runs with gaps 1..8", "one dense run, then sparse"):
        for eta in (.25, .45):
            for k in (2, 3, 4):
                N = 2 ** (k + 2); lam = [1.0]
                while len(lam) < N:
                    j = len(lam)
                    if name[0] == 'i': g = rnd.integers(20, 60)
                    elif name[0] == 'c': g = 1 if rnd.random() > .15 else rnd.integers(5, 150)
                    elif name[0] == 'r': g = rnd.integers(1, 9)
                    else: g = 1 if j < 2 ** k + 2 ** (k - 1) else rnd.integers(1, 40)
                    x = np.floor(lam[-1] + 1e-9) + g + eta * rnd.integers(0, 2); x += (x - lam[-1] < 1); lam.append(x)
                c, om, hs, ms, op, flat, sup, dec, i, ty = build(np.array(lam), 0.0, k)
                print("%-38s eta=%.2f k=%d span %5d: components %2d |Omega|/2^k %5.1f  Hilbert %.2f mass %.4f..%.4f  op %5.2f  2^(k/2)||T|| %5.2f  sup %5.2f  dec %.3f  (int %.0e typ %.0e)" % (name, eta, k, lam[-1], c, om, hs, *ms, op, flat, sup, dec, i, ty), flush=True)
