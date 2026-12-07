r"""Rigorous (interval-arithmetic) evaluation of the explicit elementary bounds used in blind_B.md.

All inequalities below are the closed-form bounds derived in blind_B.md; this script only evaluates them with
mpmath interval arithmetic (outward rounding), so each printed "OK" is a rigorous verification of a numerical inequality.

B1:  |G - 1| <= (s^2/2) sqrt(kappa^2 + 32 kappa) sqrt(1 + e^{16 s^2}),  kappa = kappa_n = n^2/(n^2-1) <= 4/3.
B3:  N <= (n-1) + e R + 4 s^2 - log(1 - B1bound(s)),  s <= 0.1.
B2:  |K - K_unpert| / K_unpert <= Err(n, t; rho, Y0), Err increasing in t and decreasing in n (see blind_B.md, Sec. 3).
"""
from mpmath import iv, mp, mpf
import math

iv.dps = 50
mp.dps = 50


def I(x):
    return iv.mpf(x)


# ---------------------------------------------------------------- B1 / B3
def b1_bound(s, kappa=I(4) / 3):
    s = I(s)
    return s ** 2 / 2 * iv.sqrt(kappa ** 2 + 32 * kappa) * iv.sqrt(1 + iv.exp(16 * s ** 2))


def b3_const(s):
    s = I(s)
    return 4 * s ** 2 - iv.log(1 - b1_bound(s))


# ---------------------------------------------------------------- B2
def b2_error(n, t, rho, Y0, verbose=False):
    """Returns (conditions_ok, Err upper bound as interval)."""
    n, t, rho, Y0 = I(n), I(t), I(rho), I(Y0)
    r = 2 * t
    cond = {}
    cond['1-rho-r>0'] = (1 - rho - r) > 0
    # Rouche: t^2/((1-rho)^2 (1-rho-r)) < rho/(1+rho)
    q = t ** 2 / ((1 - rho) ** 2 * (1 - rho - r))
    cond['Rouche'] = q < rho / (1 + rho)
    D1 = (rho + r) / (1 - rho - r)                  # max |delta_k|
    E2 = ((rho + t) / (1 - rho - r)) ** 2           # (1/n) sum |delta_k|^2
    cond['Y0(1+D1)<1'] = Y0 * (1 + D1) < 1
    CY = 1 / (2 * (1 - Y0 * (1 + D1)) ** 2)
    c0 = iv.log(1 + Y0 ** 2) / (2 * Y0 ** 2)
    cond['c0>E2*CY'] = c0 > E2 * CY
    eta = t ** 2 / ((1 - rho) * (1 - rho - r))
    cond['Y0>2rho'] = Y0 > 2 * rho
    a = (1 - 2 * rho / Y0) / (1 + rho) ** 2
    cond['eta<log(1+aY0^2)/2'] = eta < iv.log(1 + a * Y0 ** 2) / 2
    Kun_low = iv.sqrt(2 * iv.pi / n) * iv.exp(-1 / (12 * n))
    cen = n * E2 * CY * iv.sqrt(iv.pi) / 2 * (n * (c0 - E2 * CY)) ** (-1.5)
    tail_p = 2 * iv.exp(n * eta) * (1 + a * Y0 ** 2) ** (-(n - 2) / 2) / ((n - 2) * a * Y0)
    tail_u = 2 * (1 + Y0 ** 2) ** (-(n - 2) / 2) / ((n - 2) * Y0)
    err = (cen + tail_p + tail_u) / Kun_low
    ok = all(bool(v) for v in cond.values())
    if verbose:
        print(f"    rho={rho.a}, Y0={Y0.a}: D1<={D1.b}, E2<={E2.b}, C_Y<={CY.b}, c0>={c0.a}, eta_h<={eta.b}, a>={a.a}")
        print(f"    central/K_unpert <= {(cen / Kun_low).b},  tails/K_unpert <= {((tail_p + tail_u) / Kun_low).b}")
        print(f"    conditions: {cond}")
    return ok, err


def b2_error_float(n, t, rho, Y0):
    r = 2 * t
    if 1 - rho - r <= 0:
        return math.inf
    q = t ** 2 / ((1 - rho) ** 2 * (1 - rho - r))
    if not q < rho / (1 + rho):
        return math.inf
    D1 = (rho + r) / (1 - rho - r)
    E2 = ((rho + t) / (1 - rho - r)) ** 2
    if Y0 * (1 + D1) >= 1 or Y0 <= 2 * rho:
        return math.inf
    CY = 1 / (2 * (1 - Y0 * (1 + D1)) ** 2)
    c0 = math.log(1 + Y0 ** 2) / (2 * Y0 ** 2)
    if c0 <= E2 * CY:
        return math.inf
    eta = t ** 2 / ((1 - rho) * (1 - rho - r))
    a = (1 - 2 * rho / Y0) / (1 + rho) ** 2
    if eta >= math.log(1 + a * Y0 ** 2) / 2:
        return math.inf
    Kun = math.sqrt(2 * math.pi / n) * math.exp(-1 / (12 * n))
    cen = n * E2 * CY * math.sqrt(math.pi) / 2 * (n * (c0 - E2 * CY)) ** (-1.5)
    lt = n * eta - (n - 2) / 2 * math.log(1 + a * Y0 ** 2)
    tail_p = 2 * math.exp(lt) / ((n - 2) * a * Y0)
    tail_u = 2 * math.exp(-(n - 2) / 2 * math.log(1 + Y0 ** 2)) / ((n - 2) * Y0)
    return (cen + tail_p + tail_u) / Kun


