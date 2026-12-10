"""Hostile audit D: independent interval re-certification of the constants of constructor_D.md (Lemmas D.4-D.6,
Prop. D.7, Thms D.8-D.9).  Written without reusing code_D.

Differences from code_D/constants_D.py:
  * the lower end A of I_alpha = [arccos C_+, pi - arccos C_+] is not obtained from an arccos evaluation: a float
    candidate A is accepted only if interval cos(A) > C_+ (cos is decreasing on [0, pi]);
  * c_11' is enclosed on 3000 alpha-cells x 8 P-cells (code_D: 400 alpha-cells, P not subdivided), and the exact
    suprema are also given from the monotonicity argument (extremal point P = rho_-, |P1| = eta_0, alpha = A);
  * the paper's certified table values are used for xi_1, C_*, C_S, M_4^B (code_D recomputes them);
    M_4^B is also recomputed from its closed form, to check the table entry;
  * the normalisation constants C_2, C_3 use incomplete Bell polynomials expanded by sympy (code_D: recurrence).
mpmath iv, 50 digits, outward rounding.
"""
import math
import sympy as sp
from mpmath import iv, mpf, mp

iv.dps = 50
out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def I(x):
    return iv.mpf(x)


def hi(x):
    return mpf(x.b)


def lo(x):
    return mpf(x.a)


def up(x, nd):
    return math.ceil(float(hi(x)) * 10 ** nd * (1 + 1e-12)) / 10 ** nd


def dn(x, nd):
    return math.floor(float(lo(x)) * 10 ** nd * (1 - 1e-12)) / 10 ** nd


def amax(x):
    return max(abs(mpf(x.a)), abs(mpf(x.b)))


TABLE = {0.4: dict(xi1='3.3954', Cstar='0.6069', CS='7.8273', M4B='18.503', c0p='0.026'),
         0.5: dict(xi1='5.0453', Cstar='0.6069', CS='7.8273', M4B='33.965', c0p='0.02173')}
CLAIM = {0.4: dict(V0=2.6058, CE3=1.6348, sP=4.2245, sP1=1.5011, sA=9.2884, c11=15.9295, CE4=1.7023, A1=10.2369,
                   E1=1.7842, A2=5.2792, A3=8.8036, A4=12.8717, CA=100.75, G3=2.58e-4),
         0.5: dict(V0=3.0451, CE3=2.0027, sP=7.0782, sP1=1.9090, sA=16.2878, c11=27.9884, CE4=3.1634, A1=19.0321,
                   E1=2.1954, A2=8.0328, A3=15.4217, A4=22.3043, CA=174.59, G3=1.244e-4)}


def check(name, val, claim, upper=True):
    ok = (hi(val) <= claim) if upper else (lo(val) >= claim)
    say("   %-10s enclosure [%.8f, %.8f]   claimed %s %s : %s" % (name, float(lo(val)), float(hi(val)),
                                                               '<=' if upper else '>=', claim, 'OK' if ok else 'FAIL'))
    return ok


