"""Hostile audit of Theorem B (constructor_A.md section 5), independent of code_A/cycle_check.py.

 1. Builds the points from the definitions, checks (R1)-(R3) exactly, membership of all points, and membership of the
    three segments (and their g_mu images) by exact analysis of uv(t) and P^2 uv(t) - L(t)^2 on [0,1] (sympy).
 2. Recomputes the cycle constant Gamma exactly from the raw inequalities ((d)-legs, (c)_K-leg, (b)-leg, concavity,
    B >= 0) by an LP in exact form (minimise B(X) - B(g_lam X)/2 - 2^{-d-2} B(g_kap X)), compares with the formula.
 3. Symbolic identity: Gamma > 0  <=>  d1/c < rho(K;d,lam).
 4. The limit rho -> 3K/(K+1/2)^2 along q = t 2^-d, d -> infinity (mpmath, 50 digits), several K and t.
"""
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp


def params(K, d, lam):
    q = (2 - lam) * (2 - 1 / lam)
    aE = (K - 1) * (2 ** d - Fr(1, 2)) / (4 ** d * q - 1)
    alpha = Fr(1, 2) + aE
    a = (1 - alpha / 2 ** d) / 2
    kap = 2 ** (d + 1) * (2 - lam)
    return q, aE, alpha, a, kap


def build(K, d, lam, sig):
    q, aE, alpha, a, kap = params(K, d, lam)
    g = lambda mu, x: (mu * x[0], x[1] / mu, x[2], x[3])
    X = (Fr(1), sig, K * sig, Fr(1))
    Xbar = (Fr(1), sig, (K - a) * sig, 1 - a)
    Xmid = (Fr(1), sig, K * sig, 1 - a)
    Y = [(2 ** i * (2 - lam), 2 ** i * (2 - 1 / lam) * sig, 2 ** i * (K - 2 * a) * sig, 2 ** i * (1 - 2 * a))
         for i in range(d + 1)]
    E = Y[d]
    uE, vE, LE, AE = E
    sE = uE * vE
    Ebar = (uE, vE, LE - aE * sE, AE - aE)
    Emid = (uE, vE, LE, Fr(1, 2))
    ER = (Fr(0), 2 * vE - sig / kap, Fr(0), Fr(0))
    O = (Fr(0),) * 4
    return dict(q=q, aE=aE, alpha=alpha, a=a, kap=kap, X=X, Xbar=Xbar, Xmid=Xmid, Y=Y, E=E, Ebar=Ebar, Emid=Emid,
                ER=ER, O=O, gl=g(lam, X), gk=g(kap, X), sE=sE)


def in_dom(x, delta, P):
    u, v, L, A = x
    return 0 <= A <= 1 and u >= 0 and v >= 0 and L >= 0 and u * v <= delta and L * L <= P * P * u * v


def seg_ok(p, q, delta, P):
    t = sp.symbols('t')
    u = sp.Rational(p[0]) + t * sp.Rational(q[0] - p[0]); v = sp.Rational(p[1]) + t * sp.Rational(q[1] - p[1])
    L = sp.Rational(p[2]) + t * sp.Rational(q[2] - p[2]); A = sp.Rational(p[3]) + t * sp.Rational(q[3] - p[3])
    prod = sp.expand(u * v); gg = sp.expand(sp.Rational(P) ** 2 * prod - L ** 2)
    def minmax(expr):
        pts = [sp.Integer(0), sp.Integer(1)] + [r for r in sp.solve(sp.diff(expr, t), t) if r.is_real and 0 <= r <= 1]
        vals = [expr.subs(t, r) for r in pts]
        return min(vals), max(vals)
    _, pmax = minmax(prod)
    gmin, _ = minmax(gg)
    ok = bool(pmax <= sp.Rational(delta)) and bool(gmin >= 0) and bool(min(A.subs(t, 0), A.subs(t, 1)) >= 0) \
        and bool(max(A.subs(t, 0), A.subs(t, 1)) <= 1)
    return ok, pmax


