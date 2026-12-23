"""Curated by Paata Ivanisvili

Paper audit 1: own numerical checks (evidence only).
 1. Lemma 4.2: K = F + (b/a) dU/db with (4.6), d = 4, 5, 7, 10: moments (4.3), marginal int K db = P(a)/a, sign; d = 3: moments of the image measure in closed form.
 2. Lemma 4.2, (4.1): (1/2) Var g(St) against A[int E[G] ds/s] for a G that is not a polynomial.
 3. Proposition 7.2 / 7.4 (c): l_m(P_K - A_K) = 0 for smooth invariant bodies near and far from the ball, m = 1, 2, 4, through Funk-Hecke multipliers: l_m(C f) / int(Lambda f) must not depend on f.
 4. Proposition 7.5: largest eigenvalue of the quadratic form in the first 40 odd j (exact multipliers), m = 1, 2, 4, 8.
"""
import numpy as np
from scipy.special import gamma, gegenbauer, eval_gegenbauer, roots_jacobi
from scipy.integrate import quad, dblquad
from math import factorial, comb

print("1. moments of K")
g, w = np.polynomial.legendre.leggauss(120); x = (1 + g) / 2; wx = w / 2; ps, wp = np.polynomial.legendre.leggauss(200)
for d in (4, 5, 7, 10):
    nu = (d - 2) / 2; c = 2 * gamma(nu + .5) / (np.sqrt(np.pi) * gamma(nu)); rho = lambda u: c * np.clip(1 - u * u, 0, None) ** (nu - 1)
    a = np.sin(np.pi / 2 * x); wa = wx * np.pi / 2 * np.cos(np.pi / 2 * x); A, B = np.meshgrid(a, a, indexing="ij")
    psi = np.pi / 2 * (1 + ps); F = sum(wi / 2 * rho(A * B + np.sqrt((1 - A * A) * (1 - B * B)) * np.cos(q)) for q, wi in zip(psi, wp))
    ph = np.pi / 4 * (1 + ps); cc = np.sqrt((1 - A * A) * (1 - B * B)); dU = np.sqrt((1 - A * A) / (1 - B * B)) / np.pi * sum(wi * np.pi / 4 * (rho(A * B - cc * np.cos(q)) - rho(A * B + cc * np.cos(q))) * np.cos(q) for q, wi in zip(ph, wp))
    K = F + B / A * dU; mu = lambda s: gamma((s + 1) / 2) * gamma(nu + .5) / (gamma(.5) * gamma(s / 2 + nu + .5)); W2 = np.outer(wa, wa)
    err = max(abs(np.sum(W2 * K * A ** i * B ** j) - (mu(i) * mu(j) / mu(i + j) - mu(i)) / i) for i in (1, 2, 3, 5) for j in (0, 1, 2, 4))
    P = np.array([quad(rho, 0, t)[0] for t in a[::15]]); print(f"   d={d}: max error of (4.3) {err:.1e}, marginal {np.abs((K @ wa)[::15] - P / a[::15]).max():.1e}, min K {K.min():.1e}, min dU {dU.min():.1e}")
    if d in (5, 7):
        G = lambda z: np.where(z > .2, np.exp(-1 / np.clip((z - .2) * 6, 1e-9, None)) * (1 + np.sin(5 * z)), 0.0)
        gg, gw = np.polynomial.legendre.leggauss(400)
        def gfun(z): z = np.atleast_1d(z); t = z[:, None] * (1 + gg) / 2; return (G(t) / t) @ gw * z / 2
        tn = np.sin(np.pi / 4 * (1 + gg)); tw = gw * np.pi / 4 * np.cos(np.pi / 4 * (1 + gg)) * rho(tn); S = .85; v = gfun(S * tn); lhs = .5 * (tw @ v ** 2 - (tw @ v) ** 2)
        E = lambda s: np.sum(W2 * K * G(s * A) * (G(np.array(s)) - G(s * B)))
        sg = S * (1 + gg[::1]) / 2; Es = np.array([E(s) for s in sg]); inner = lambda z: np.interp(0, [0], [0])
        cum = lambda z: np.sum(np.where(sg < z, 0, 0))
        # A[int_0^. E ds/s](S) = int_0^S E(s) P(t >= s/S) ds/s
        T = np.array([quad(rho, s / S, 1)[0] for s in sg]); rhs = np.sum(gw * S / 2 * Es / sg * T); print(f"      (4.1) for a smooth G that is not a polynomial: {lhs:.8f} = {rhs:.8f}")

