"""Paper audit 2 (version 4): independent interval re-computation of the constants of Section 6.

Written from the formulas printed in main.tex only (Sections 5.1-5.6, Lemma 5.14 and Section 6);
nothing is imported from code/ or from the target folders.  mpmath interval arithmetic (outward rounding).

Run:  python3 recompute_D.py   (one thread, a few seconds; writes recompute_D_output.txt)
"""
from mpmath import iv, mpf, mp
import math, sys
from fractions import Fraction as Fr

iv.prec = 120
mp.prec = 120
OUT = []


def out(s=""):
    OUT.append(s)
    print(s)


def I(x):
    return iv.mpf(x)


def iacos(x):
    """acos on an interval inside (-1, 1): acos is decreasing, so evaluate at the endpoints with 200-bit
    precision and widen outward by 2^-150 (far above mpmath's rounding error at that precision)."""
    assert mpf(x.a) > -1 and mpf(x.b) < 1
    with mp.workprec(200):
        lo_ = mp.acos(mpf(x.b)) - mpf(2) ** -150
        hi_ = mp.acos(mpf(x.a)) + mpf(2) ** -150
    return iv.mpf([lo_, hi_])


def hi(x):
    return mpf(x.b)


def lo(x):
    return mpf(x.a)


def H(x):
    return float(hi(x))


def L(x):
    return float(lo(x))


def iabs_hi(x):
    return max(abs(mpf(x.a)), abs(mpf(x.b)))


PI = iv.pi
eta0 = I(1) / 100
checks = []


def check(name, ok):
    checks.append((name, bool(ok)))
    out(f"  [{'OK' if ok else 'FAIL'}] {name}")


def base(lam0):
    c = {}
    c['lam0'] = lam0
    hp = 1 + eta0; hm = 1 - eta0
    rp, rm = hp, hm
    Rx = iv.sqrt(hp ** 2 + eta0 ** 2)
    u0 = lam0 * hp
    Cp = u0 + eta0
    Sm = iv.sqrt(1 - Cp ** 2)
    Fm = hm ** 2
    Fp = hp * Rx
    Qm = Fm ** 3 / (rp * hp ** 3)
    Qp = Fp ** 3 / (rm * hm ** 3)
    xi0 = 1 / (rm * Sm ** 3)
    xi1 = 1 / (rm ** 2 * Sm ** 3) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
    CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
    # Lemma 5.9 (quadratic defect) for K in K(h_-, R_x, r_-, r_+)
    r, R = hm, Rx
    g0 = iacos(r / R)
    c1 = iv.sin(2 * g0) / (2 * g0)
    Lphi = R ** 2 / (rm * r)
    Cstar = R * rp * Lphi ** 2 / (2 * c1 ** 2 * r ** 4)
    # Lemma 5.10 (stability)
    s0 = iv.sqrt((PI ** 2 / 12 - I(11) / 16) / 8)
    s1 = iv.sqrt(I(3) / 8 + 4 * s0 ** 2)
    stot = 4 + 5 * s0 + s1
    cnl = 6 + 4 * eta0 + eta0 ** 2
    CS = stot / (1 - stot * cnl * eta0)
    M4B = 6 * (1 + 4 * u0 ** 2) / (1 - u0 ** 2) ** (I(7) / 2)
    c.update(dict(hp=hp, hm=hm, rp=rp, rm=rm, Rx=Rx, u0=u0, Cp=Cp, Sm=Sm, Fm=Fm, Fp=Fp, Qm=Qm, Qp=Qp,
                  xi0=xi0, xi1=xi1, CE2=CE2, Cstar=Cstar, CS=CS, M4B=M4B))
    return c


