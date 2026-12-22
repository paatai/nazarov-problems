# Curated by Paata Ivanisvili
"""Tests of the steps of the proof (evidence only).
1  Lemma 1: the functions Phi_l for random sets as in R8 (floor/ceiling choice of m): values on Lambda, sup |Phi_l(x)|(1+|x-l|)^2, decay of phi_l at +-1/2.
2  (F2): hat Phi(p+s) = sin(pi s)/pi * int_0^1 u(-x)x^{s-1}dx for a function M_rho with one-sided spectrum.
3  The construction: blocks, multipliers with the bumps zeta_j, iteration y -> Psi(y); values hat F(l) against the targets, sup norm of F.
   (Parameters far from those of the proof, small blocks; this tests the algebra and the signs, not the constants.)"""
import numpy as np
rng = np.random.default_rng(14)
def make(L, K0, dens=.5):
    out = []; x = 0.
    while len(out) < L:
        r = rng.integers(1, 5); out += [x + k for k in range(r)]; x += r - 1
        k = rng.integers(0, K0 + 1) if rng.random() < dens else 0
        g = x + np.cumsum(1 + rng.exponential(.3, k) * (rng.random(k) < .7) + 1e-3 * rng.random(k)); out += list(g)
        x = np.floor(g[-1]) + 2 + rng.integers(0, 2) * (rng.random() < .2) if k else x + 1
    return np.array(out[:L])
def matching(lam):
    isint = np.abs(lam - np.round(lam)) < 1e-12; R = set(np.round(lam[isint]).astype(int)); S = lam[~isint]; m = {}; tot = 0; i = 0; idx = np.where(~isint)[0]
    while i < len(idx):
        k = i
        while k + 1 < len(idx) and idx[k + 1] == idx[k] + 1: k += 1
        run = lam[idx[i:k + 1]]; fl = tot >= 0
        for l in run: m[l] = int(np.floor(l) if fl else np.ceil(l)); tot += m[l] - l
        i = k + 1
    used = R | set(m.values()); sig = {}
    for l in S:
        n0 = int(np.round(l)); d = 0
        if n0 not in used: sig[l] = n0; continue
        while True:
            c = [n for n in (n0 - d, n0 + d) if n not in used]
            if c: sig[l] = c[0]; break
            d += 1
    ps = np.cumsum([m[l] - l for l in S]) if len(S) else np.zeros(1)
    ms = [m[l] for l in S]; assert all(b > a for a, b in zip(ms, ms[1:])) and not (set(ms) & R)
    return isint, S, m, sig, np.abs(ps).max(), max([abs(sig[l] - l) for l in S], default=0)
def P(l, S, m, sig, x):
    x = np.asarray(x, float) + 0.; y = np.where(np.abs(x - np.round(x)) < 1e-9, x + 1e-7, x)
    v = np.sin(np.pi * y) / ((y - m[l]) * (y - sig[l]))
    for u in S:
        if u != l: v = v * (y - u) / (y - m[u])
    return v
sinc = np.sinc
print('1'); 
for K0 in (1, 2, 4):
    w = 0; z = 0; b = 0; k2 = k3 = 0
    for _ in range(12):
        lam = make(60, K0); isint, S, m, sig, a, s3 = matching(lam); k2 = max(k2, a); k3 = max(k3, s3)
        x = np.linspace(lam[0] - 40, lam[-1] + 40, 9001) + 1e-4
        for l in S[::3]:
            c = P(l, S, m, sig, np.array([l]))[0]; w = max(w, np.abs(P(l, S, m, sig, x) / c * (1 + np.abs(x - l)) ** 2).max())
            oth = lam[lam != l]; z = max(z, np.abs(P(l, S, m, sig, oth) / c).max())
            n = np.arange(int(l) - 3000, int(l) + 3000); co = P(l, S, m, sig, n) / c
            for s in (.1, .01, .001): b = max(b, abs((co * np.exp(2j * np.pi * n * (.5 - s))).sum()) / (s * np.log(np.e / s)))
    print('   K0=%d: max partial sum %.2f, max|sigma-l| %.2f; sup|Phi|(1+|x-l|)^2 = %.1f; |Phi| on the rest of Lambda <= %.1e; |phi(1/2-s)|/(s log(e/s)) <= %.1f' % (K0, k2, k3, w, z, b))
