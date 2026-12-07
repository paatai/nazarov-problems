"""Hostile audit B: independent re-computation of the Conjecture H scan (constructor_B §5.3, evidence (ii)).

Family: m = 1 (kappa = -1), V(x) = max(1 - eps x, 1 + a x) on K = (lo, hi), lo = -1000, mu ∝ V^{-2}, gap J = (lo, b), b > 0.
Level splitting value (Prop. 5.3), with C = c * Z_mu the level for the unnormalized density V^{-2}:
   val(c) = [ (1-delta) int_J min(V^-2, C) + int_[b,hi) min(V^-2, C) + int_0^inf s Z_C(s)^{1-delta} T_C(s)^delta ds ] / Z_mu,
   Z_C(s) = int_{V < v_C} e^{-s V_C},  T_C(s) = int_{[b,hi), V < v_C} e^{-s V_C},  V_C = (V^-2 - C)^{-1/2},  v_C = C^{-1/2}.
Endpoints: c = 0 (gamma mixture; x-integrals closed form, s by tanh-sinh), c = p(b) (closed form, Prop. 5.3).
Interior c (only where needed): substitution v = V(x) on each affine piece, nested tanh-sinh quadrature (mpmath).
Method differs from code_B/hybrid.py (Gauss-Legendre in x on a graded mesh, trapezoid in log s).  Evidence only.
"""
import sys
import itertools
import mpmath as mp

mp.mp.dps = 20
LO = mp.mpf(-1000)


def setup(eps, a, b, hi):
    eps, a, b, hi = map(mp.mpf, (eps, a, b, hi))
    VL, VH = 1 - eps * LO, 1 + a * hi
    Zmu = (1 - 1 / VL) / eps + (1 - 1 / VH) / a
    Gun = (1 / (1 + a * b) - 1 / VH) / a
    return eps, a, b, hi, VL, VH, Zmu, Gun / Zmu


def target(G, delta):
    return 1 / (delta / G + 1 - delta)


def val_c0(eps, a, b, hi, delta):
    eps, a, b, hi, VL, VH, Zmu, G = setup(eps, a, b, hi)
    delta = mp.mpf(delta)

    def lZ(s):
        z = mp.exp(-s) * (-mp.expm1(-s * (VL - 1))) / (s * eps) + mp.exp(-s) * (-mp.expm1(-s * (VH - 1))) / (s * a)
        return mp.log(z)

    def lT(s):
        Vb = 1 + a * b
        return mp.log(mp.exp(-s * Vb) * (-mp.expm1(-s * (VH - Vb))) / (s * a))

    f = lambda s: s * mp.exp((1 - delta) * lZ(s) + delta * lT(s))
    cuts = [0, mp.mpf('1e-6'), mp.mpf('1e-4'), mp.mpf('1e-2'), mp.mpf('0.1'), 1, 10, 100, 1000]
    v = mp.quad(f, cuts) / Zmu
    return v, target(G, delta), G


def val_env(eps, a, b, hi, delta):
    eps, a, b, hi, VL, VH, Zmu, G = setup(eps, a, b, hi)
    delta = mp.mpf(delta)
    Vb = 1 + a * b
    x0 = max(-(Vb - 1) / eps, LO)   # V(x0) = V(b) on the left branch
    # int_{x0}^0 (1-eps x)^-2 dx = (1/eps)(1 - 1/(1 - eps x0)); int_0^b (1+a x)^-2 dx = (1/a)(1 - 1/Vb)
    capun = (1 - 1 / (1 - eps * x0)) / eps + (1 - 1 / Vb) / a - (b - x0) / Vb ** 2
    muJ = 1 - G
    return 1 - delta * muJ - (1 - delta) * capun / Zmu, target(G, delta), G