def sup_g_partials(c, N, nP=1, nP1=1):
    """Upper bounds for sup|d_P g|, sup|d_P1 g|, sup|d_alpha g| over [r-,r+] x [-eta0,eta0] x I_alpha."""
    a0 = iacos(c['Cp'])
    alo = lo(a0) - mpf('1e-12')
    ahi = hi(PI - a0) + mpf('1e-12')
    rmlo, rphi = lo(c['rm']), hi(c['rp'])
    e = hi(eta0)
    best = [mpf(0)] * 3
    for i in range(N):
        A = iv.mpf([alo + (ahi - alo) * i / N, alo + (ahi - alo) * (i + 1) / N])
        S = iv.sin(A); C = iv.cos(A)
        for jp in range(nP):
            P = iv.mpf([rmlo + (rphi - rmlo) * jp / nP, rmlo + (rphi - rmlo) * (jp + 1) / nP])
            for jq in range(nP1):
                P1 = iv.mpf([-e + 2 * e * jq / nP1, -e + 2 * e * (jq + 1) / nP1])
                gP = (3 * P1 * S + 6 * P * C) / (P ** 4 * S ** 5)
                gP1 = -1 / (P ** 3 * S ** 4)
                ga = (4 * P1 * S * C + 3 * P * S ** 2 + 15 * P * C ** 2) / (P ** 3 * S ** 6)
                for k, v in enumerate((gP, gP1, ga)):
                    best[k] = max(best[k], iabs_hi(v))
    return best


def chain(c, CE3p, CE4p):
    lam0 = c['lam0']
    hp, Fp, Fm, rm, CE2 = c['hp'], c['Fp'], c['Fm'], c['rm'], c['CE2']
    A1 = 6 * (c['Cstar'] * CE2 ** 2 * lam0 * eta0 + CE4p)
    E1 = (2 * hp * lam0 ** 3 * CE2 ** 2 * eta0 + hp * Fp * CE3p + 2 * lam0 * Fp * CE2 * eta0) / (Fm ** 2 * rm)
    dmax = PI / 2 * CE2 * lam0 ** 2 * eta0 / Fm
    k3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
    A2 = Fp ** 2 * (k3 * PI * CE2 * lam0 / (2 * Fm) + (1 + k3 * dmax) * E1)
    A3 = (A2 + c['Qp'] * A1) / (c['Qm'] + Fm)
    A4 = (3 * Fp ** 2 * PI / 2 * CE2 * lam0 + Fp ** 2 * A3) / c['Qm']
    CA = c['CS'] * A4
    return dict(A1=A1, E1=E1, dmax=dmax, k3=k3, A2=A2, A3=A3, A4=A4, CA=CA)


def bell_table(x, M):
    # B[n][k] with the recurrence B_{n,k} = sum_{i=1}^{n-k+1} C(n-1,i-1) x_i B_{n-i,k-1}
    B = [[I(0)] * (M + 1) for _ in range(M + 1)]
    B[0][0] = I(1)
    for n in range(1, M + 1):
        for k in range(1, n + 1):
            s = I(0)
            for i in range(1, n - k + 2):
                s += math.comb(n - 1, i - 1) * x[i] * B[n - i][k - 1]
            B[n][k] = s
    return B


