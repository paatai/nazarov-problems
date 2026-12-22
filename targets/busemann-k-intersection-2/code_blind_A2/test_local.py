# Curated by Paata Ivanisvili
"""N118 part 2, blind reconstruction A2: numerical tests (evidence only).
Zonal even functions on S^(n-1), Gauss-Jacobi nodes in t = <x,e>; Lambda = T_k/T_k1 has the multipliers l_j = (-1)^j prod_{i<j} (2i+k)/(2i+n-k) on H_2j.
1  second variation: (q-1) l_1^2 = p-1, and -log R(1+eps Y_4)/eps^2 against the formula
2  tall narrow perturbations (small in L^p, large in L^infty) and smooth ones: R(f) and -log R / |phi|_p^2 after the normalization of the proof (phi orthogonal to H_0 and H_2)
3  bodies: V_k(K)/V_k(B_K) and d(K) for K = ball with a thin spike or a dent; ellipsoids
4  C3: |K1 triangle B| against L_K/L_B"""
import numpy as np
from scipy.special import eval_gegenbauer, roots_gegenbauer
from scipy.optimize import minimize, brentq
rng = np.random.default_rng(1182)


class Z:
    def __init__(s, n, k, M=1600, J=500):
        s.n, s.k, s.p, s.q = n, k, n / (n - k), n / k; a = (n - 2) / 2; s.t, w = roots_gegenbauer(M, a); s.w = w / w.sum(); P = [np.ones(M)]
        C = np.array([eval_gegenbauer(2 * j, a, s.t) / eval_gegenbauer(2 * j, a, 1.) for j in range(J)]); s.P = C; s.nn = C ** 2 @ s.w
        i = np.arange(J - 1); s.l = np.concatenate([[1], np.cumprod(-(2 * i + k) / (2 * i + n - k))])
    def Lam(s, f): return (s.l * ((s.P * f) @ s.w) / s.nn) @ s.P
    def norm(s, f, r): return (s.w @ np.abs(f) ** r) ** (1 / r)
    def R(s, f): return s.norm(s.Lam(f), s.q) / s.norm(f, s.p)
    def ell(s, c): return (1 - s.t ** 2 + c * s.t ** 2) ** (-(s.n - s.k) / 2)                 # f_E, E = {|x'|^2 + c x_n^2 <= 1}


print('1. second variation')
for n, k in ((3, 1.), (3, .4), (5, 2.), (5, 1.3), (8, 3.), (12, 5.5)):
    z = Z(n, k, 400, 60); Y = z.P[2]; e = 1e-3; L2 = z.w @ Y ** 2; print('   n=%d k=%.1f: (q-1) l_1^2/(p-1) = %.12f;  -log R/eps^2 = %.6f, formula %.6f' % (n, k, (z.q - 1) * z.l[1] ** 2 / (z.p - 1), -(np.log(z.R(1 + e * Y)) + np.log(z.R(1 - e * Y))) / 2 / e ** 2, .5 * ((z.p - 1) - (z.q - 1) * z.l[2] ** 2) * L2))
print('2. normalized perturbations: f = a f_E (1 + phi), phi orthogonal to H_0 and H_2 (zonal case: one parameter of E)')
for n, k in ((3, 1.), (3, .4), (5, 2.), (5, 1.3), (6, 2.5)):
    z = Z(n, k); lo = lm = 9; mx = err = 0; cnt = 0; big = 0
    for _ in range(1200):
        typ = rng.integers(3); f = np.ones_like(z.t)
        if typ == 0: f = f + 10 ** rng.uniform(-2, -.3) * rng.normal(size=5) @ z.P[1:6]
        else:
            c0 = rng.uniform(0, 1); wd = 10 ** rng.uniform(-2, -.7); h = 10 ** rng.uniform(-1, 1.3) * rng.choice([-1, 1]); f = f + h * np.exp(-((np.abs(z.t) - c0) / wd) ** 2)
        # normalization: the function g(t) -> f^B for B = diag(1,..,1,s): evaluate the H_2 moment by the change of variables of the proof
        def mom(s):
            A = np.sqrt((1 - z.t ** 2) + (z.t / s) ** 2); return z.w @ (f * A ** -k * (n * (z.t / s / A) ** 2 - 1)) / (n - 1)
        s = np.geomspace(.3, 3, 41); m = np.array([mom(x) for x in s]); i = np.nonzero(m[:-1] * m[1:] < 0)[0]
        if len(i) == 0: continue
        i = i[np.argmin(np.abs(np.log(s[i])))]; s0 = brentq(mom, s[i], s[i + 1]); A = np.sqrt(1 - z.t ** 2 + (z.t / s0) ** 2); al = z.w @ (f * A ** -k) / s0       # B = diag(1,..,1,s0), A = |B^-1 x|, al = mean of f^B
        ph = f / al * A ** (n - k) - 1; J_ = z.w * A ** -n / s0; np_ = (J_ @ np.abs(ph) ** z.p) ** (1 / z.p); mn = J_ @ np.minimum(ph ** 2, np.abs(ph) ** z.p); err = max(err, abs(J_ @ ph), abs(J_ @ (ph * (n * (z.t / s0 / A) ** 2 - 1))))       # phi = f^B/al - 1 in the variable x of the original sphere; J_ = pushforward of sigma
        if np_ > .35: continue
        r = z.R(f); cnt += 1; mx = max(mx, r); lo = min(lo, -np.log(r) / np_ ** 2); lm = min(lm, -np.log(r) / mn); big = max(big, np.abs(ph).max())
    print('   n=%d k=%.1f: %d functions with |phi|_p < .35 (|phi|_inf up to %.1f): max R = %.8f, min -log R/|phi|_p^2 = %.4f, min -log R/int min(phi^2,|phi|^p) = %.4f; H_4 value of the first quotient for eps -> 0: %.4f; moment error %.0e' % (n, k, cnt, big, mx, lo, lm, .5 * ((z.p - 1) - (z.q - 1) * z.l[2] ** 2) * (z.w @ z.P[2] ** 2) / z.norm(z.P[2], z.p) ** 2, err))
