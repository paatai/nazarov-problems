# Curated by Paata Ivanisvili
# Checks for the audit of the second proof (blind_reconstruction_A.md: every a < 3/5, every eta < 1/10). Evidence only.
# (1) Exponents in exact arithmetic. a = kappa^{(1-3d)/(1+k)}, K = a^{-k}; every quantity is written as a power of a: kappa = a^q, q = (1+k)/(1-3d).
#     k in [4/3, 3/2), 0 < d <= (3-2k)/100. "X << Y" means exponent(X) > exponent(Y).
# (2) Dissipation, Lemma 2 (iv): int h Lam r >= -C ||h||_1 for r = F(psi+h) - F(psi), F(s) = s^3/3 near 0: smallest value of the quotient for random h
#     that are concentrated at very different scales.
# (3) Self-interaction, Lemma 6 (4): S = int_{x>0} chi w u_1[w] for w odd in x, 0 <= w <= a on x > 0; the claim is |S| <= C a M Q log(2+1/x_min),
#     Q = int_{x>0} x chi w. M = 2, so that M x is small for thin strips; the quotient |S|/(a int_{x>0} chi w) (trivial bound: O(1), useless for the
#     proof) has to go to 0 like x log(1/x) as the strip gets thinner. The strips are rough in y on purpose.
# (4) The number in Lemma 6 (4): phi(s)s^-3 - phi(s+)s+^-3 lies in [0, s^-3 - s+^-3] only where the cut-off phi is constant; in general there is an
#     extra term O(x x'). Printed: the largest violation and the largest value of violation/(x x').
# (5) Correction to checks_numeric.py, item (5): the limit h_0 -> 0 of int over N_(s/5) of |theta_0 - b sgn(sin y)| / b, s = 0.05 (cut-off j as there).
from fractions import Fraction as Fr
import numpy as np
# (1)
def tests(k, d):
    q = (1 + k) / (1 - 3 * d); eps = Fr(31, 20); K = -k; ly = 1 - d; r3 = 1 - d; mu0 = Fr(1, 50); tf = 2 - 2 * d   # e^{-(2+4d)t_f} <= a^{2-2d}
    e = tf * (2 - 7 * d) / (2 + 4 * d)
    return {'kappa <= a^(7/3)': q - Fr(7, 3), 'a^(5/2) <= kappa^(1-3d)': Fr(5, 2) - (1 + k), 'kappa K << a': q + K - 1, 't_f <= log(1/a): (2-d)/(2+4d) < 1': 1 - (2 - d) / (2 + 4 * d),
            'log(1/a) <= L/2': Fr(1, 2) - 1 / q, 'initial J: a^(10/3-d) << a^(31/10)': Fr(10, 3) - d - Fr(31, 10), 'kappa^(4/3) << a^(31/10)': q * Fr(4, 3) - Fr(31, 10),
            '(a l_y)^3 a^2 l_y vs a^(4-d)': 3 * (1 + ly) + 2 + ly - (4 - d), 'eps K << a^(1/25) (then |r| <= a^(1/50))': eps + K - Fr(1, 25), 'rho_2^2 mu <= a': 2 * (eps - 1) + mu0 - 1,
            'kappa K <= a (velocity, |zeta|<kappa)': q + K - 1, 'x_c << l_y': 1 - ly, 'x_c << rho_3': 1 - r3, 'kappa << rho_3': q - r3, 'a << L^-C l_y': 1 - ly,
            'a^(3-3d) <= kappa^(1-d)': 3 - 3 * d - q * (1 - d), 'decay: e >= 2-14d': e - (2 - 14 * d), 'Q(0) e^(-(2-7d)t_f) <= a^(6-20d)': (4 - d) + e - (6 - 20 * d),
            'exit time log(L2/l_y)/(2-3d) < t_f': (2 - d) / (2 + 4 * d) - (1 - d) / (2 - 3 * d), 'lower bound: kappa K << a (Lemma 8)': q + K - 1, 'Sigma: a^3 << a': Fr(2),
            'END 1: a^(6-20d) << a^3 K^-2': (6 - 20 * d) - (3 + 2 * k), 'END 2: kappa^(2-4d) a << a^3 K^-2': q * (2 - 4 * d) + 1 - (3 + 2 * k)}
low = {}; n = 0
for i in range(0, 200):
    k = Fr(4, 3) + (Fr(3, 2) - Fr(4, 3)) * Fr(i, 200)
    for j in range(1, 21):
        d = (3 - 2 * k) / 100 * Fr(j, 20); n += 1
        for nm, v in tests(k, d).items(): low[nm] = min(low.get(nm, (Fr(99), 0, 0)), (v, k, d))