def ish(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def ich(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def CM(M, eta, s):
    eta = I(eta); s = I(s)
    nu = 3 * eta
    W0 = 2 * ish(nu) ** 2 + ish(2 * nu)            # cosh(2nu) - 1 = 2 sinh(nu)^2
    Ws = 2 * ish(nu) ** 2 + ish(2 * nu) * ich(s)
    assert hi(Ws) < 1
    Ma = Ws / (1 + iv.sqrt(1 - Ws)); Mt = Ws / (1 - Ws)
    Ma0 = W0 / (1 + iv.sqrt(1 - W0)); Mt0 = W0 / (1 - W0)
    alpha = [1 + Ma0] + [math.factorial(j) * Ma / (s / 2) ** j for j in range(1, M + 1)]
    x = [None, 1 + Mt0] + [math.factorial(j) * Mt / (s / 2) ** j for j in range(1, M + 1)]
    B = bell_table(x, M)
    beta = max(hi(sum((B[n][k] for n in range(k, M + 1)), I(0))) for k in range(0, M + 1))
    L = max(hi(sum((math.comb(n, k) * alpha[n - k] for n in range(k, M + 1)), I(0))) for k in range(0, M + 1))
    AM = Ma0 + sum(alpha[1:], I(0))
    m0 = Ma0 + (1 + Ma0) * eta
    bound = (AM + I(L) * I(beta) * eta + m0) / (1 - m0)
    return bound / eta, hi(Ws)


def main():
    res = {}
    for lam0, name in ((I(2) / 5, '2/5'), (I(1) / 2, '1/2')):
        c = base(lam0)
        out("=" * 96)
        out(f"lambda_0 = {name}")
        out(f"  S_- in [{L(c['Sm']):.7f}, {H(c['Sm']):.7f}]  xi0 <= {H(c['xi0']):.6f}  xi1 <= {H(c['xi1']):.6f}"
            f"  C_E2 <= {H(c['CE2']):.6f}  C_* <= {H(c['Cstar']):.6f}  C_S <= {H(c['CS']):.6f}  M4B <= {H(c['M4B']):.5f}")
        out(f"  F_- = {L(c['Fm']):.6f}  F_+ <= {H(c['Fp']):.6f}  Q_- >= {L(c['Qm']):.6f}  Q_+ <= {H(c['Qp']):.6f}")
        hp, rm, Sm, Cp, xi0 = c['hp'], c['rm'], c['Sm'], c['Cp'], c['xi0']
        w0 = 1 / (rm * Sm ** 2) + 1 / (rm * Sm ** 3) + 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4) \
            + 3 * eta0 * Cp / (rm ** 2 * Sm ** 5)
        out(f"  Lemma 6.3: w0 <= {H(w0):.6f}")
        # xi_3' exactly as in the paper (400 cells in alpha, P and P1 over their whole intervals) and finer
        t400 = sup_g_partials(c, 400)
        xi3_400 = I(t400[0]) + I(t400[1]) + I(t400[2]) / Sm
        out(f"  xi3' (400 cells, as in the paper): sup|g_P| <= {float(t400[0]):.6f}, sup|g_P1| <= {float(t400[1]):.6f}, "
            f"sup|g_alpha| <= {float(t400[2]):.6f}; xi3' <= {H(xi3_400):.7f}")
        tab = {'2/5': ('4.2245', '1.5011', '9.2884'), '1/2': ('7.0782', '1.9090', '16.2878')}[name]
        xr = I(tab[0]) + I(tab[1]) + I(tab[2]) / Sm
        out(f"     from the printed (rounded) entries {tab}: xi3' in [{L(xr):.7f}, {H(xr):.7f}]")
        tf = sup_g_partials(c, 2000, 4, 4)
        xi3_f = I(tf[0]) + I(tf[1]) + I(tf[2]) / Sm
        out(f"  xi3' (2000 x 4 x 4 cells): {float(tf[0]):.6f}, {float(tf[1]):.6f}, {float(tf[2]):.6f}; xi3' <= {H(xi3_f):.7f}")
        CE3p = lam0 * xi0 * hp ** 2 / 2 + 2 * hp * eta0 * xi0 + lam0 * hp * xi0 * eta0 + hp ** 2 * w0 / 2
        CE4p = 2 * hp ** 4 * (xi3_400 / 24 + lam0 * c['M4B'] / 48)
        out(f"  Lemma 6.4: C_E3' <= {H(CE3p):.6f}   C_E4' <= {H(CE4p):.6f}")
        ch = chain(c, CE3p, CE4p)
        out("  Prop 6.7 chain: " + "  ".join(f"{k} <= {H(v):.5f}" for k, v in ch.items()))
        # chain with the printed (rounded-up) C_E3', C_E4'
        pr = {'2/5': ('1.6348', '1.7023', '100.75', '2.58e-4', '0.026'),
              '1/2': ('2.0027', '3.1634', '174.59', '1.244e-4', '0.02173')}[name]
        chp = chain(c, I(pr[0]), I(pr[1]))
        out(f"  Prop 6.7 chain from the printed C_E3' = {pr[0]}, C_E4' = {pr[1]}: C_A' <= {H(chp['CA']):.4f}")
        tb = {'2/5': dict(A1='10.2369', E1='1.7842', A2='5.2792', A3='8.8036', A4='12.8717', dmax='0.0033', k3='4.0229'),
              '1/2': dict(A1='19.0321', E1='2.1954', A2='8.0328', A3='15.4217', A4='22.3043', dmax='0.0068', k3='4.0477')}[name]
        check(f"lambda0={name}: Table 2 entries A1',E1',A2',A3',A4' (unrounded chain) <= printed "
              + ", ".join(tb[k] for k in ('A1', 'E1', 'A2', 'A3', 'A4')),
              all(hi(ch[k]) <= mpf(tb[k]) for k in ('A1', 'E1', 'A2', 'A3', 'A4')))
        out(f"  C_S (rounded 7.8273) x A4' (rounded {tb['A4']}) = {float(mpf('7.8273') * mpf(tb['A4'])):.5f}")
        check(f"lambda0={name}: w0 <= {'2.6058' if name == '2/5' else '3.0451'}", hi(w0) <= mpf('2.6058' if name == '2/5' else '3.0451'))
        check(f"lambda0={name}: C_E3' <= {pr[0]}", hi(CE3p) <= mpf(pr[0]))
        check(f"lambda0={name}: C_E4' <= {pr[1]}", hi(CE4p) <= mpf(pr[1]))
        check(f"lambda0={name}: C_A' (unrounded chain) <= {pr[2]}", hi(ch['CA']) <= mpf(pr[2]))
        out(f"  INFO lambda0={name}: chain from the printed C_E3', C_E4' gives C_A' <= {H(chp['CA']):.4f} "
            f"({'below' if hi(chp['CA']) <= mpf(pr[2]) else 'ABOVE'} the printed {pr[2]})")
        check(f"lambda0={name}: C_A' Gamma_3 = {pr[2]}*{pr[3]} < c0' = {pr[4]}", hi(I(pr[2]) * I(pr[3])) < mpf(pr[4]))
        check(f"lambda0={name}: Gamma_3 lambda_0 < eta_0", hi(I(pr[3]) * lam0) < hi(eta0))
        if name == '2/5':
            check("xi3' (400 cells) <= 15.9295", hi(xi3_400) <= mpf('15.9295'))
        else:
            check("xi3' (400 cells) <= 27.9884", hi(xi3_400) <= mpf('27.9884'))
        # Lemma 6.5 (blind) constants
        z3 = 1 / (rm * Sm ** 2) + 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4)
        z2 = Cp / (rm * Sm ** 3) + 3 * Cp * eta0 / (rm ** 2 * Sm ** 5)
        z1 = 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4) + 3 * Cp * eta0 / (rm ** 2 * Sm ** 5)
        ct3 = hp ** 2 * z3 / 2; ct2 = hp ** 2 * (lam0 * xi0 + z2) / 2; ct1 = xi0 * hp * eta0 * (lam0 + 2) + hp ** 2 * z1 / 2
        p3 = 1 / (rm ** 3 * Sm ** 4); p2 = 3 * Cp * (1 + rm) / (rm ** 2 * Sm ** 5)
        p1 = 3 / Sm * (1 / Sm ** 4 + 5 * Cp ** 2 / Sm ** 6)
        u0 = c['u0']; mB = 3 / (1 - u0 ** 2) ** (I(5) / 2); om4 = hp ** 4 / 12
        et3 = om4 * p3; et2 = om4 * p2; et1 = om4 * (p3 + p1); et0 = om4 * (p2 + Cp * p1 + mB * lam0)
        cmax = max(hi(ct3), hi(ct2), hi(ct1)); emax = max(hi(et3), hi(et2), hi(et1), hi(et0))
        out(f"  Lemma 6.5: c~ = {H(ct3):.6f}, {H(ct2):.6f}, {H(ct1):.6f}; e~ = {H(et3):.6f}, {H(et2):.6f}, "
            f"{H(et1):.6f}, {H(et0):.6f}")
        chb = chain(c, I(cmax), I(emax))
        out(f"  Prop 6.7 chain with Lemma 6.5 constants: A1' <= {H(chb['A1']):.4f}, E1' <= {H(chb['E1']):.4f}, "
            f"A4' <= {H(chb['A4']):.4f}, C_A' <= {H(chb['CA']):.4f}")
        bl = {'2/5': ('0.6357', '0.9770', '72.33'), '1/2': ('0.8477', '1.7423', '123.18')}[name]
        check(f"lambda0={name}: max c~ <= {bl[0]}", cmax <= mpf(bl[0]))
        check(f"lambda0={name}: max e~ <= {bl[1]}", emax <= mpf(bl[1]))
        check(f"lambda0={name}: C_A' (Lemma 6.5) <= {bl[2]}", hi(chb['CA']) <= mpf(bl[2]))
        if name == '2/5':
            check("72.33 * 3.5e-4 < 0.026", hi(I('72.33') * I('3.5e-4')) < mpf('0.026'))
        else:
            out(f"  blind lambda0=1/2: c0'/C_A' >= {L(I('0.02173') / chb['CA']):.6e} (implies Gamma_3 = 1.244e-4)")
        res[name] = c
    # normalisation constants
    out("=" * 96)
    for (M, eta, s, claim) in ((2, '0.01', '1.73', '46.50'), (3, '0.01', '2.284', '122.24'),
                               (2, '1.9e-5', '1.79', '41.384'), (3, '6e-7', '2.48', '102.772'),
                               (4, '0.01', '2.65', '357.6')):
        v, Ws = CM(M, eta, s)
        out(f"  C_{M}({eta}) <= {H(v):.5f}  (s = {s}, W_s <= {float(Ws):.4f}); claimed {claim}")
        check(f"C_{M}({eta}) <= {claim}", hi(v) <= mpf(claim))
    # monotonicity spot check in eta (the paper proves it)
    for (M, s, top) in ((2, '1.73', '46.50'), (3, '2.284', '122.24')):
        vals = [hi(CM(M, e, s)[0]) for e in ('0.005', '1e-3', '1e-5', '1e-8')]
        out(f"  C_{M}(eta) at eta = 5e-3, 1e-3, 1e-5, 1e-8 (s = {s}): " + ", ".join(f"{float(v):.4f}" for v in vals))
        check(f"C_{M}(eta) <= C_{M}(0.01) at the sampled eta", all(v <= mpf(top) for v in vals))
    # thresholds of Theorem 1.8
    out("=" * 96)
    cases = [  # label, M, gamma, eps, eta*, C_M, Gamma3 or c0', lam0, printed Gamma' bound, printed lambda bound, printed numbers
        ("(a)", 3, '3.3e-6', I(1) / 9, '0.01', '122.24', '2.58e-4', I(2) / 5, '4.49e-5', '0.34913', ('4.0340e-4', '4.0519e-4')),
        ("(a) dagger", 3, '5.3e-6', I(1) / 9, '6e-7', '102.772', '3.5e-4', I(2) / 5, '6.2e-5', '0.34916', ('3.4685e-4',)),
        ("(b)", 2, '1.37e-3', I(1) / 9, '0.01', '46.50', '0.026', I(2) / 5, '7.87e-4', '0.35017', ('6.3705e-2', '6.3749e-2')),
        ("(b) dagger", 2, '1.5e-3', I(1) / 9, '1.9e-5', '41.384', '0.026', I(2) / 5, '7.9e-4', '0.35018', ('0.025318',)),
        ("(c) C3", 3, '1.59e-6', I('0.152'), '0.01', '122.24', '1.244e-4', I(1) / 2, '2.96e-5', '0.47758', ('1.9437e-4', '1.9538e-4')),
        ("(c) C2", 2, '1.14e-3', I('0.152'), '0.01', '46.50', '0.02173', I(1) / 2, '1.23e-3', '0.47988', ('5.3010e-2', '5.3091e-2')),
    ]
    cases_g = {c_[0]: c_[2] for c_ in cases}
    for (lab, M, g, eps, etas, CMs, G, lam0, Gpp, lamp, nums) in cases:
        g = I(g); CMv = I(CMs)
        p = 4 - M
        check(f"{lab}: gamma eps^{p} <= eta* = {etas}", hi(g * eps ** p) <= mpf(etas))
        Gp = CMv * g * eps ** p
        check(f"{lab}: Gamma' = {H(Gp):.6e} <= printed {Gpp}", hi(Gp) <= mpf(Gpp))
        Gb = I(Gpp)
        ratio = (1 + Gb) / (1 - Gb)          # R/r at the printed upper bound
        lam_bd = PI * ratio ** 2 * eps
        check(f"{lab}: pi (R/r)^2 eps = {H(lam_bd):.7f} <= printed {lamp} <= lambda_0", hi(lam_bd) <= mpf(lamp) and mpf(lamp) <= lo(lam0))
        if M == 3:
            need = CMv * g
            have = PI / 2 / ratio ** 2 * I(G)
            if len(nums) == 2:
                check(f"{lab}: C3 gamma = {H(need):.6e} <= {nums[0]}; (pi/2)(r/R)^2 Gamma3 = {L(have):.7e} >= {nums[1]}",
                      hi(need) <= mpf(nums[0]) and lo(have) >= mpf(nums[1]) and mpf(nums[0]) <= mpf(nums[1]))
            else:
                v = CMv * g * 2 / PI * ratio ** 2
                check(f"{lab}: C3 gamma (2/pi)(R/r)^2 = {H(v):.7e} <= {nums[0]} < Gamma3", hi(v) <= mpf(nums[0]) and mpf(nums[0]) < mpf(G))
        else:
            if len(nums) == 2:
                need = Fr(CMs) * Fr(cases_g[lab])        # exact product of the two decimal constants
                have = PI ** 2 / 4 / ratio ** 4 * I(G)
                check(f"{lab}: C2 gamma = {float(need):.6e} (exact) <= {nums[0]}; (pi^2/4)(r/R)^4 c0' = {L(have):.7e} >= {nums[1]}",
                      need <= Fr(nums[0]) and lo(have) >= mpf(nums[1]) and Fr(nums[0]) <= Fr(nums[1]))
            else:
                v = CMv * g * 4 / PI ** 2 * ratio ** 4
                check(f"{lab}: C2 gamma (4/pi^2)(R/r)^4 = {H(v):.7e} <= {nums[0]} < c0'", hi(v) <= mpf(nums[0]) and mpf(nums[0]) < mpf(G))
        check(f"{lab}: Gamma' <= eta_0 and eta* <= 0.01", hi(Gp) <= hi(eta0) and mpf(etas) <= mpf('0.01'))
    # Proposition 6.6 numerics
    out("=" * 96)
    v1 = 1 / (I(2) * I('3.6') * (1 + I(1) / 8 + I(1) / 64 + I(1) / 512))
    nk = iv.sqrt(I('0.84')) - I(1) / 4 - 2 + I(16) / 6
    v2 = 2 * I('1.3331') / (I('5.6') ** 3 * (1 + I(1) / 12 + I(1) / 144 + I(1) / 1728))
    out(f"  Prop 6.6: 1/(2*3.6*1.14258) >= {L(v1):.6f}; n_k lower bound >= {L(nk):.6f}; second limit >= {L(v2):.6f}")
    check("Prop 6.6: first bound > 0.1215", lo(v1) > mpf('0.1215'))
    check("Prop 6.6: n_k > 1.3331", lo(nk) > mpf('1.3331'))
    check("Prop 6.6: second bound > 0.0139", lo(v2) > mpf('0.0139'))
    # comparison radius (a) vs (b)
    out(f"  (a) radius > (b) radius iff 1/2-D < 3.3e-6/1.37e-3 = {float(mpf('3.3e-6') / mpf('1.37e-3')):.4e}")
    out("=" * 96)
    nfail = sum(1 for _, ok in checks if not ok)
    out(f"{len(checks)} checks, {nfail} failed")
    with open('recompute_D_output.txt', 'w') as fh:
        fh.write("\n".join(OUT) + "\n")


if __name__ == '__main__':
    main()
