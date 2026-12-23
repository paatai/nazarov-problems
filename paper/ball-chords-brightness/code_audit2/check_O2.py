"""Curated by Paata Ivanisvili
Second reading of the note code_audit1/extension_d20.md (Theorem 1.2 for 7 <= d <= 20): independent tests in ball arithmetic (Arb) and floating point.
1. gamma_n (recursion) and the bound of lambda_n against high precision quadrature.
2. The integral G(pi/2) = h(eta zeta)/(2 zeta), and the comparison: the exact radial solution (ODE) never exceeds the supersolution.
3. (E5) and (5.5) by direct evaluation on small balls (no monotonicity is used), Case 2 at the end points.
4. Direct minimisation of the right side of (4.1) for n = 6,...,19 (floating point; Lemmas 5.1 and 5.2 are not used)."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np, mpmath as mp
from flint import arb, ctx
from scipy.integrate import solve_ivp, quad
ctx.prec = 80; ok = True
def say(c, *t):
    global ok; ok &= bool(c); print("ok   " if c else "FAILS", *t, flush=True)
L2 = arb(2).log(); Ig = {2: L2, 3: arb(1) / 2}; B = {2: arb(1), 3: arb.pi() / 4}
for j in range(4, 25): Ig[j] = ((j - 3) * Ig[j - 2] + arb(1) / (j - 2)) / (j - 1); B[j] = arb(j - 2) / (j - 1) * B[j - 2]
gam = {n: n * Ig[n] for n in Ig}
# 1.  exact lambda_n: W_n = int V_n^2/sin^(n-1); rigorous upper bound by a Riemann sum in balls, compared with quadrature
def lam_up(n, N=4000):
    V = arb(0); S = arb(0); h = arb.pi() / (2 * N)
    for i in range(1, N + 1):
        s = (h * i).sin() ** (n - 1); V = V + h * s; S = S + h * V * V / s
    return n * S / B[n]
mp.mp.dps = 20; LAM = {}
for n in range(6, 20):
    v = lambda t: quad(lambda s: np.sin(s) ** (n - 1), 0, t, epsabs=1e-15, epsrel=1e-13)[0]
    g = n * quad(lambda t: v(t) / np.sin(t) ** (n - 1), 1e-3, np.pi / 2, epsabs=1e-12)[0]; l = n / float(B[n]) * quad(lambda t: v(t) ** 2 / np.sin(t) ** (n - 1), 1e-3, np.pi / 2, epsabs=1e-12)[0]
    LAM[n] = lam_up(n); good = abs(g - float(gam[n])) < 1e-5 and l < float(LAM[n]) < l + 2.5e-3
    if n in (6, 12, 19) or not good: say(good, "n=%d gamma %.6f (quadrature %.6f), lambda <= %.6f (quadrature %.6f)" % (n, float(gam[n]), g, float(LAM[n]), l))
    ok &= good
# 2.
def ent(p, lib): r = lib.sqrt(1 - 4 * p); a, b = (1 + r) / 2, 2 * p / (1 + r); return -a * lib.log(a) - b * lib.log(b)
rng = np.random.default_rng(5); w1 = 0; w2 = 9
for _ in range(60):
    n = int(rng.integers(6, 20)); eta = rng.uniform(.02, .98) * n / (n + 1); z = 1 - eta - eta / n; c = n * z
    J = quad(lambda s: (np.sqrt(np.tan(s) ** 2 + 4 * eta * z) - np.tan(s)) / (2 * z), 0, np.pi / 2, epsabs=1e-12)[0]; U1 = ent(eta * z, np) / (2 * z); w1 = max(w1, abs(J - U1))
    f = lambda t, y: [n * c * eta - y[0] ** 2 - (n - 1) / np.tan(t) * y[0], y[0]]; s = solve_ivp(f, [1e-4, np.pi / 2], [c * eta * 1e-4, 0], rtol=1e-9, atol=1e-11); w2 = min(w2, U1 - s.y[1, -1] / c)
say(w1 < 1e-8 and w2 > 0, "integral of g against the entropy formula: %.1e;  smallest (supersolution - exact radial solution) at the centre: %.4f" % (w1, w2))
# 3.
KK = {}
class A:
    sqrt = staticmethod(lambda x: x.sqrt()); log = staticmethod(lambda x: x.log())
def D0(n, e):
    u = gam[n] * e; z = 1 - e - e / n
    if z > arb(1) / 1000:
        v = ent(e * z, A) / (2 * z)
        if v.is_finite(): u = u.min(v)
    return (-n * u).exp()
def E5(n, e): return (D0(n, e) * ((1 - e) ** (-n) - 1 - n * e) / (e * e)).log() - ((2 - (-n * LAM[n] * e).exp()).log() / e).log()
def C5(n, e):
    d = D0(n, e); k = d / (2 - d); s = e * (1 + k) / (1 - e); M = sum(((1 + s) ** j for j in range(1, n + 1)), arb(0)); return (M * (M - n) * k).log() - 2 * (1 + arb(1) / n).log()
def cover(f, n, x, y):
    stack = [(x, y)]; cnt = 0; mn = 9.
    while stack:
        a, b = stack.pop(); e = arb((a + b) / 2, (b - a) / 2 * 1.0000001); v = f(n, e)
        if v > 0: cnt += 1; mn = min(mn, float(v.mid()))
        elif b - a < 1e-9: return False, a, cnt
        else: m = (a + b) / 2; stack += [(a, m), (m, b)]
    return True, mn, cnt
for n in range(6, 20):
    top = n / (n + 1) * (1 + 1e-13); e0 = float(((arb(n + 1) / 2).log() / (n * gam[n])).lower()) * (1 - 1e-12); a = cover(E5, n, e0, min(top, .995)); b = cover(C5, n, float((L2 / (n * gam[n])).lower()) * (1 - 1e-12), min(top, .995))
    fn = lambda Q: (Q - 1 - n) * (-gam[n] * (n - 1 + Q / arb(n + 1) ** (n + 1))).exp(); be = {0: arb(1), 1: arb(2)}
    for j in range(2, n + 1): be[j] = be[j - 2] * 2 * arb.pi() / j
    c = False; KK[n] = 99.
    for K in np.arange(3, 11, .1):
        Q1 = arb(float(K)) * arb(n + 1) ** (n + 1)
        if not (fn(Q1) > 2.05 and fn(arb(n + 1) ** n) > 2.05): continue
        t = (arb('2.05') / (Q1 - 1 - n)).root(n) if hasattr(arb, 'root') else ((arb('2.05') / (Q1 - 1 - n)).log() / n).exp()
        c1 = any((1 - arb(y) ** 2) ** (arb(n) / 2) * (2 - (t / arb(y)) ** n) > 1 + be[n - 1] / be[n] * ((arb(n - 1) / n) * L2).exp() * t for y in np.arange(.04, .3, .01).tolist())
        if c1: c = True; KK[n] = min(KK[n], float(K))
    say(a[0] and b[0] and c, "n=%2d (E5) %s, min log quotient about %.4f, %d balls; (5.5) %s %.3f, %d balls; Case 2 %s" % (n, a[0], a[1], a[2], b[0], b[1], b[2], c))
# 4.
def Phi(a, x, n, q):
    b = 2 - a; k = a / b; t = 1 + k * k * x; AA = a - b * np.expm1(-n / 2 * np.log1p(k * k * x))   # = 2-b t^(-n/2) without cancellation
    W = 1 + (1 + n) / n * k * x - .5 * q * a * (1 + (n + 1) / n * x)
    return np.where(W > 0, q ** -n * AA + b ** (n + 1) * t ** ((n + 2) / 2) / (2 * np.where(W > 0, W, 1)) ** n, np.inf)
for n in range(6, 20):
    w = (9.,); G = float(gam[n]); lm = float(LAM[n])
    for eta in np.r_[np.linspace(.004, n / (n + 1), 220), 1 - np.exp(-np.linspace(np.log(n + 1.) * n, np.log(n + 1.) * n + 25, 60) / n)]:
        q = 1 - eta; Q = q ** -n; small = (n + 1) * q >= 1; z = 1 - eta - eta / n
        F = min(G * eta, ent(eta * z, np) / (2 * z)) if small and z > 1e-3 else (G * eta if small else G / n * (n - 1 + Q / (n + 1.) ** (n + 1)))
        r0 = np.exp(-F) if small else max(np.exp(-F), (2.05 / (KK[n] * (n + 1.) ** (n + 1))) ** (1 / n) if Q > KK[n] * (n + 1.) ** (n + 1) else 0); up = 2 + eta * np.log(2 - np.exp(-n * lm * eta)) if small else 4.
        lo, hi, sl, sh = n * np.log(r0), 0., 0., 1.; best = np.inf
        for it in range(6):
            a = np.exp(np.linspace(lo, hi, 101))[:, None]; s_ = np.linspace(sl, sh, 101)[None, :]; X = np.maximum(a ** (2 / n) / r0 ** 2 - 1, 0); V = Phi(a, s_ * X, n, q); i, j = np.unravel_index(np.argmin(V), V.shape); best = min(best, V[i, j])
            da, ds = (hi - lo) / 25, (sh - sl) / 25; ac, sc = np.log(a[i, 0]), s_[0, j]; lo, hi, sl, sh = max(n * np.log(r0), ac - da), min(0., ac + da), max(0., sc - ds), min(1., sc + ds)
        w = min(w, ((best - up) / (up - 2), eta))
    say(w[0] > 0, "n=%2d direct minimisation: (min of (4.1) - upper bound)/(upper bound - 2) >= %.4f, at eta = %.3f" % (n, *w))
print("ALL OK" if ok else "SOMETHING FAILS")