def run(lam0):
    T, Cl = TABLE[lam0], CLAIM[lam0]
    say("=" * 100)
    say("lambda_0 = %s" % lam0)
    eta, lam = I('0.01'), I(str(lam0))
    hp, hm = 1 + eta, 1 - eta
    rp, rm = hp, hm
    u0 = lam * hp
    Cp = u0 + eta
    Sm = iv.sqrt(1 - Cp ** 2)
    Rx = iv.sqrt(hp ** 2 + eta ** 2)
    Fm, Fp = hm ** 2, hp * Rx
    Qm, Qp = Fm ** 3 / (rp * hp ** 3), Fp ** 3 / (rm * hm ** 3)
    xi0 = 1 / (rm * Sm ** 3)
    xi1, Cstar, CS, M4Bt = I(T['xi1']), I(T['Cstar']), I(T['CS']), I(T['M4B'])
    M4B = 6 * (1 + 4 * u0 ** 2) / (1 - u0 ** 2) ** 3 / iv.sqrt(1 - u0 ** 2)
    say("   S_- in [%.7f,%.7f]  C_+ = %.4f  xi_0 <= %.5f  F_- = %.5f  F_+ <= %.6f  Q_- >= %.6f  Q_+ <= %.6f"
        % (lo(Sm), hi(Sm), hi(Cp), hi(xi0), lo(Fm), hi(Fp), lo(Qm), hi(Qp)))
    say("   M_4^B closed form 6(1+4u0^2)(1-u0^2)^(-7/2) in [%.7f, %.7f]; paper table %s : %s"
        % (lo(M4B), hi(M4B), T['M4B'], 'OK' if hi(M4B) <= mpf(T['M4B']) else 'table value too small'))
    M4B = I([min(lo(M4B), lo(M4Bt)), max(hi(M4B), hi(M4Bt))])      # use the larger of the two
    CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
    say("   C_E2 = h+^2 xi0/2 + h+^3 xi1/6 <= %.6f" % hi(CE2))
    ok = True
    # ---- Lemma D.4
    V0 = (1 / (rm * Sm ** 2) + 1 / (rm * Sm ** 3) + 2 * eta / (rm ** 2 * Sm ** 3) + eta ** 2 / (rm ** 3 * Sm ** 4)
          + 3 * eta * Cp / (rm ** 2 * Sm ** 5))
    ok &= check('V_0', V0, Cl['V0'])
    # ---- Lemma D.5
    terms = [lam * xi0 * hp ** 2 / 2, 2 * hp * eta * xi0, lam * hp * xi0 * eta, hp ** 2 * V0 / 2]
    CE3 = sum(terms[1:], terms[0])
    say("   C_E3' terms: " + ", ".join("%.6f" % hi(t) for t in terms))
    ok &= check("C_E3'", CE3, Cl['CE3'])
    # ---- Lemma D.6: certified lower end of I_alpha without arccos
    A = mpf(math.acos(float(hi(Cp)))) - mpf('1e-15')
    assert lo(iv.cos(I(A))) > hi(Cp), "A not below arccos C_+"
    B = hi(iv.pi - I(A))
    Na, Np = 3000, 8
    Pl, Pr = lo(rm), hi(rp)
    P1 = I([-hi(eta), hi(eta)])
    sP = sP1 = sA = mpf(0)
    edges = [I(A) + (I(B) - I(A)) * i / Na for i in range(Na + 1)]
    pedges = [I(Pl) + (I(Pr) - I(Pl)) * j / Np for j in range(Np + 1)]
    for i in range(Na):
        al = I([lo(edges[i]), hi(edges[i + 1])])
        S, C = iv.sin(al), iv.cos(al)
        for j in range(Np):
            P = I([lo(pedges[j]), hi(pedges[j + 1])])
            sP = max(sP, amax((3 * P1 * S + 6 * P * C) / (P ** 4 * S ** 5)))
            sP1 = max(sP1, amax(-1 / (P ** 3 * S ** 4)))
            sA = max(sA, amax((4 * P1 * S * C + 3 * P * S ** 2 + 15 * P * C ** 2) / (P ** 3 * S ** 6)))
    # coverage: cells overlap at shared interval edges; first cell starts at A, last ends at >= B
    assert lo(edges[0]) <= A and hi(edges[-1]) >= B
    sP, sP1, sA = I(sP), I(sP1), I(sA)
    ok &= check('sup|g_P|', sP, Cl['sP'])
    ok &= check('sup|g_P1|', sP1, Cl['sP1'])
    ok &= check('sup|g_a|', sA, Cl['sA'])
    # exact suprema (monotone in P, |P1|, |C| at fixed sign; extremal at P = rho_-, |P1| = eta, |C| = C_+, S = S_-)
    eP = (3 * eta * Sm + 6 * rm * Cp) / (rm ** 4 * Sm ** 5)
    eP1 = 1 / (rm ** 3 * Sm ** 4)
    eA = (4 * eta * Sm * Cp + 3 * rm * Sm ** 2 + 15 * rm * Cp ** 2) / (rm ** 3 * Sm ** 6)
    say("   exact suprema (endpoint formula): %.5f, %.5f, %.5f -> c_11' (exact) ~ %.4f"
        % (hi(eP), hi(eP1), hi(eA), hi(eP + eP1 + eA / Sm)))
    c11 = sP + sP1 + sA / Sm
    ok &= check("c_11'", c11, Cl['c11'])
    CE4 = 2 * hp ** 4 * (c11 / 24 + lam * M4B / 48)
    ok &= check("C_E4'", CE4, Cl['CE4'])
    # ---- Prop D.7
    pi = iv.pi
    A1 = 6 * (Cstar * CE2 ** 2 * lam * eta + CE4)
    E1 = (2 * hp * lam ** 3 * CE2 ** 2 * eta + hp * Fp * CE3 + 2 * lam * Fp * CE2 * eta) / (Fm ** 2 * rm)
    dmax = (pi / 2) * CE2 * lam ** 2 * eta / Fm
    k3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
    A2 = Fp ** 2 * (k3 * (pi / 2) * CE2 * lam / Fm + (1 + k3 * dmax) * E1)
    A3 = (A2 + Qp * A1) / (Qm + Fm)
    A4 = (3 * Fp ** 2 * (pi / 2) * CE2 * lam + Fp ** 2 * A3) / Qm
    CA = CS * A4
    say("   delta_max <= %.6f  kappa_3 <= %.5f" % (hi(dmax), hi(k3)))
    for nm, v in (("A_1'", A1), ("E_1'", E1), ("A_2'", A2), ("A_3'", A3), ("A_4'", A4), ("C_A''", CA)):
        ok &= check(nm, v, Cl[nm.replace("'", '').replace('_', '')] if nm != "C_A''" else Cl['CA'])
    G3 = I(T['c0p']) / CA
    say("   Gamma_3 = c_0'/C_A'' >= %.7e ; quoted %.4g : %s" % (lo(G3), Cl['G3'], 'OK' if lo(G3) >= Cl['G3'] else 'FAIL'))
    ok &= lo(G3) >= Cl['G3']
    # with the code_D-recomputed (smaller) inputs the chain is a bit tighter; the paper-table inputs suffice here
    return ok, dict(c0p=T['c0p'], G3=Cl['G3'])