def best_err(n, t):
    best = (math.inf, None, None)
    for rho in [x * 1e-4 for x in range(1, 2000)]:
        q = t ** 2 / ((1 - rho) ** 2 * (1 - rho - 2 * t)) if 1 - rho - 2 * t > 0 else math.inf
        if not q < rho / (1 + rho):
            continue
        for Y0 in [0.05 + 0.01 * k for k in range(90)]:
            e = b2_error_float(n, t, rho, Y0)
            if e < best[0]:
                best = (e, rho, Y0)
        break  # smallest admissible rho is (essentially) optimal; keep the scan cheap
    return best


if __name__ == "__main__":
    print("== B1 ==")
    v = b1_bound('0.26')
    print(f"  bound on |G-1| at s=0.26, kappa=4/3: [{v.a}, {v.b}]  ->  < 1 : {bool(v < 1)}")
    for s in ('0.335', '0.3358', '0.336'):
        v = b1_bound(s)
        print(f"  s={s}: bound in [{float(v.a):.6f}, {float(v.b):.6f}], <1: {bool(v < 1)}")
    lo, hi = mpf('0.3'), mpf('0.4')
    for _ in range(60):
        mid = (lo + hi) / 2
        if b1_bound(mid).b < 1:
            lo = mid
        else:
            hi = mid
    print(f"  threshold s* (largest s with certified bound < 1) ~ {float(lo):.6f}")
    for n in (2, 3, 10):
        kap = I(n * n) / (n * n - 1)
        print(f"  n={n}: bound at s=0.26 with kappa_n: {float(b1_bound('0.26', kap).b):.6f}")

    print("\n  variant with the U(n) log-Sobolev constant 6/n (Meckes-Meckes Thm 15) instead of the SU(n) reduction:")
    kap = I(4) / 3

    def b1_bound_U(s):
        s = I(s)
        return s ** 2 / 2 * iv.sqrt(kap ** 2 + 96 * kap) * iv.sqrt(1 + iv.exp(48 * s ** 2))
    lo, hi = mpf('0.1'), mpf('0.3')
    for _ in range(60):
        mid = (lo + hi) / 2
        if b1_bound_U(mid).b < 1:
            lo = mid
        else:
            hi = mid
    print(f"  B1 threshold with U(n) constants ~ {float(lo):.6f};  bound at s=0.26: {float(b1_bound_U('0.26').a):.4f}")
    cU = 12 * I('0.01') - iv.log(1 - b1_bound_U('0.1'))
    print(f"  B3 constant with U(n) constants: <= {float(cU.b):.6f}  (<= 0.28: {bool(cU < I('0.28'))})")

    print("\n== B3 ==")
    c = b3_const('0.1')
    print(f"  constant 4s^2 - log(1 - B1bound(s)) at s=0.1: [{float(c.a):.6f}, {float(c.b):.6f}]  (claim: 0.28) -> <=0.28: {bool(c < I('0.28'))}")
    print(f"  B1bound(0.1) = {float(b1_bound('0.1').b):.6f}")

    print("\n== B2 (claimed: n >= 120, t = |z|/n < 1/40) ==")
    ok, err = b2_error(120, I(1) / 40, '0.00075', '0.5', verbose=True)
    print(f"  n=120, t=1/40: conditions ok = {ok}; Err in [{float(err.a):.3e}, {float(err.b):.3e}]; Err<1: {bool(err < 1)}")

    print("\n  (exploration, floating point) smallest n with Err<1 at t=1/40, rho=0.00075, Y0 optimised:")
    for n in range(3, 130):
        e = min(b2_error_float(n, 1 / 40, 0.00075, Y0) for Y0 in [0.05 + 0.01 * k for k in range(90)])
        if e < 1:
            print(f"    n={n}: Err={e:.3f}")
            break
    print("  (exploration) largest t with Err<1 at n=120 (rho, Y0 optimised on a grid):")
    lo_t, hi_t = 1 / 40, 0.2
    for _ in range(30):
        mid = (lo_t + hi_t) / 2
        if best_err(120, mid)[0] < 1:
            lo_t = mid
        else:
            hi_t = mid
    print(f"    t_max(n=120) ~ {lo_t:.4f}; parameters {best_err(120, lo_t)}")

    print("\n  certified improvement (interval arithmetic): n >= 120, t <= 1/10")
    for rho, Y0 in (('0.015', '0.4'), ('0.0135', '0.42'), ('0.014', '0.45')):
        ok, err = b2_error(120, I(1) / 10, rho, Y0, verbose=True)
        print(f"  rho={rho}, Y0={Y0}: conditions ok = {ok}; Err <= {float(err.b):.4f}; Err<1: {bool(err < 1)}")

    print("\n  certified side results (interval arithmetic):")
    for (n0, tm, rho, Y0) in ((10, I(1) / 40, '0.00075', '0.5'), (20, I(1) / 40, '0.00075', '0.5'),
                              (120, I('0.15'), '0.04', '0.36'), (120, I('0.15'), '0.042', '0.35')):
        ok, err = b2_error(n0, tm, rho, Y0)
        print(f"  n>={n0}, t<={float(tm.a):.4f}, rho={rho}, Y0={Y0}: conditions ok = {ok}; "
              f"Err <= {float(err.b):.4f}; Err<1: {bool(err < 1)}")
    print("  (float) best (Err, rho, Y0) for n=120, t=0.15:", best_err(120, 0.15))
    print("  (float) best (Err, rho, Y0) for n=10, t=1/40:", best_err(10, 1 / 40))