M = 2 ** 14; t = (np.arange(M) + .5) / M - .5; fr = np.fft.fftfreq(M, 1 / M).astype(int); sh = np.exp(-2j * np.pi * fr * t[0])
def H(r):
    c = np.fft.fft(r) / M * sh; c = np.where(fr < 0, 2 * c, np.where(fr == 0, c, 0)); return np.fft.ifft(c / sh) * M
mult = lambda r: np.exp(-H(r)); hat = lambda F, x: np.array([(F * np.exp(-2j * np.pi * q * t)).mean() for q in np.atleast_1d(x)])
r = 2 * (np.cos(2 * np.pi * t) > .3) + 1.5 * np.abs(np.sin(6 * np.pi * t)); U = mult(r); print('2  spectrum at n>0: %.1e, | |M|-e^-rho | <= %.1e' % (np.abs(hat(U, np.arange(1, 40))).max(), np.abs(np.abs(U) - np.exp(-r)).max()))
c = hat(U, -np.arange(0, 1500)); xx, ww = np.polynomial.legendre.leggauss(400); xx = (xx + 1) / 2; ww = ww / 2; u = np.array([(c * (-q) ** np.arange(1500)).sum() for q in xx])
for s in (1.3, 4.5, 20.25): print('   s=%.2f: %.8f %.8f' % (s, abs(hat(U, s)[0]), abs(np.sin(np.pi * s) / np.pi * (ww * u * xx ** (s - 1)).sum())))
print('3')
for K0, kill in ((1, 1), (2, 1), (3, 1), (2, 0)):
    N = 250; lam = make(N, K0, .7); lam = lam - np.round(lam[N // 2]); isint, S, m, sig, a, s3 = matching(lam); j = np.arange(N) + 4; k = np.floor(np.log(j) / np.log(4) + 1e-12).astype(int); ks = range(1, k.max() + 1)
    n = np.arange(-1500, 1500); phi = {}
    for l in S:
        co = P(l, S, m, sig, n) / P(l, S, m, sig, np.array([l]))[0]; full = np.zeros(M, complex); full[n % M] = co; phi[l] = np.fft.ifft(full / sh) * M
    wt = 4. ** -k * np.exp(2j * np.pi * rng.random(N)); y = {l: 0j for l in S}; eps = .25; q = 1
    fR = {b: sum((wt[i] * np.exp(2j * np.pi * lam[i] * t) for i in range(N) if k[i] == b and isint[i]), np.zeros(M, complex)) for b in ks}
    zeta = {b: (3. * (np.abs(np.abs(t) - .5) <= .5 * 4. ** -b) if kill else 0 * t) for b in ks}
    for it in range(25):
        f = {b: fR[b] + sum((y[lam[i]] * phi[lam[i]] for i in range(N) if k[i] == b and not isint[i]), np.zeros(M, complex)) for b in ks}
        F = np.zeros(M, complex)
        for b in ks: F = F * mult(eps * np.abs(f[b]) + (zeta[b + q] if b + q in zeta else 0)) + f[b]
        v = hat(F, lam); e = np.array([wt[i] - v[i] for i in range(N) if not isint[i]])
        for i in range(N):
            if not isint[i]: y[lam[i]] += wt[i] - v[i]
    er = np.abs(v - wt) * 4. ** k; ny = [np.sqrt(sum(abs(y[lam[i]]) ** 2 for i in range(N) if k[i] == b and not isint[i])) * 2. ** b for b in ks]
    print('   K0=%d, bumps %d, |S|=%d: max relative error on S %.1e, on R %.2f; ||F||_inf = %.2f (2/eps = %.0f), max ||f_k||_inf %.2f; 2^k||y||_{S_k}: %s' % (K0, kill, len(S), er[~isint].max(), er[isint].max(), np.abs(F).max(), 2 / eps, max(np.abs(f[b]).max() for b in ks), ' '.join('%.2f' % v for v in ny)))