# --------------------------------------------------------------------------------------------- normalisation
xs = sp.symbols('x1:12')
_terms = {}


def bell_iv(n, k, xv):
    if n == 0 and k == 0:
        return I(1)
    if k == 0 or k > n:
        return I(0)
    if (n, k) not in _terms:
        _terms[(n, k)] = sp.Poly(sp.bell(n, k, xs[:n - k + 1]), *xs[:n - k + 1]).terms()
    tot = I(0)
    for mon, coef in _terms[(n, k)]:
        t = I(int(coef))
        for e, x in zip(mon, xv[1:n - k + 2]):
            if e:
                t = t * x ** e
        tot += t
    return tot


def Cbound(M, eta, s):
    eta, s = I(eta), I(s)
    nu = 3 * eta
    e2, em2 = iv.exp(2 * nu), iv.exp(-2 * nu)
    ch, sh = (e2 + em2) / 2, (e2 - em2) / 2
    W0 = (ch - 1) + sh
    Ws = (ch - 1) + sh * (iv.exp(s) + iv.exp(-s)) / 2
    if hi(Ws) >= 1:
        return None
    Ma, Mt = Ws / (1 + iv.sqrt(1 - Ws)), Ws / (1 - Ws)
    Ma0, Mt0 = W0 / (1 + iv.sqrt(1 - W0)), W0 / (1 - W0)
    r = s / 2
    alpha = [1 + Ma0] + [math.factorial(j) * Ma / r ** j for j in range(1, M + 1)]
    x = [None, 1 + Mt0] + [math.factorial(j) * Mt / r ** j for j in range(1, M)]   # x_{j+1} = j! M_t/(s/2)^j
    betaM = max((sum((bell_iv(n, k, x) for n in range(k, M + 1)), I(0)) for k in range(M + 1)), key=hi)
    LM = max((sum((math.comb(n, k) * alpha[n - k] for n in range(k, M + 1)), I(0)) for k in range(M + 1)), key=hi)
    AM = Ma0 + sum(alpha[1:], I(0))
    m0 = Ma0 + (1 + Ma0) * eta
    return (AM + LM * betaM * eta + m0) / (1 - m0) / eta


