"""Constructor D: interval-arithmetic certification of the C^3 constants of constructor_D.md.

Everything is computed with mpmath's iv context (outward rounding, 40 digits).  Printed upper bounds are the
upper endpoints of the enclosures rounded UP, lower bounds the lower endpoints rounded DOWN; every inequality
that a proof uses is checked with the safe endpoint (assert).

Inputs: eta_0 = 1/100, lambda_0 in {2/5, 1/2}, c_0' = 0.026 resp. 0.02173 (Proposition C' of the paper,
certified by paper/flotation-homothety/code/chain_interval.py).  No other input is taken from the paper:
xi_0, xi_1, C_E2, C_*, C_S, M_4^B, F_pm, Q_pm, delta_max, kappa_3 are recomputed here from their closed forms.

New constants (section numbers of constructor_D.md):
  V_0        (Lemma D.4)      |V(theta,s)| <= V_0 d_3
  C_E3'      (Lemma D.5)      ||lambda^2 E''|| <= C_E3' lambda d_3
  c_11'      (Lemma D.6)      sup|d_P g| + sup|d_P1 g| + sup|d_alpha g|/S_-, g = d_u Xi = -(P1 sin a + 3P cos a)/(P^3 sin^5 a)
  C_E4'      (Lemma D.6)      osc(E - Psi_2) <= C_E4' lambda d_3
  A_1'..A_4', C_A''  (Proposition D.7)   d_2 <= C_A'' lambda d_3
  Gamma_3 = c_0'/C_A''        (Theorem D.8(a))
  C_2, C_3 normalisation constants (Lemma 5.13 of the paper, eq. normconst, M = 2, 3)
  gamma_2, gamma_3            (Theorem D.8(b), D.9(b))
"""
import math
from mpmath import iv, mpf, mp

iv.dps = 40
out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def I(x):
    return iv.mpf(x)


def hi(x):
    return float(mpf(x.b))


def lo(x):
    return float(mpf(x.a))


def rup(x, nd):
    return "%.*f" % (nd, math.ceil(hi(x) * 10 ** nd * (1 + 1e-14)) / 10 ** nd)


def rdn(x, nd):
    return "%.*f" % (nd, math.floor(lo(x) * 10 ** nd * (1 - 1e-14)) / 10 ** nd)


def _mono(f, x, increasing):
    # iv has no acos/asin: evaluate the monotone function at the endpoints in 60-digit mp and widen by 1e-35
    with mp.workdps(60):
        ya, yb = f(mpf(x.a)), f(mpf(x.b))
        lo_, hi_ = (ya, yb) if increasing else (yb, ya)
        lo_, hi_ = lo_ - mpf('1e-35'), hi_ + mpf('1e-35')
    return iv.mpf([lo_, hi_])


def iacos(x):
    return _mono(mp.acos, x, False)


def iasin(x):
    return _mono(mp.asin, x, True)


def imax_abs(x):
    return max(abs(mpf(x.a)), abs(mpf(x.b)))


# ------------------------------------------------------------------------------------------------ c_11'
def c11_sup(rm, rp, eta, Cp, Sm, ncell=400):
    """sup over the box [rho_-,rho_+] x [-eta,eta] x I_alpha of |d_P g|, |d_P1 g|, |d_alpha g|,
    g(P,P1,a) = -(P1 sin a + 3 P cos a)/(P^3 sin^5 a).  I_alpha = [acos C_+, pi - acos C_+] widened by 1e-12."""
    a0 = iacos(Cp)
    A = mpf(a0.a) - mpf('1e-12')
    B = mpf((iv.pi - a0).b) + mpf('1e-12')
    P = iv.mpf([mpf(rm.a), mpf(rp.b)])
    P1 = iv.mpf([-mpf(eta.b), mpf(eta.b)])
    sP = sP1 = sA = mpf(0)
    for i in range(ncell):
        al = iv.mpf([A + (B - A) * i / ncell, A + (B - A) * (i + 1) / ncell])
        S, C = iv.sin(al), iv.cos(al)
        dP = (3 * P1 * S + 6 * P * C) / (P ** 4 * S ** 5)
        dP1 = -1 / (P ** 3 * S ** 4)
        dA = (4 * P1 * S * C + 3 * P * S ** 2 + 15 * P * C ** 2) / (P ** 3 * S ** 6)
        sP, sP1, sA = max(sP, imax_abs(dP)), max(sP1, imax_abs(dP1)), max(sA, imax_abs(dA))
    return I(sP), I(sP1), I(sA)