print("3. l_m(C f)/int Lambda f for f = even harmonics Q_j(F), j = 0, 2, 4, 6")
for m in (1, 2, 4, 8):
    n = 3 * m + 1; N = n + 1; th, tw = np.polynomial.legendre.leggauss(200); th = np.pi / 6 * (1 + th); tw = tw * np.pi / 6; dens = np.sin(3 * th) ** m; Lam = np.sqrt(2) * np.cos(th - np.pi / 6); r = []
    for j in (0, 2, 4, 6):
        Q = eval_gegenbauer(j, m / 2, np.cos(3 * th)) / eval_gegenbauer(j, m / 2, 1.0); I = np.sum(tw * dens * Lam * Q) / np.sum(tw * dens)
        k = 3 * j; lamN = (N - 2) / 2                                  # Funk-Hecke: mean over v of |<u,v>| Y(v) = c_k Y(u)
        c_k = quad(lambda t: abs(t) * eval_gegenbauer(k, lamN, t) / eval_gegenbauer(k, lamN, 1.0) * (1 - t * t) ** ((N - 3) / 2), 0, 1, epsabs=1e-13, epsrel=1e-13, limit=200)[0] / quad(lambda t: (1 - t * t) ** ((N - 3) / 2), 0, 1)[0]
        co = np.array(gegenbauer(j, m / 2).coeffs, dtype=float)[::-1] / eval_gegenbauer(j, m / 2, 1.0) if j else np.array([1.0])
        if m == 1: l = co[0] - sum(co[i] / (i - 1) for i in range(2, len(co), 2))
        else:
            ser = [0.0] * (m + 1); b = 1.0
            for i in range(0, m // 2 + 1): ser[2 * i] = b; b *= -((m - 1) / 2 - i) / (i + 1)
            l = sum(ser[m - i] * co[i] for i in range(0, min(m, len(co) - 1) + 1)) / ser[m]
        r.append(c_k * l / I)
    print(f"   m={m}: {np.array(r)}")

print("4. largest eigenvalue of E[m^2] - l_m(m^2) relative to (1/n) E|grad|^2")
for m in (1, 2, 4, 8):
    n = 3 * m + 1; js = list(range(1, 80, 2)) if m == 1 else list(range(1, 60, 2)); M = 3 * m; lam = M / 2
    def dP(k, L): return 2 * L * eval_gegenbauer(k - 1, L + 1, 0.0) / eval_gegenbauer(k, L, 1.0)
    beta = np.array([dP(3 * j, lam) for j in js]); Nj = np.array([(2 * j + m) * factorial(j + m - 1) / (factorial(j) * factorial(m)) for j in js]); e = 9 * np.array(js) * (np.array(js) + m) / (n * Nj)
    if m == 1:
        xs, ws = np.polynomial.legendre.leggauss(400); xs = (1 + xs) / 2; ws = ws / 2; QQ = np.array([eval_gegenbauer(j, .5, xs) for j in js]); B = (QQ * ws * (1 + 1 / xs ** 2)) @ QQ.T
    else:
        def co(j):
            q = np.zeros(m + 1); q[1] = m * eval_gegenbauer(j - 1, m / 2 + 1, 0.0) / eval_gegenbauer(j, m / 2, 1.0)
            for i in range(1, m - 1, 2): q[i + 2] = -(j - i) * (j + i + m) / ((i + 1) * (i + 2)) * q[i]
            return q
        C = np.array([co(j) for j in js]); ser = np.zeros(m + 1); b = 1.0
        for i in range(0, m // 2 + 1): ser[2 * i] = b; b *= -((m - 1) / 2 - i) / (i + 1)
        H = np.zeros((m + 1, m + 1))
        for a1 in range(1, m, 2):
            for a2 in range(1, m, 2):
                if a1 + a2 <= m: H[a1, a2] = ser[m - a1 - a2] / ser[m]
        B = np.diag(1 / Nj) - C @ H @ C.T
    q = beta / np.sqrt(e); print(f"   m={m}: {np.linalg.eigvalsh(q[:, None] * B * q[None])[-1]:.4f}  (paper: {dict([(1,.78),(2,.47),(4,.41),(8,.38)])[m]})")