print(f'(1) {n} pairs (k,d); smallest margin of each inequality (>= 0 needed; 0 only for the non-strict ones)')
for nm, (v, k, d) in low.items(): print(('  ok  ' if v > 0 or (v == 0 and '<=' in nm) else '  BAD ') + f'{nm:46s} {float(v):.6f}  at k={float(k):.4f}, d={float(d):.6f}')
print('    final exponent k(1-3d)/(1+k): k=4/3, d->0:', Fr(4, 3) / Fr(7, 3), '  k->3/2, d->0:', Fr(3, 2) / Fr(5, 2))
# (2), (3) on the torus of period 2 pi
N = 512; h_ = 2 * np.pi / N; g = np.arange(N) * h_; X, Y = np.meshgrid(g, g, indexing='ij'); kx = np.fft.fftfreq(N, 1 / N)[:, None]; ky = np.fft.rfftfreq(N, 1 / N)[None, :]; KK = np.sqrt(kx**2 + ky**2)
Lam = lambda f: np.fft.irfft2(KK * np.fft.rfft2(f), s=(N, N)); rng = np.random.default_rng(5); wrap = lambda u: (u + np.pi) % (2 * np.pi) - np.pi
F = lambda s: np.where(np.abs(s) < .5, s**3 / 3, np.sign(s) * (1 / 24 + (np.abs(s) - .5) * .25 + (np.abs(s) - .5)**2 * .25)); psi = 2 * np.sin(X) * np.sin(Y); worst = 9
for t in range(200):
    h = 0 * X
    for _ in range(rng.integers(1, 8)):
        w = 10**rng.uniform(-1.7, .3); c = rng.uniform(0, 2 * np.pi, 2) if rng.random() < .5 else np.array([rng.normal() * .1, rng.uniform(0, 2 * np.pi)]); h = h + rng.uniform(-2, 2) * np.exp(-(wrap(X - c[0])**2 + wrap(Y - c[1])**2) / w**2)
    r = F(psi + h) - F(psi); worst = min(worst, (h * Lam(r)).sum() / np.abs(h).sum())
print(f'(2) smallest value of int h Lam r / ||h||_1 over 200 random h: {worst:.3f}')
Ki = np.where(KK > 0, 1 / np.where(KK > 0, KK, 1), 0); u1 = lambda f: np.fft.irfft2(-1j * ky * Ki * np.fft.rfft2(f), s=(N, N)); x = wrap(X); y = wrap(Y); M = 2.; chi = np.exp(-M * y**2); pos = (x > 0) & (x < 3)
N = 1024; h_ = 2 * np.pi / N; g = np.arange(N) * h_; X, Y = np.meshgrid(g, g, indexing='ij'); kx = np.fft.fftfreq(N, 1 / N)[:, None]; ky = np.fft.rfftfreq(N, 1 / N)[None, :]; KK = np.sqrt(kx**2 + ky**2)
Ki = np.where(KK > 0, 1 / np.where(KK > 0, KK, 1), 0); x = wrap(X); y = wrap(Y); chi = np.exp(-M * y**2); pos = (x > 0) & (x < 3); out = []
for d0 in (.4, .2, .1, .05, .025):
    r1 = r2 = 0
    for t in range(16):
        f1 = d0 * (1 + .8 * np.sin(rng.integers(1, 12) * y + rng.uniform(0, 6))); prof = np.exp(-((np.abs(x) - f1) / (d0 * rng.uniform(.4, 1)))**2) * (.5 + .5 * np.sin(rng.integers(1, 20) * y + rng.uniform(0, 6)))
        w = np.sign(x) * prof * np.minimum(1, np.abs(x) / (.3 * d0)) * (np.abs(x) < 2.5); S = abs((chi * w * u1(w))[pos].sum() * h_**2); Q = (x * chi * w)[pos].sum() * h_**2; m = (chi * w)[pos].sum() * h_**2
        r1 = max(r1, S / (M * Q * np.log(2 + 1 / d0))); r2 = max(r2, S / m)
    out.append((d0, r1, r2))
print('(3) width, sup |S|/(a M Q log), sup |S|/(a int chi w):', '; '.join(f'{d:.3f}: {p:.4f}, {q_:.4f}' for d, p, q_ in out))
# (4)
ph = lambda s: np.where(s < .5, 1, np.where(s > 1, 0, 1 - ((s - .5) / .5)**2 * (3 - 2 * (s - .5) / .5))); xx, xp = 10**rng.uniform(-3, -.7, (2, 400000)); e = rng.uniform(0, 1.1, 400000); s = np.sqrt((xx - xp)**2 + e**2); sp = np.sqrt((xx + xp)**2 + e**2); ok = s > .05
v = (ph(s) / s**3 - ph(sp) / sp**3 - (1 / s**3 - 1 / sp**3))[ok]; print(f'(4) largest excess over s^-3 - s+^-3: {v.max():.3f}; largest excess/(x x\'): {(v/(xx*xp)[ok]).max():.2f}; smallest value of the bracket: {(ph(s)/s**3-ph(sp)/sp**3)[ok].min():.1e}')
# (5)
n5 = 4000; q5 = (np.arange(n5) + .5) * (np.pi / 2) / n5; ps = np.sin(q5)[:, None] * np.sin(q5)[None, :]; s5 = .05; u5 = np.clip((ps - s5 / 16) / (s5 / 16), 0, 1); j5 = 1 - u5**2 * (3 - 2 * u5)
print(f'(5) limit h0 -> 0 of the integral over N_(s/5): {((1 - j5) * (ps < s5 / 5)).sum() * (np.pi / 2 / n5)**2 * 16:.3f};  measure of N_(s/5) minus N_(s/8): {((ps < s5 / 5) & (ps >= s5 / 8)).sum() * (np.pi / 2 / n5)**2 * 16:.3f}')