# ------------------------------------------------------------------------------------------------ normalisation
def bell_table(M, x):
    B = [[iv.mpf(0)] * (M + 1) for _ in range(M + 1)]
    B[0][0] = iv.mpf(1)
    for n in range(1, M + 1):
        for k in range(1, n + 1):
            s = iv.mpf(0)
            for i in range(1, n - k + 2):
                s += math.comb(n - 1, i - 1) * x[i] * B[n - i][k - 1]
            B[n][k] = s
    return B


def icosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def isinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def C_bound(M, eta, s):
    """right-hand side of eq. (normconst) of the paper divided by eta, at nu = 3 eta (upper endpoint)"""
    eta = iv.mpf(eta)
    nu = 3 * eta
    W0 = (icosh(2 * nu) - 1) + isinh(2 * nu)
    W = (icosh(2 * nu) - 1) + isinh(2 * nu) * icosh(iv.mpf(s))
    if float(mpf(W.b)) >= 1:
        return float('inf')
    rho = iv.mpf(s) / 2
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Ma = W / (1 + iv.sqrt(1 - W))
    Mt0 = W0 / (1 - W0)
    Mt = W / (1 - W)
    a_der = [1 + Ma0] + [math.factorial(j) * Ma / rho ** j for j in range(1, M + 1)]
    am1_CM = Ma0 + sum(a_der[1:], iv.mpf(0))
    x = [None, 1 + Mt0] + [math.factorial(j - 1) * Mt / rho ** (j - 1) for j in range(2, M + 1)]
    Bt = bell_table(M, x)
    beta = max((sum((Bt[n][k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)),
               key=lambda z: float(mpf(z.b)))
    Lm = max((sum((math.comb(n, k) * a_der[n - k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)),
             key=lambda z: float(mpf(z.b)))
    m0 = Ma0 + (1 + Ma0) * eta
    tot = (am1_CM + Lm * beta * eta + m0) / (1 - m0)
    return float(mpf((tot / eta).b))


def best_C(M, eta=0.01):
    iv.dps = 20
    grid = [0.05 * i for i in range(1, 80)]
    vals = [(C_bound(M, eta, s), s) for s in grid]
    v, s = min(vals)
    fine = [s + 0.002 * j for j in range(-25, 26) if s + 0.002 * j > 0]
    v, s = min((C_bound(M, eta, t), t) for t in fine)
    iv.dps = 40
    s = round(s, 3)
    return C_bound(M, eta, s), s


# ------------------------------------------------------------------------------------------------ main chain
def run(lam0, c0p, tag):
    say("=" * 100)
    say("lambda_0 = %s, eta_0 = 0.01, c_0' = %s   [%s]" % (lam0, c0p, tag))
    eta, lam = I('0.01'), I(lam0)
    hm, hp = 1 - eta, 1 + eta
    rm, rp = hm, hp
    pi = iv.pi
    Rx = iv.sqrt(hp ** 2 + eta ** 2)
    u0 = lam * hp
    Cp = u0 + eta
    Sm = iv.sqrt(1 - Cp ** 2)
    Fm, Fp = hm ** 2, hp * Rx
    Qm, Qp = Fm ** 3 / (rp * hp ** 3), Fp ** 3 / (rm * hm ** 3)
    # Lemma D (quadratic defect) of the paper
    g0 = iacos(hm / Rx)
    c1 = iv.sin(2 * g0) / (2 * g0)
    Lam = Rx ** 2 / (rm * hm)
    Cstar = Rx * rp * Lam ** 2 / (2 * c1 ** 2 * hm ** 4)
    # Lemma xi: closed forms of xi_0, xi_1; Lemma E: C_E2
    xi0 = 1 / (rm * Sm ** 3)
    xi1 = 1 / (rm ** 2 * Sm ** 3) + eta / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
    CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
    M4B = 6 * (1 + 4 * u0 ** 2) / (1 - u0 ** 2) ** 3 / iv.sqrt(1 - u0 ** 2)
    # Lemma S (stability)
    z2 = pi ** 2 / 6
    s0 = iv.sqrt((z2 / 2 - I(11) / 16) / 8)
    s1 = iv.sqrt(I(3) / 8 + 4 * s0 ** 2)
    stot = 4 + 5 * s0 + s1
    cnl = 6 + 4 * eta + eta ** 2
    CS = stot / (1 - stot * cnl * eta)
    say("recomputed paper constants: S_- >= %s  C_+ <= %s  xi_0 <= %s  xi_1 <= %s  C_E2 <= %s  C_* <= %s  C_S <= %s  M_4^B <= %s"
        % (rdn(Sm, 5), rup(Cp, 4), rup(xi0, 4), rup(xi1, 4), rup(CE2, 4), rup(Cstar, 4), rup(CS, 4), rup(M4B, 3)))
    say("                           F_- >= %s  F_+ <= %s  Q_- >= %s  Q_+ <= %s"
        % (rdn(Fm, 4), rup(Fp, 5), rdn(Qm, 5), rup(Qp, 5)))
    # Lemma D.4: V_0
    V0 = (1 / (rm * Sm ** 2) + 1 / (rm * Sm ** 3) + 2 * eta / (rm ** 2 * Sm ** 3)
          + eta ** 2 / (rm ** 3 * Sm ** 4) + 3 * eta * Cp / (rm ** 2 * Sm ** 5))
    Y0 = 1 / (rm * Sm ** 3)          # |Y + 1| <= Y0 d_2
    # Lemma D.5: C_E3'
    t1 = lam * xi0 * hp ** 2 / 2
    t2 = 2 * hp * eta * Y0
    t3 = lam * hp * xi0 * eta
    t4 = hp ** 2 * V0 / 2
    CE3p = t1 + t2 + t3 + t4
    say("Lemma D.4: V_0 <= %s   (|Y+1| <= %s d_2)" % (rup(V0, 4), rup(Y0, 4)))
    say("Lemma D.5: C_E3' = %s + %s + %s + %s <= %s" % (rup(t1, 4), rup(t2, 4), rup(t3, 4), rup(t4, 4), rup(CE3p, 4)))
    # Lemma D.6: c_11', C_E4'
    sP, sP1, sA = c11_sup(rm, rp, eta, Cp, Sm)
    c11 = sP + sP1 + sA / Sm
    CE4p = 2 * hp ** 4 * (c11 / 24 + lam * M4B / 48)
    say("Lemma D.6: sup|g_P| <= %s  sup|g_P1| <= %s  sup|g_alpha| <= %s  c_11' <= %s  C_E4' <= %s"
        % (rup(sP, 4), rup(sP1, 4), rup(sA, 4), rup(c11, 4), rup(CE4p, 4)))
    # Proposition D.7
    A1 = 6 * (Cstar * CE2 ** 2 * lam * eta + CE4p)
    E1 = (2 * hp * lam ** 3 * CE2 ** 2 * eta + hp * Fp * CE3p + 2 * lam * Fp * CE2 * eta) / (Fm ** 2 * rm)
    dmax = (pi / 2) * CE2 * lam ** 2 * eta / Fm
    kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
    A2 = Fp ** 2 * (kap3 * (pi / 2) * CE2 * lam / Fm + (1 + kap3 * dmax) * E1)
    A3 = (A2 + Qp * A1) / (Qm + Fm)
    A4 = (3 * Fp ** 2 * (pi / 2) * CE2 * lam + Fp ** 2 * A3) / Qm
    CA = CS * A4
    say("Prop D.7: A_1' <= %s  E_1' <= %s  delta_max <= %s  kappa_3 <= %s  A_2' <= %s  A_3' <= %s  A_4' <= %s"
        % (rup(A1, 4), rup(E1, 4), rup(dmax, 5), rup(kap3, 4), rup(A2, 4), rup(A3, 4), rup(A4, 4)))
    say("          C_A'' = C_S A_4' <= %s" % rup(CA, 3))
    assert hi(dmax) < 1
    # Theorem D.8(a): Gamma_3 = c_0'/C_A''  (we certify a rounded-down value)
    G3 = I(c0p) / CA
    G3q = math.floor(lo(G3) * 1e7) / 1e7
    ok = hi(CA * I(G3q)) <= c0p and G3q * lam0 <= 0.01
    say("Thm D.8(a): Gamma_3 = c_0'/C_A'' >= %.7e ; quoted Gamma_3 = %.7g : C_A'' Gamma_3 <= c_0' and Gamma_3 lambda_0 <= eta_0 : %s"
        % (lo(G3), G3q, ok))
    assert ok
    return dict(CA=CA, G3=G3q, c0p=c0p, Sm=Sm, CE3p=CE3p, CE4p=CE4p, V0=V0, c11=c11)


res4 = run(0.4, 0.026, "lambda_0 = 2/5 version")
res5 = run(0.5, 0.02173, "lambda_0 = 1/2 version")

# ------------------------------------------------------------------------------------------------ normalisation constants
say("=" * 100)
C2v, s2 = best_C(2)
C3v, s3 = best_C(3)
C4v, s4 = best_C(4)
say("Lemma 5.13 of the paper (eq. normconst), eta <= 0.01: C_2 <= %.4f (s = %s), C_3 <= %.4f (s = %s), C_4 <= %.4f (s = %s; paper: 357.6)"
    % (C2v, s2, C3v, s3, C4v, s4))
assert C4v <= 357.6
for M, Cv, s in ((2, C2v, s2), (3, C3v, s3)):
    for e in (1e-3, 1e-5, 1e-7):
        assert C_bound(M, e, s) <= Cv + 1e-9
say("    spot check: for M = 2, 3 the bound at eta = 1e-3, 1e-5, 1e-7 (same s) is below the value at eta = 0.01")
C2q = math.ceil(C2v * 100) / 100
C3q = math.ceil(C3v * 100) / 100


# ------------------------------------------------------------------------------------------------ GL(2) forms
def gl2(res, C_M, power, lam0, Dlow_str, eps_hi):
    """Find gamma with: eta < gamma (1/2-D)^power  ==>  d_M(f) <= C_M eta <= Gamma' := C_M gamma eps_hi^power,
    lambda <= pi ((1+G')/(1-G'))^2 eps_hi <= lam0, and C_M eta <= threshold * lambda^power, where
    lambda >= (pi/2) ((1-G')/(1+G'))^2 (1/2 - D) (Prop. limit(b)).  threshold = c_0' (C^2, power 2) or Gamma_3 (C^3, power 1)."""
    thr = I(res['c0p']) if power == 2 else I(res['G3'])
    pi = iv.pi
    g = lo(thr * (pi / 2) ** power) / C_M
    for _ in range(200):
        g = float('%.3g' % (g * 0.995))
        Gp = I(C_M) * I(g) * I(eps_hi) ** power
        ratio = ((1 - Gp) / (1 + Gp)) ** 2
        need = I(C_M) * I(g)                                     # C_M eta / (1/2-D)^power  <  need
        have = thr * ((pi / 2) * ratio) ** power                  # threshold * (lambda/(1/2-D))^power  >=  have
        lam_max = pi * (1 / ratio) * I(eps_hi)
        ok = hi(need) <= lo(have) and hi(lam_max) <= lam0 and hi(Gp) <= 0.01
        if ok:
            break
    say("    C^%d form: gamma_%d = %.3g : C_%d gamma = %.4e <= threshold (pi/2 ratio)^%d = %.4e ; Gamma' <= %.2e ; "
        "lambda <= %.5f <= %s (D > %s) : %s"
        % (2 if power == 2 else 3, 2 if power == 2 else 3, g, 2 if power == 2 else 3, hi(need), power, lo(have),
           hi(Gp), hi(lam_max), lam0, Dlow_str, ok))
    assert ok
    return g


say("=" * 100)
say("GL(2) forms (Theorems D.8(b), D.9(b)); 1/2 - D < eps with eps = 1/9 (lambda_0 = 2/5) resp. 0.152 (lambda_0 = 1/2)")
say("  lambda_0 = 2/5, D in (7/18, 1/2):")
g2_4 = gl2(res4, C2q, 2, 0.4, "7/18", 1 / 9)
g3_4 = gl2(res4, C3q, 1, 0.4, "7/18", 1 / 9)
say("  lambda_0 = 1/2, D in (0.348, 1/2):")
g2_5 = gl2(res5, C2q, 2, 0.5, "0.348", 0.152)
g3_5 = gl2(res5, C3q, 1, 0.5, "0.348", 0.152)

say("=" * 100)
say("Summary (lambda_0 = 2/5):  C_E3' <= %s  C_E4' <= %s  C_A'' <= %s  Gamma_3 = %.4g  C_2 <= %s  C_3 <= %s  gamma_2 = %.3g  gamma_3 = %.3g"
    % (rup(res4['CE3p'], 4), rup(res4['CE4p'], 4), rup(res4['CA'], 2), res4['G3'], C2q, C3q, g2_4, g3_4))
say("Summary (lambda_0 = 1/2):  C_E3' <= %s  C_E4' <= %s  C_A'' <= %s  Gamma_3 = %.4g  gamma_2 = %.3g  gamma_3 = %.3g"
    % (rup(res5['CE3p'], 4), rup(res5['CE4p'], 4), rup(res5['CA'], 2), res5['G3'], g2_5, g3_5))
say("all checks passed")
open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