def val_c(eps, a, b, hi, delta, frac):
    """general level c = frac * p(b) (0 < frac <= 1), nested quadrature."""
    eps, a, b, hi, VL, VH, Zmu, G = setup(eps, a, b, hi)
    delta, frac = mp.mpf(delta), mp.mpf(frac)
    Vb = 1 + a * b
    C = frac / Vb ** 2            # level for the unnormalized density V^-2 (p(b) = Vb^-2 / Zmu)
    vC = 1 / mp.sqrt(C)
    uL, uR = min(vC, VL), min(vC, VH)

    def ephi(s, v):  # e^{-s V_C} as a function of v = V(x); 0 at and beyond the level set boundary v = v_C
        d = v ** -2 - C
        if d <= 0:
            return mp.mpf(0)
        return mp.exp(-s / mp.sqrt(d))

    # min(V^-2, C) integrals: on a branch with V running over [1, U], dx = dv / slope
    def int_min(v1, v2, slope):  # int over v in [v1, v2] of min(v^-2, C) dv / slope
        if v2 <= v1:
            return mp.mpf(0)
        w = min(max(vC, v1), v2)           # below w: v^-2 >= C -> min = C; above: v^-2
        return (C * (w - v1) + (1 / w - 1 / v2)) / slope

    left_min = int_min(1, VL, eps)
    J_right_min = int_min(1, Vb, a)
    R_min = int_min(Vb, VH, a)
    mono = left_min + J_right_min
    neut = R_min

    def F(s, v1, v2):
        if v2 <= v1:
            return mp.mpf(0)
        return mp.quad(lambda v: ephi(s, v), [v1, (v1 + v2) / 2, v2])

    def integrand(s):
        Z = F(s, 1, uL) / eps + F(s, 1, uR) / a
        T = F(s, Vb, uR) / a
        if T <= 0:
            return mp.mpf(0)
        return s * mp.exp((1 - delta) * mp.log(Z) + delta * mp.log(T))

    pieces = mp.quad(integrand, [0, mp.mpf('1e-4'), mp.mpf('1e-2'), mp.mpf('0.1'), 1, 10, 100])
    val = ((1 - delta) * mono + neut + pieces) / Zmu
    return val, target(G, delta), G


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "scan"
    if mode == "scan":
        rows = []
        for hi in (10, 1000):
            for eps, a, b, delta in itertools.product([1, 3], ["0.003", "0.01", "0.03", "0.1", "0.3"],
                                                      ["0.003", "0.01", "0.03", "0.1", "0.3", "1"],
                                                      ["0.01", "0.05", "0.2"]):
                v0, t, G = val_c0(eps, a, b, hi, delta)
                ve, t2, _ = val_env(eps, a, b, hi, delta)
                rows.append((hi, eps, a, b, delta, v0 - t, ve - t, 1 - t))
                print(f"hi={hi} eps={eps} a={a} b={b} delta={delta}: G={mp.nstr(G, 10)} target={mp.nstr(t, 12)} "
                      f"c0={mp.nstr(v0 - t, 5)} env={mp.nstr(ve - t, 5)}", flush=True)
        f0 = [r for r in rows if r[5] < 0]
        fe = [r for r in rows if r[6] < 0]
        both = [r for r in rows if r[5] < 0 and r[6] < 0]
        print(f"TOTAL {len(rows)}: c=0 fails {len(f0)}, c=p(b) fails {len(fe)}, both fail {len(both)}")
        for r in both:
            print("   both fail:", r[:5], mp.nstr(r[5], 5), mp.nstr(r[6], 5))
        best = sorted(rows, key=lambda r: max(r[5], r[6]) / r[7])[:6]
        print("smallest relative margins of max(c=0, c=p(b)):")
        for r in best:
            print("  ", r[:5], "rel", mp.nstr(max(r[5], r[6]) / r[7], 5), "abs", mp.nstr(max(r[5], r[6]), 5))
        near = [r for r in rows if min(abs(r[5]), abs(r[6])) < mp.mpf('1e-6')]
        print("configurations with an endpoint margin within 1e-6 of 0:", len(near))
        for r in near:
            print("  ", r[:5], mp.nstr(r[5], 5), mp.nstr(r[6], 5))
    else:  # interior grid for one configuration: hi eps a b delta
        hi, eps, a, b, delta = sys.argv[2:7]
        v0, t, G = val_c0(eps, a, b, hi, delta)
        print(f"config hi={hi} eps={eps} a={a} b={b} delta={delta}: target={mp.nstr(t, 15)}")
        print(f"   c=0 (closed-form x): val-target = {mp.nstr(v0 - t, 6)}")
        ve, _, _ = val_env(eps, a, b, hi, delta)
        print(f"   c=p(b) (closed form): val-target = {mp.nstr(ve - t, 6)}")
        for frac in sys.argv[7:] or ["0.1", "0.25", "0.5", "0.75", "0.9", "0.97", "0.99", "1"]:
            v, t, G = val_c(eps, a, b, hi, delta, frac)
            print(f"   c={frac} p(b) (nested quad): val-target = {mp.nstr(v - t, 6)}", flush=True)