def check(K, d, lam, c, d1):
    q, aE, alpha, a, kap = params(K, d, lam)
    assert 4 ** d * q > 1 and 0 <= aE <= Fr(1, 2)
    P = Fr(3)
    sig = min(Fr(1, 10 ** 6), P ** 2 * q / K ** 2)
    delta = 2 * 4 ** d * q * sig          # tight choice: 2 s_E = delta
    delta = max(delta, 2 * sig)
    pts = build(K, d, lam, sig)
    half = lambda x, y: tuple((p + r) / 2 for p, r in zip(x, y))
    e = lambda x: (0, 0, x[0] * x[1], 1)
    rel = {
        'R1': pts['Xbar'] == half(pts['gl'], pts['Y'][0]) and pts['Xbar'] == tuple(p - a * r for p, r in zip(pts['X'], e(pts['X']))),
        'R2': all(pts['Y'][i] == half(pts['Y'][i + 1], pts['O']) for i in range(d)),
        'R3': pts['Ebar'] == half(pts['gk'], pts['ER']) and pts['Ebar'][2] == K * sig / 2 and pts['Ebar'][3] == Fr(1, 2),
        'E_A': pts['E'][3] == alpha,
    }
    allpts = [pts[k] for k in ['X', 'Xbar', 'Xmid', 'E', 'Ebar', 'Emid', 'ER', 'O', 'gl', 'gk']] + pts['Y']
    mem = all(in_dom(x, delta, P) for x in allpts)
    segs = [(pts['gl'], pts['Y'][0]), (pts['gk'], pts['ER'])] + [(pts['Y'][i + 1], pts['O']) for i in range(d)]
    segres = [seg_ok(p_, q_, delta, P) for p_, q_ in segs]
    seg_all = all(r[0] for r in segres)
    # gain region at X: L = K uv ; E not in gain region needed? (only (b) used there)
    gainX = pts['X'][2] == K * pts['X'][0] * pts['X'][1]
    # exact cycle constant from the raw inequalities
    sE, uE, vE, LE = pts['sE'], pts['E'][0], pts['E'][1], pts['E'][2]
    i_d_X = -d1 * ((K * sig) ** 2 - ((K - a) * sig) ** 2) / (2 * sig)
    i_c_X = c * 1 * K * sig * a
    i_d_E = -d1 * (LE ** 2 - (LE - aE * sE) ** 2) / (2 * vE)
    # B(X) >= i_c + i_d + B(Xbar) ; B(Xbar) >= B(gl)/2 + B(Y0)/2 ; B(Y0) >= 2^-d B(E) ; B(E) >= B(Emid) >= i_d_E + B(Ebar)
    # B(Ebar) >= B(gk)/2  =>  B(X) - B(gl)/2 - 2^{-d-2} B(gk) >= i_c + i_d + 2^{-d-1} i_d_E
    Gam_sig = i_c_X + i_d_X + Fr(1, 2 ** (d + 1)) * i_d_E
    gam1 = a * (c * K - d1 * (K - a / 2))
    gam2 = d1 * aE * ((2 ** d * (K - 1) + alpha) / 2 + K / 4)
    Gam_formula = gam1 - (2 - lam) / 2 * gam2
    rho = a * K / (a * (K - a / 2) + (2 - lam) / 2 * aE * ((2 ** d * (K - 1) + alpha) / 2 + K / 4))
    weights_ok = (lam / 2 + kap * Fr(1, 2 ** (d + 2)) == 1)
    return dict(rel=rel, mem=mem, seg=seg_all, max_seg_prod_over_delta=float(max(r[1] for r in segres) / delta),
                gainX=gainX, Gamma_ok=(Gam_sig == Gam_formula * sig), weights_ok=weights_ok,
                Gamma_pos=(Gam_formula > 0), rho_test=(d1 / c < rho), rho=float(rho))


if __name__ == '__main__':
    cases = [(Fr(3, 2), 3, Fr(1)), (Fr(2), 5, Fr(3, 2)), (Fr(3), 6, Fr(7, 4)), (Fr(1), 2, Fr(1)), (Fr(4), 8, Fr(15, 8)),
             (Fr(3, 2), 7, Fr(19, 10))]
    for K, d, lam in cases:
        for c, d1 in [(Fr(1), Fr(1, 2)), (Fr(1), Fr(9, 10)), (Fr(2), Fr(1))]:
            r = check(K, d, lam, c, d1)
            assert all(r['rel'].values()) and r['mem'] and r['seg'] and r['gainX'] and r['Gamma_ok'] and r['weights_ok']
            assert r['Gamma_pos'] == r['rho_test']
        print(f"K={K} d={d} lam={lam}: relations/membership/segments exact OK; Gamma formula OK; "
              f"Gamma>0 <=> d1/c<rho OK; rho={r['rho']:.5f}; max uv on segments / delta = {r['max_seg_prod_over_delta']:.4f}")
    # 3. symbolic equivalence (Gamma > 0 <=> d1/c < rho) : Gamma = c*a*K - d1*Den, Den > 0
    a, K, d1, c, lam, aE, alpha, D2 = sp.symbols('a K delta1 c lam a_E alpha twod', positive=True)
    gam1 = a * (c * K - d1 * (K - a / 2)); gam2 = d1 * aE * ((D2 * (K - 1) + alpha) / 2 + K / 4)
    Gam = sp.expand(gam1 - (2 - lam) / 2 * gam2)
    Den = sp.expand(a * (K - a / 2) + (2 - lam) / 2 * aE * ((D2 * (K - 1) + alpha) / 2 + K / 4))
    print('symbolic: Gamma - (c a K - d1 Den) =', sp.simplify(Gam - (c * a * K - d1 * Den)))
    # 4. limit along q = t 2^-d
    mp.mp.dps = 50
    def rho_mp(K, d, t):
        qv = t / mp.mpf(2) ** d
        # solve (2-lam)(2-1/lam) = qv with lam in (1,2): 2 lam^2 - (5 - qv) lam + 2 = 0, larger root
        lamv = ((5 - qv) + mp.sqrt((5 - qv) ** 2 - 16)) / 4
        aEv = (K - 1) * (mp.mpf(2) ** d - mp.mpf(1) / 2) / (mp.mpf(4) ** d * qv - 1)
        assert 0 <= aEv <= 0.5
        alv = mp.mpf(1) / 2 + aEv
        av = (1 - alv / mp.mpf(2) ** d) / 2
        pen = (2 - lamv) / 2 * aEv * ((mp.mpf(2) ** d * (K - 1) + alv) / 2 + mp.mpf(K) / 4)
        return av * K / (av * (K - av / 2) + pen)
    for Kv in [1, 1.5, 1 + mp.sqrt(3) / 2, 2, 4, 10]:
        Kv = mp.mpf(Kv)
        target = 3 * Kv / (Kv + mp.mpf(1) / 2) ** 2
        tv = 2 * (Kv - 1) + 1
        vals = [rho_mp(Kv, dd, tv) for dd in (10, 20, 40, 80)]
        print(f"K={mp.nstr(Kv, 6)}: rho(d=10,20,40,80; t={mp.nstr(tv, 4)}) = {[mp.nstr(x, 8) for x in vals]}  "
              f"target 3K/(K+1/2)^2 = {mp.nstr(target, 8)}")
