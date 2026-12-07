"""Hostile audit B: independent check of Cor. 5.4 at Counterexample 2 (audit_hostile.md) and of the gamma-mixture value.

m = 1 (kappa = -1), V(x) = max(1 - x, 1 + x/100) on K = (lo, 10), b = 1/100, delta = 1/100.
All x-integrals of V^{-2} are rational, so G, mu(J), the cap int_J (p - p(b))_+ and phi_kappa(G) are EXACT rationals
(Python fractions).  The gamma mixture value (c = 0) needs one s-integral: mpmath tanh-sinh at 50 digits, two
independent formulas (closed-form x-integrals vs. a nested 2-D quadrature) for cross-checking.
Run for lo = -infinity (the hostile's Counterexample 2) and lo = -1000 (the truncation used in code_B).
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 50
a = Fr(1, 100)
b = Fr(1, 100)
delta = Fr(1, 100)
hi = Fr(10)


def exact(lo):
    # int_lo^0 (1-x)^{-2} dx = 1 - 1/(1-lo);  int_u^v (1+a x)^{-2} dx = (1/a)(1/(1+a u) - 1/(1+a v))
    left = Fr(1) if lo is None else 1 - 1 / (1 - lo)
    right = lambda u, v: (1 / (1 + a * u) - 1 / (1 + a * v)) / a
    Z = left + right(0, hi)
    G = right(b, hi) / Z
    muJ = 1 - G
    Vb = 1 + a * b
    pb_un = 1 / Vb ** 2                     # unnormalized p(b)
    x0 = 1 - Vb                             # left point with V(x0) = V(b): 1 - x0 = Vb
    cap_un = (1 - 1 / (1 - x0)) + right(0, b) - (b - x0) * pb_un   # int_{x0}^{b} (V^{-2} - V(b)^{-2}) dx
    cap = cap_un / Z
    phi = 1 / (delta / G + 1 - delta)       # phi_kappa(G) for kappa = -1
    val_env = 1 - delta * muJ - (1 - delta) * cap
    return dict(Z=Z, G=G, muJ=muJ, cap=cap, phi=phi, val_env=val_env, margin=val_env - phi,
                margin_nocap=1 - delta * muJ - phi)


def gamma_value(lo):
    """val(c=0) = (1/Z) int_0^inf s Z(s)^{1-delta} T(s)^delta ds  (m = 1, W(ds) = s Z(s) ds / Z_mu)."""
    A, B, D, H = mp.mpf(1) / 100, mp.mpf(1) / 100, mp.mpf(1) / 100, mp.mpf(10)
    L = None if lo is None else mp.mpf(lo)
    Zmu = (1 if L is None else 1 - 1 / (1 - L)) + (1 / (1 + A * 0) - 1 / (1 + A * H)) / A
    Gmu = (1 / (1 + A * B) - 1 / (1 + A * H)) / A / Zmu

    def Zs(s):
        leftp = mp.exp(-s) / s if L is None else mp.exp(-s) * (-mp.expm1(s * L)) / s
        return leftp + mp.exp(-s) * (-mp.expm1(-s * A * H)) / (s * A)

    def Ts(s):
        return mp.exp(-s * (1 + A * B)) * (-mp.expm1(-s * A * (H - B))) / (s * A)

    cuts = [0, mp.mpf('1e-6'), mp.mpf('1e-3'), mp.mpf('0.1'), 1, 10, 100, mp.inf]
    mass = mp.quad(lambda s: s * Zs(s) / Zmu, cuts)
    Gchk = mp.quad(lambda s: s * Ts(s) / Zmu, cuts)
    val = mp.quad(lambda s: s * Zs(s) ** (1 - D) * Ts(s) ** D / Zmu, cuts)
    target = 1 / (D / Gmu + 1 - D)
    return dict(val=val, target=target, margin=val - target, mass_err=mass - 1, G=Gmu, Gchk_err=Gchk - Gmu)


def gamma_value_2d(lo):
    """Independent check: x-integrals by quadrature too (only for lo = -1000, finite domain)."""
    mp.mp.dps = 25
    A, B, D, H, L = mp.mpf(1) / 100, mp.mpf(1) / 100, mp.mpf(1) / 100, mp.mpf(10), mp.mpf(lo)
    V = lambda x: 1 - x if x <= 0 else 1 + A * x
    Zmu = mp.quad(lambda x: V(x) ** -2, [L, -100, -10, -1, 0, B, H])
    Gmu = mp.quad(lambda x: V(x) ** -2, [B, H]) / Zmu

    def Zs(s):
        return mp.quad(lambda x: mp.exp(-s * V(x)), [L, -100, -10, -1, 0, B, H])

    def Ts(s):
        return mp.quad(lambda x: mp.exp(-s * V(x)), [B, 1, H])

    val = mp.quad(lambda s: s * Zs(s) ** (1 - D) * Ts(s) ** D / Zmu, [0, mp.mpf('1e-3'), mp.mpf('0.1'), 1, 10, 60])
    target = 1 / (D / Gmu + 1 - D)
    mp.mp.dps = 50
    return val, target


if __name__ == "__main__":
    for lo in (None, Fr(-1000)):
        r = exact(lo)
        name = "(-inf,10)" if lo is None else "(-1000,10)"
        print(f"K = {name}: exact rationals")
        for k in ("Z", "G", "muJ", "cap", "phi", "val_env", "margin", "margin_nocap"):
            print(f"   {k:12s} = {mp.nstr(mp.mpf(r[k].numerator) / r[k].denominator, 25)}")
        g = gamma_value(None if lo is None else -1000)
        print(f"   gamma mixture (c=0): val = {mp.nstr(g['val'], 20)}  target = {mp.nstr(g['target'], 20)}  "
              f"val-target = {mp.nstr(g['margin'], 8)}  (W mass err {mp.nstr(g['mass_err'], 3)}, "
              f"G err {mp.nstr(g['Gchk_err'], 3)})")
    v2, t2 = gamma_value_2d(-1000)
    print(f"2-D cross-check on (-1000,10): val = {mp.nstr(v2, 15)} target = {mp.nstr(t2, 15)} diff = {mp.nstr(v2 - t2, 6)}")
