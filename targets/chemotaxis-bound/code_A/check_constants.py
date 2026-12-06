"""Arithmetic cross-check of the explicit constants in Theorem A and Theorem B of constructor_A.md.
All quantities are computed exactly as defined in the proofs (Sec. 5 and Sec. 7) and the claimed
inequalities are asserted on a log-grid of (gamma, T) covering gamma in [1e8, 1e40], T in [1, 1e-4 gamma^(1/2)].
Uses mpmath for the astronomically small terms. Evidence for the arithmetic only."""
import mpmath as mp

mp.mp.dps = 50
r1 = 1 / mp.sqrt(2)
L = 10  # tail parameter in Lemma 4


def drawup(beta, h, u):
    # Lemma 4: P(drawup of sqrt2 W - beta t reaches h on [0,u]) <= beta m/(e^{beta h}-1) + e^{-L}, m = beta u + 2 sqrt(uL)
    m = beta * u + 2 * mp.sqrt(u * L)
    return beta * m / mp.expm1(beta * h) + mp.e ** (-L)


def thmA(gamma, T):
    g = mp.mpf(gamma)
    T = mp.mpf(T)
    kappa = g * (1 + r1) / 2
    ell = mp.sqrt(1 + T * (g - 8) / 2)
    eps0 = 1 / g
    sig = mp.sqrt(32 * ((ell + eps0) ** 4 - 1) / ((g - 16) * (g - 8) ** 2))
    dm = 2 * ((ell + eps0) ** 2 - ell ** 2) / (g - 8)
    Delta = 4 * sig + dm
    w = mp.sqrt(8 * mp.log(32) * Delta)
    h = w / 2
    beta1 = kappa * h - mp.sqrt(2)
    beta2 = (g - 4) / 8
    betap = min(beta1, beta2)
    u0 = 2 * (1 - r1) / betap
    assert beta1 > 0 and u0 <= Delta, (gamma, T)
    umax = Delta + u0
    assert w <= r1 - mp.mpf(1) / 2, ("w too large", gamma, T, w)
    tiny = drawup(beta1, h, 2 * Delta) + mp.e ** (-betap ** 2 * u0 / 16) / 2 + drawup(beta2, 1, u0)
    PGc = 2 * mp.e ** (-w ** 2 / (4 * umax)) + tiny
    assert 2 * mp.e ** (-w ** 2 / (4 * umax)) <= mp.mpf(1) / 16 + mp.mpf(10) ** -40
    assert tiny <= mp.mpf(1e-4), tiny
    a0 = eps0 / ell
    a1 = mp.sqrt(32 / g * mp.log((ell + eps0) ** 2))
    a2 = mp.sqrt(128 * Delta)  # Doob: QV <= 8 u_max <= 16 Delta, P <= 16 Delta / a2^2 = 1/8
    assert a0 + a1 + a2 < mp.pi
    Pgen = mp.mpf(5) / 8 * (1 - PGc - mp.mpf(1) / 8)
    Agen = 4 * r1 * w * (a0 + a1 + a2)
    Prad = mp.mpf(3) / 4 * (1 - PGc)
    Arad = 4 * mp.pi * r1 * w
    cgen = Pgen / Agen * T / mp.sqrt(g)
    crad = Prad / Arad * mp.sqrt(T) / g ** mp.mpf(0.25)
    tstar = T + dm + 2 * sig + u0
    assert T <= tstar <= T * (1 + 12 / mp.sqrt(g))
    return float(cgen), float(crad), float(Delta * mp.sqrt(g) / T), float(w), float(PGc)


worst_gen, worst_rad, worst_w = 1e9, 1e9, 0
for e in [8 + 0.5 * k for k in range(65)]:
    gamma = 10 ** e
    Tmax = 1e-4 * gamma ** 0.5
    Ts = [1.0] + [10 ** (j * mp.log10(Tmax) / 12) for j in range(1, 13)]
    for T in Ts:
        if T > Tmax * (1 + 1e-12):
            continue
        cg, cr, D, w, PGc = thmA(gamma, T)
        worst_gen = min(worst_gen, cg)
        worst_rad = min(worst_rad, cr)
        worst_w = max(worst_w, w)
print("Theorem A: min over grid of ||rho||_inf T / g^(1/2) lower bound  =", worst_gen, "(claimed 2.4e-4)")
print("Theorem A: min over grid of ||rho||_inf sqrt(T)/g^(1/4) lower bound =", worst_rad, "(claimed 4.4e-3)")
print("max w over grid =", worst_w, "(must be <= r1 - 1/2 = 0.2071)")
assert worst_gen >= 2.4e-4 and worst_rad >= 4.4e-3

# Theorem B: (nu-1) h(u) >= 2.11 gamma for nu-1 in [gamma/4 - 1, gamma R^2/4 - 1], R <= 1.1, with u >= 3.125 gamma/(nu-1)
hfun = lambda u: u - 1 - mp.log(u)
worst = 1e9
for gamma in [20, 30, 50, 100, 1e3, 1e5, 1e8]:
    for frac in [k / 50 for k in range(51)]:
        n = (gamma / 4 - 1) + frac * (gamma * 1.21 / 4 - gamma / 4)
        u = 3.125 * gamma / n
        assert u >= 6
        worst = min(worst, float(n * hfun(u) / gamma))
print("Theorem B: min (nu-1) h(u) / gamma =", worst, "(claimed >= 2.11)")
assert worst >= 2.11
