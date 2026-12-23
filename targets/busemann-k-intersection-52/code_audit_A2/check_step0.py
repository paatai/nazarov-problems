# Curated by Paata Ivanisvili
"""N118 part 2, hostile audit A2: the chain behind Proposition S, n = 2 (evidence only).
f = exp(-pi |x|_K^2), |K| = pi, g = f^, computed on rays: g(r theta) = (1/2pi) int rho^2 (1 - 2 x D(x)) dphi, x = sqrt(pi) r |cos| rho, D = Dawson function.
(a) A[g(. theta)] = m_0 F_K^(theta) (Lemma B of part 1), F_K^ from the multipliers on the circle;  (b) int |g|^Q <= Q^(-n/2);
(c) Step 0:  c_1 int |g-G_K|^4 <= |S| J[G] delta,  delta = 1 - V_k(K)/V_k(B);  (d) |g|_2^2 = 2^(-n/2), |G_K|_2^2 = 2^(-n/2)(1-delta), |g-G_K|_2 against delta;
(e) bodies K = max of two ellipses that are far from each other: delta stays away from 0 although every K is star-shaped with |K| = pi."""
import numpy as np
from scipy.integrate import quad
from scipy.special import dawsn, gamma, gammaln
rng = np.random.default_rng(4); M = 1024; ph = np.arange(M) * np.pi / M; Nt = 256; r = np.exp(np.linspace(-9, 2.6, 420)); dv = np.log(r[1] / r[0]); C2 = .3333
ell = lambda a, s, t: a / np.sqrt(np.cosh(s) + np.sinh(s) * np.cos(2 * (ph - t)))


def run(rho, k):
    rho = rho / np.sqrt(np.mean(rho ** 2)); kap = (2 - k) / 2; ck = np.pi ** kap / gamma(kap); w = lambda x: (x ** (kap - 1) - x ** (k / 2 - 1)) / (x + 1); c1 = ck * C2 / 2 * quad(w, 2, 3)[0]
    g = np.empty((Nt, len(r)))
    for j in range(Nt): x = np.sqrt(np.pi) * np.outer(r, np.abs(np.cos(ph - ph[j * M // Nt])) * rho); g[j] = np.mean(rho ** 2 * (1 - 2 * x * dawsn(x)), axis=1)
    Aint = g @ r ** k * dv + r[0] ** k / k * g[:, 0]; tail = 0.                                    # int r^(k-1) g dr, plus the first piece
    J = np.arange(M // 2 + 1); mu = (-1.) ** J * np.pi ** (1 - k) * np.exp(gammaln(J + k / 2) - gammaln(J + kap)); Fh = np.fft.irfft(np.fft.rfft(rho ** (2 - k)) * mu, M)[:: M // Nt]; m0 = gamma(kap) / (2 * np.pi ** kap); AG = gamma(k / 2) / (2 * np.pi ** (k / 2))
    A = m0 * Fh; lam = (np.abs(A) / AG) ** (1 / k); delta = 1 - np.mean(lam ** 2); G = np.sign(A)[:, None] * np.exp(-np.pi * (r / np.maximum(lam, 1e-9)[:, None]) ** 2); I = lambda h: np.mean(h @ r ** 2 * dv + h[:, 0] * r[0] ** 2 / 2) * 2 * np.pi
    JG = np.pi ** kap / (2 * np.pi) * gamma(k / 2 + 1); hy = max(I(np.abs(g) ** Q) * Q for Q in (2., 2.5, 3., 4., 6., 12.)); return delta, np.abs(Aint / A - 1).max(), hy, 2 * np.pi * JG * delta / (c1 * I((g - G) ** 4)), I(g ** 2) * 2, I(G ** 2) * 2 - (1 - delta), np.sqrt(I((g - G) ** 2))


for k in (.4, .8):
    print('k = %.1f:   delta     Lemma B err   max Q int|g|^Q   (|S|J[G]delta)/(c_1 int|g-G|^4)   2|g|_2^2     2|G|^2-(1-delta)   |g-G|_2' % k)
    for nm, rho in [('ellipse 1:3', ell(1, 1.1, .4)), ('near ellipse', ell(1, 1., .4) * (1 + .05 * np.cos(4 * ph))), ('wavy', 1 + .3 * np.cos(4 * ph + 1) + .15 * np.cos(10 * ph)), ('thin spike', 1 + 1.2 * np.exp(-(np.sin(ph - 1) / .06) ** 2)), ('square', 1 / np.maximum(np.abs(np.cos(ph)), np.abs(np.sin(ph)))), ('cross s=2', np.maximum(ell(1, 2, 0), ell(1, 2, np.pi / 2))), ('cross s=3', np.maximum(ell(1, 3, 0), ell(1, 3, np.pi / 2)))]:
        d, e, hy, q, n2, n3, l2 = run(rho, k); print('   %-13s %9.6f   %.1e      %.6f        %12.4g               %.6f     %9.1e        %.4f' % (nm, d, e, hy, q, n2, n3, l2))