print('3. bodies: V_k(K)/V_k(B_K) = R(f_K)^q')
for n, k in ((3, 1.), (5, 2.)):
    z = Z(n, k)
    for name, rho in (('spike', 1 + 1.5 * np.exp(-((1 - np.abs(z.t)) / .02) ** 2)), ('equatorial fin', 1 + .8 * np.exp(-(z.t / .03) ** 2)), ('dent', 1 - .9 * np.exp(-((np.abs(z.t) - .5) / .03) ** 2)), ('ellipsoid 1:2', (1 - z.t ** 2 + z.t ** 2 / 4) ** -.5)):
        F = lambda v: z.w @ np.abs(rho ** n - np.exp(v[0]) * (1 - z.t ** 2 + np.exp(v[1]) * z.t ** 2) ** (-n / 2)) / (z.w @ rho ** n)
        v0 = min(((a, c) for a in np.linspace(-.6, .6, 25) for c in np.linspace(-1.6, 1.6, 33)), key=F); d = minimize(F, v0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-13, maxiter=2000)).fun; print('   n=%d k=%g %-15s d(K) = %.5f, V_k(K)/V_k(B_K) = %.8f' % (n, k, name, d, z.R(rho ** (n - k)) ** z.q))
print('4. C3: bodies with M_K = c I: |K tri B_K|/|K| <= 2 sqrt(n^2/(n+2) ((L_K/L_B)^2 - 1))')
for n in (3, 5):
    z = Z(n, 1., 400, 30); worst = 0
    for _ in range(4000):
        r = np.maximum(1 + 10 ** rng.uniform(-3, 0) * rng.normal(size=4) @ z.P[1:5], .05)
        m2 = lambda s: z.w @ ((r ** (n + 2) * 1.) * (z.t ** 2 * s ** 2 * (n - 1) - (1 - z.t ** 2)))     # K1 = diag(1,..,1,s) K has M = c I
        s = brentq(m2, 1e-3, 1e3); v = z.w @ r ** n * s; I2 = n / (n + 2) * z.w @ (r ** (n + 2) * (1 - z.t ** 2 + s ** 2 * z.t ** 2)) * s                # volumes in units of omega_n
        q = I2 / v ** (1 + 2 / n) / (n / (n + 2)); A = np.sqrt(1 - z.t ** 2 + (z.t / s) ** 2); R0 = v ** (1 / n); sd = z.w @ (np.abs(r ** n - (R0 / np.sqrt(1 - z.t ** 2 + s ** 2 * z.t ** 2)) ** n)) * s / v
        if q > 1 + 1e-12: worst = max(worst, sd / (2 * np.sqrt(n ** 2 / (n + 2) * (q - 1))))
    print('   n=%d: largest quotient %.4f (must be <= 1)' % (n, worst))
print('5. n=2, arbitrary even functions on the circle (not zonal): dist(f) bounded from above by minimization over a f_E (3 parameters), so the quotient is a lower bound for -log R/dist^2')
N = 4096; th = np.arange(N) * np.pi / N; n = 2
for k in (.3, .5, .8):
    p, q = 2 / (2 - k), 2 / k; j = np.arange(N // 2 + 1); l = np.concatenate([[1], np.cumprod(-(2 * j[:-1] + k) / (2 * j[:-1] + 2 - k))]); Lam = lambda f: np.fft.irfft(np.fft.rfft(f) * l, N); nm = lambda f, r: np.mean(np.abs(f) ** r) ** (1 / r); lo = 9; mx = 0; big = 0; cnt = 0
    for _ in range(500):
        b = rng.normal(size=2); b *= rng.uniform(0, .6) / np.hypot(*b); E0 = (1 + b[0] * np.cos(2 * th) + b[1] * np.sin(2 * th)) ** (-(2 - k) / 2); h = np.zeros(N)
        if rng.integers(2): h = 10 ** rng.uniform(-2, -.5) * sum(rng.normal() * np.cos(2 * m * th) + rng.normal() * np.sin(2 * m * th) for m in range(1, 7))
        for _ in range(rng.integers(0, 4)): h = h + 10 ** rng.uniform(-1, 1.2) * rng.choice([-1, 1]) * np.exp(-(np.sin(th - rng.uniform(0, np.pi)) / 10 ** rng.uniform(-2, -1)) ** 2)
        f = E0 * (1 + h); F = lambda v: nm(f - v[0] * np.maximum(1 + v[1] * np.cos(2 * th) + v[2] * np.sin(2 * th), 1e-3) ** (-(2 - k) / 2), p) / nm(f, p)
        d = minimize(F, (1, b[0], b[1]), method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-12, maxiter=1500)).fun
        if d > .3 or d < 1e-4: continue
        r = nm(Lam(f), q) / nm(f, p); cnt += 1; mx = max(mx, r); lo = min(lo, -np.log(r) / d ** 2); big = max(big, np.abs(h).max())
    print('   k=%.1f: %d functions with dist < .3 (|h|_inf up to %.1f): max R = %.8f, min -log R/dist^2 >= %.4f; R of an ellipse function: %.12f' % (k, cnt, big, mx, lo, nm(Lam(E0), q) / nm(E0, p)))