def bestC(M):
    iv.dps = 20
    best = None
    for i in range(1, 400):
        s = 0.01 * i
        v = Cbound(M, '0.01', str(s))
        if v is not None and (best is None or hi(v) < best[0]):
            best = (hi(v), s)
    iv.dps = 50
    s = best[1]
    return Cbound(M, '0.01', str(s)), s


ok_all = True
res = {}
for l0 in (0.4, 0.5):
    o, r = run(l0)
    ok_all &= o
    res[l0] = r

say("=" * 100)
CM = {}
for M, claim in ((2, 46.50), (3, 122.24), (4, 357.6)):
    v, s = bestC(M)
    CM[M] = v
    mono = all(hi(Cbound(M, e, str(s))) <= hi(v) for e in ('0.008', '0.005', '0.001', '1e-4', '1e-6', '1e-9'))
    say("   C_%d <= %.4f at s = %.2f (claimed %s : %s); value at smaller eta below it: %s"
        % (M, hi(v), s, claim, 'OK' if hi(v) <= claim else 'FAIL', mono))
    ok_all &= hi(v) <= claim and mono
    if M in (2, 3):
        v2 = Cbound(M, '0.01', {2: '1.73', 3: '2.284'}[M])
        say("      at the constructor's s: C_%d <= %.4f" % (M, hi(v2)))

say("=" * 100)
say("GL(2) thresholds (Thm D.8(b), D.9(b) and (c)); C_M taken as the claimed rounded-up values 46.50, 122.24")


def gl2(M, gamma, thr, eps, lam0, power):
    pi = iv.pi
    C = I({2: '46.50', 3: '122.24'}[M])
    eps = I(eps)
    Gp = C * I(gamma) * eps ** power
    rR = (1 - Gp) / (1 + Gp)
    lam_max = pi * eps / rR ** 2
    need = C * I(gamma)
    have = I(thr) * ((pi / 2) * rR ** 2) ** power
    ok = hi(need) <= lo(have) and hi(lam_max) <= lam0 and hi(Gp) <= mpf('0.01') and hi(I(gamma) * eps ** power) <= mpf('0.01')
    say("   C^%d, gamma = %s, 1/2-D < %s: Gamma' in [%.6e, %.6e]; lambda <= %.6f (<= %s); C_M gamma = %.6e <= %.6e : %s"
        % (M, gamma, eps if isinstance(eps, str) else '%.4f' % hi(eps), lo(Gp), hi(Gp), hi(lam_max), lam0, hi(need),
           lo(have), 'OK' if ok else 'FAIL'))
    return ok


ok_all &= gl2(3, '3.3e-6', '2.58e-4', I(1) / 9, 0.4, 1)
ok_all &= gl2(2, '1.37e-3', '0.026', I(1) / 9, 0.4, 2)
ok_all &= gl2(3, '1.59e-6', '1.244e-4', '0.152', 0.5, 1)
ok_all &= gl2(2, '1.14e-3', '0.02173', '0.152', 0.5, 2)
say("all independent checks passed: %s" % ok_all)
open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
