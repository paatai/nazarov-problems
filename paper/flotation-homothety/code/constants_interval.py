"""Interval-arithmetic certification of every numerical constant in blind_reconstruction_D.md.

mpmath.iv (outward rounding), 40 digits.  Every printed upper bound is the right endpoint of an interval
enclosure, every lower bound the left endpoint.  Sections:
  A. standing constants of the paper (Section ss:setup, Table tab:constants), recomputed;
  B. the new C^3 constants C'_E3, C'_E4 (R2), via the coefficient bounds of Sections 3.2-3.3 of the write-up;
  C. the C^3 expansion step (Prop A'), C'_A, and Gamma_3 (R3 normalised form);
  D. normalisation constants C_2, C_3 from formula (normconst) of Lemma lem:normalise (Step 4), with
     Bell-polynomial recurrence, at the values of eta that occur;
  E. the GL(2) forms of R3 and R4 (claimed constants and the constants obtained here);
  F. sharpness constants c_1, c_2 of R2.
Run:  nice -n 10 python3 constants_interval.py  (writes constants_interval_output.txt).
"""
from mpmath import iv, mpf
from math import comb, factorial

iv.dps = 40
I = iv.mpf
PI = iv.pi
LINES = []


def out(s=""):
    print(s)
    LINES.append(s)


def up(x):
    return float(x.b) if hasattr(x, 'b') else float(x)


def lo(x):
    return float(x.a) if hasattr(x, 'a') else float(x)


def cosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def sinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def certify(cond, msg):
    # cond is a strict inequality between intervals evaluated as "a.b < b.a" by caller
    out(("  [OK]   " if cond else "  [FAIL] ") + msg)
    if not cond:
        raise SystemExit("certification failed: " + msg)


def lt(x, y):
    """x < y for all values of the enclosures."""
    xb = x.b if hasattr(x, 'b') else x
    ya = y.a if hasattr(y, 'a') else y
    return xb < ya


def acos_enclosure(c, lo_g=0.0, hi_g=1.5707963, it=200):
    """Enclosure of arccos(c), c an interval in (0,1), by bisection with interval cosines."""
    a, b = mpf(lo_g), mpf(hi_g)
    # want cos(gl) > c.b and cos(gh) < c.a  ->  gl < arccos(c) < gh
    gl, gh = a, b
    for _ in range(it):
        m = (gl + gh) / 2
        cm = iv.cos(I(m))
        if cm.a > c.b:
            gl = m
        elif cm.b < c.a:
            gh = m
        else:
            break
    return I([gl, gh])


# ---------------------------------------------------------------------------------------------
def standing(lam0):
    eta0 = I(1) / 100
    hp = 1 + eta0
    hm = 1 - eta0
    rp, rm = hp, hm
    Rx = iv.sqrt(hp ** 2 + eta0 ** 2)
    u0 = lam0 * hp
    Cp = u0 + eta0
    Sm = iv.sqrt(1 - Cp ** 2)
    kS = Cp / Sm
    Fm = hm ** 2
    Fp = hp * Rx
    Qm = Fm ** 3 / (rp * hp ** 3)
    Qp = Fp ** 3 / (rm * hm ** 3)
    xi0 = 1 / (rm * Sm ** 3)
    xi1 = rm ** -2 * Sm ** -3 + eta0 * rm ** -3 * Sm ** -4 + 3 * Cp * rm ** -2 * Sm ** -5
    CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
    # Lemma defect: C_* with r = h_-, R = R_x
    r, R = hm, Rx
    g0 = acos_enclosure(r / R)
    c1 = iv.sin(2 * I(g0.b)) / (2 * I(g0.b))  # sinc decreasing on (0, pi): lower bound for c1
    Lphi = R ** 2 / (rm * r)
    Cstar = R * rp * Lphi ** 2 / (2 * c1 ** 2 * r ** 4)
    # Lemma stability
    sig0 = iv.sqrt((PI ** 2 / 12 - I(11) / 16) / 8)
    sig1 = iv.sqrt(I(3) / 8 + 4 * sig0 ** 2)
    stot = 4 + 5 * sig0 + sig1
    cnl = 6 + 4 * eta0 + eta0 ** 2
    CS = stot / (1 - stot * cnl * eta0)
    dmax = (PI / 2) * CE2 * lam0 ** 2 * eta0 / Fm
    kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
    return dict(eta0=eta0, hp=hp, hm=hm, rp=rp, rm=rm, Rx=Rx, u0=u0, Cp=Cp, Sm=Sm, kS=kS, Fm=Fm, Fp=Fp,
                Qm=Qm, Qp=Qp, xi0=xi0, xi1=xi1, CE2=CE2, Cstar=Cstar, CS=CS, dmax=dmax, kap3=kap3, lam0=lam0)


def new_c3_constants(c):
    eta0, hp, rm, Sm, Cp, xi0, lam0, u0 = c['eta0'], c['hp'], c['rm'], c['Sm'], c['Cp'], c['xi0'], c['lam0'], c['u0']
    # sup over the box of the coefficient functions (all monotone: maximal at P = r_-, S = S_-, |C| = C_+)
    k_lin3 = 1 / (rm * Sm ** 2)                 # 1/(P S^2)
    k_lin2 = Cp / (rm * Sm ** 3)                # |C|/(P S^3)
    k_q1 = 2 / (rm ** 2 * Sm ** 3)              # 2/(P^2 S^3)    (times |P1||U|)
    k_q2 = 1 / (rm ** 3 * Sm ** 4)              # 1/(P^3 S^4)    (times |P1| U^2)
    k_q3 = 3 * Cp / (rm ** 2 * Sm ** 5)         # 3|C|/(P^2 S^5) (times U^2)
    # |Z_thth| <= a3*z3 + a2*z2 + a1*z1  (a_j = ||f^(j)||)
    z3 = k_lin3 + k_q1 * eta0 + k_q2 * eta0 ** 2
    z2 = k_lin2 + k_q3 * eta0
    z1 = k_q1 * eta0 + k_q2 * eta0 ** 2 + k_q3 * eta0
    # ||lam^2 E''|| / lam <= sum_j c_j a_j
    c3 = hp ** 2 / 2 * z3
    c2 = (lam0 * hp ** 2 * xi0 + hp ** 2 * z2) / 2
    c1 = (2 * eta0 * lam0 * hp * xi0 + 4 * xi0 * hp * eta0 + hp ** 2 * z1) / 2
    CE3p = max([c1, c2, c3], key=lambda x: x.b)
    # (E4'): D3 <= p3 (a1 + a3) + p2 (a0 + a2) + p1 (C_+ a0 + a1)
    p3 = 1 / (rm ** 3 * Sm ** 4)
    p2 = 3 * (Cp / Sm ** 5) * (1 + rm) / rm ** 2
    p1 = 3 * (1 / Sm ** 4 + 5 * Cp ** 2 / Sm ** 6) / Sm
    mB = 3 * (1 - u0 ** 2) ** (-I(5) / 2)
    w = hp ** 4 / 12
    e0 = w * (p2 + Cp * p1 + mB * lam0)
    e1 = w * (p3 + p1)
    e2 = w * p2
    e3 = w * p3
    CE4p = max([e0, e1, e2, e3], key=lambda x: x.b)
    return dict(z3=z3, z2=z2, z1=z1, c3=c3, c2=c2, c1=c1, CE3p=CE3p, p3=p3, p2=p2, p1=p1, mB=mB,
                e0=e0, e1=e1, e2=e2, e3=e3, CE4p=CE4p)


def prop_A_prime(c, n, CE3p=None, CE4p=None):
    CE3p = n['CE3p'] if CE3p is None else CE3p
    CE4p = n['CE4p'] if CE4p is None else CE4p
    eta0, hp, rm, lam0 = c['eta0'], c['hp'], c['rm'], c['lam0']
    CE2, Cstar, Fm, Fp, Qm, Qp, kap3, dmax, CS = (c[k] for k in ['CE2', 'Cstar', 'Fm', 'Fp', 'Qm', 'Qp', 'kap3', 'dmax', 'CS'])
    A1 = 6 * (Cstar * CE2 ** 2 * eta0 * lam0 + CE4p)
    E1 = (2 * hp * lam0 ** 3 * CE2 ** 2 * eta0 + hp * Fp * CE3p + 2 * eta0 * Fp * lam0 * CE2) / (Fm ** 2 * rm)
    A2 = Fp ** 2 * (kap3 * (PI / 2) * CE2 * lam0 / Fm + (1 + kap3 * dmax) * E1)
    A3 = (A2 + Qp * A1) / (Qm + Fm)
    A4 = (3 * Fp ** 2 * (PI / 2) * CE2 * lam0 + Fp ** 2 * A3) / Qm
    CA = CS * A4
    return dict(A1=A1, E1=E1, A2=A2, A3=A3, A4=A4, CA=CA)


# ---------------------------------------------------------------------------------------------
def bell_table(xs, M):
    """B[n][k] = B_{n,k}(x_1..x_{n-k+1}) for 0<=k<=n<=M; xs[j] = x_j (1-indexed list with xs[0] unused)."""
    B = [[I(0) for _ in range(M + 1)] for _ in range(M + 1)]
    B[0][0] = I(1)
    for n in range(1, M + 1):
        for k in range(1, n + 1):
            s = I(0)
            for i in range(1, n - k + 2):
                s += comb(n - 1, i - 1) * xs[i] * B[n - i][k - 1]
            B[n][k] = s
    return B


def normconst(M, eta, s):
    """Right-hand side of (normconst) divided by eta, with nu = 3 eta; returns (C_M, W_s)."""
    eta = I(eta)
    s = I(s)
    nu = 3 * eta
    W0 = (cosh(2 * nu) - 1) + sinh(2 * nu)
    Ws = (cosh(2 * nu) - 1) + sinh(2 * nu) * cosh(s)
    if not lt(Ws, I(1)):
        return None, Ws
    Ma = Ws / (1 + iv.sqrt(1 - Ws))
    Mt = Ws / (1 - Ws)
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Mt0 = W0 / (1 - W0)
    alpha = [1 + Ma0] + [factorial(j) * Ma / (s / 2) ** j for j in range(1, M + 1)]
    xs = [None, 1 + Mt0] + [factorial(j) * Mt / (s / 2) ** j for j in range(1, M)]
    # xs[j+1] = j! Mt/(s/2)^j for j>=1  -> xs index j+1
    B = bell_table(xs, M)
    betaM = max([sum([B[nn][k] for nn in range(k, M + 1)], I(0)) for k in range(0, M + 1)], key=lambda x: x.b)
    LM = max([sum([comb(nn, k) * alpha[nn - k] for nn in range(k, M + 1)], I(0)) for k in range(0, M + 1)], key=lambda x: x.b)
    AM = Ma0 + sum(alpha[1:], I(0))
    m0 = Ma0 + (1 + Ma0) * eta
    bound = (AM + LM * betaM * eta + m0) / (1 - m0)
    return bound / eta, Ws


def best_s(M, eta, grid=None):
    grid = grid or [1.0 + 0.01 * i for i in range(0, 251)]
    best = None
    for s in grid:
        C, Ws = normconst(M, eta, s)
        if C is None:
            continue
        if best is None or C.b < best[1].b:
            best = (s, C)
    return best


# ---------------------------------------------------------------------------------------------
def main():
    out("Interval certification for blind_reconstruction_D.md (mpmath.iv, 40 digits, outward rounding)")
    out("=" * 100)
    for tag, lam0 in [('2/5', I(2) / 5), ('1/2', I(1) / 2)]:
        is25 = (tag == '2/5')
        out(f"\n##### lambda_0 = {tag} #####")
        c = standing(lam0)
        out("A. standing constants (recomputed; paper's Table values in brackets for lambda_0 = 2/5)")
        for k, ref in [('u0', '0.404'), ('Cp', '0.414'), ('Sm', '>=0.91027'), ('kS', '0.45481'), ('Rx', '<=1.01005'),
                       ('Fm', '0.9801'), ('Fp', '<=1.02015'), ('Qm', '>=0.90474'), ('Qp', '<=1.10523'),
                       ('xi0', '1.3392'), ('xi1', '3.3954'), ('CE2', '1.2662'), ('Cstar', '<=0.6069'),
                       ('CS', '<=7.8273'), ('dmax', '0.0033'), ('kap3', '4.0229')]:
            v = c[k]
            out(f"  {k:6s} in [{lo(v):.6f}, {up(v):.6f}]   [{ref}]")
        n = new_c3_constants(c)
        out("B. new C^3 constants (R2)")
        out(f"  |Z_thth| <= z3 a3 + z2 a2 + z1 a1 with z3 <= {up(n['z3']):.6f}, z2 <= {up(n['z2']):.6f}, z1 <= {up(n['z1']):.6f}")
        out(f"  (E3'): ||lam^2 E''|| <= lam (c3 a3 + c2 a2 + c1 a1),  c3 <= {up(n['c3']):.6f}, c2 <= {up(n['c2']):.6f}, c1 <= {up(n['c1']):.6f}")
        out(f"         C'_E3 = max c_j <= {up(n['CE3p']):.6f}")
        out(f"  (E4'): osc(E - Psi2) <= lam (e3 a3 + e2 a2 + e1 a1 + e0 a0), e3 <= {up(n['e3']):.6f}, e2 <= {up(n['e2']):.6f},"
            f" e1 <= {up(n['e1']):.6f}, e0 <= {up(n['e0']):.6f}")
        out(f"         p3 <= {up(n['p3']):.6f}, p2 <= {up(n['p2']):.6f}, p1 <= {up(n['p1']):.6f}, m_B <= {up(n['mB']):.6f}")
        out(f"         C'_E4 = max e_j <= {up(n['CE4p']):.6f}")
        if is25:
            certify(lt(n['CE3p'], I('1.635')), "C'_E3 < 1.635 (claimed constant of R2 for (E3))")
            certify(lt(n['CE4p'], I('1.703')), "C'_E4 < 1.703 (claimed constant of R2 for (E4))")
        pa = prop_A_prime(c, n)
        out("C. expansion step at C^3 (Prop A'): d2 <= C'_A lam d3")
        for k in ['A1', 'E1', 'A2', 'A3', 'A4', 'CA']:
            out(f"  {k:3s} <= {up(pa[k]):.5f}")
        c0p = I('0.026') if is25 else I('0.02173')
        G3 = c0p / pa['CA']
        out(f"  Gamma_3 := c0'/C'_A >= {lo(G3):.6e}  (c0' = {'0.026' if is25 else '0.02173'})")
        if is25:
            certify(lt(pa['CA'] * I('2.58e-4'), c0p), "C'_A * 2.58e-4 < 0.026 (claimed normalised R3 constant)")
            certify(lt(pa['CA'] * I('3.5e-4'), c0p), "C'_A * 3.5e-4 < 0.026 (constant obtained here)")
            # claimed (E3),(E4) constants plugged in instead of ours
            pa2 = prop_A_prime(c, n, CE3p=I('1.635'), CE4p=I('1.703'))
            out(f"  with the claimed C'_E3 = 1.635, C'_E4 = 1.703 instead: C'_A <= {up(pa2['CA']):.4f};"
                f" C'_A * 2.58e-4 <= {up(pa2['CA'] * I('2.58e-4')):.9f}")
            certify(lt(pa2['CA'] * I('2.58e-4'), c0p), "claimed chain closes: C'_A(1.635, 1.703) * 2.58e-4 < 0.026")
        STORE[tag] = (c, n, pa, G3)

    # D. normalisation constants
    out("\nD. normalisation constants from (normconst) (eta * nondecreasing function of eta; nu = 3 eta)")
    NC = {}
    for (M, eta, label) in [(2, '1.7e-5', 'R4 claimed: eta < 1.37e-3/81'), (2, '1.9e-5', 'R4 here: eta < 1.5e-3/81'),
                            (3, '4.0e-7', 'R3 claimed: eta < 3.3e-6/9'), (3, '6.0e-7', 'R3 here: eta < 5.3e-6/9'),
                            (2, '0.01', 'eta = 0.01'), (3, '0.01', 'eta = 0.01'), (4, '0.01', 'eta = 0.01 (paper: C_4 <= 357.6)')]:
        s, C = best_s(M, eta)
        out(f"  M={M}, eta<={eta:7s}, best s on grid = {s:.2f}: C_M <= {up(C):.4f}   ({label})")
        NC[(M, eta)] = C
    C4p, _ = normconst(4, '0.01', 2.65)
    out(f"  check against the paper: M=4, eta=0.01, s=2.65: C_4 <= {up(C4p):.4f} (paper: 357.5728)")

    # E. GL(2) forms
    c, n, pa, G3 = STORE['2/5']
    c0p = I('0.026')
    out("\nE. GL(2) forms (lambda_0 = 2/5; D in (7/18, 1/2) gives lam <= pi (R/r)^2 (1/2 - D) < 0.35)")

    def rr_ratio(d0):
        return (1 + d0) / (1 - d0)

    # R4, claimed gamma_2 = 1.37e-3
    for g2s, etas in [('1.37e-3', '1.7e-5'), ('1.5e-3', '1.9e-5')]:
        g2 = I(g2s)
        etab = g2 / 81
        certify(lt(etab, I(etas)), f"R4: eta < gamma_2/81 = {up(etab):.3e} <= {etas}")
        C2 = NC[(2, etas)]
        d0 = C2 * I(etas)
        q = rr_ratio(d0)
        lhs = C2 * g2 * 4 / PI ** 2 * q ** 4
        out(f"  R4 with gamma_2 = {g2s}: d2 <= C_2 eta < C_2 gamma_2 (1/2-D)^2 <= C_2 gamma_2 (4/pi^2)(R/r)^4 lam^2 = {up(lhs):.6f} lam^2")
        certify(lt(lhs, c0p), f"R4 with gamma_2 = {g2s}: C_2 gamma_2 (4/pi^2)(R/r)^4 < 0.026 = c0'")
        lamb = PI * q ** 2 / 9
        certify(lt(lamb, I('0.4')), f"R4: lam < pi (R/r)^2 / 9 = {up(lamb):.5f} < 2/5")
    # R3, claimed gamma_3 = 3.3e-6 with Gamma_3 = 2.58e-4 ; here gamma_3 = 5.3e-6 with Gamma_3 = 3.5e-4
    for g3s, etas, G3s in [('3.3e-6', '4.0e-7', '2.58e-4'), ('5.3e-6', '6.0e-7', '3.5e-4')]:
        g3 = I(g3s)
        etab = g3 / 9
        certify(lt(etab, I(etas)), f"R3: eta < gamma_3/9 = {up(etab):.3e} <= {etas}")
        C3 = NC[(3, etas)]
        d0 = C3 * I(etas)
        q = rr_ratio(d0)
        lhs = C3 * g3 * 2 / PI * q ** 2
        out(f"  R3 with gamma_3 = {g3s}: d3 <= C_3 eta < C_3 gamma_3 (1/2-D) <= C_3 gamma_3 (2/pi)(R/r)^2 lam = {up(lhs):.6e} lam")
        certify(lt(lhs, I(G3s)), f"R3 with gamma_3 = {g3s}: C_3 gamma_3 (2/pi)(R/r)^2 < Gamma_3 = {G3s}")
        certify(lt(I(G3s) * pa['CA'], c0p), f"R3 normalised: Gamma_3 * C'_A = {up(I(G3s) * pa['CA']):.6f} < 0.026")
        certify(lt(I(G3s) * I('0.4'), c['eta0']), f"R3: d3 <= Gamma_3 * 2/5 <= eta0 (so (SA) and d3 <= eta0 hold)")
        lamb = PI * q ** 2 / 9
        certify(lt(lamb, I('0.4')), f"R3: lam < pi (R/r)^2 / 9 = {up(lamb):.5f} < 2/5")

    # E'. the claimed GL(2) constants are what the constants C_M at eta = 0.01 give
    out("  how the claimed GL(2) constants arise: with C_2, C_3 evaluated at eta = 0.01 (valid, since C_M(eta) is nondecreasing)")
    C2b, C3b = NC[(2, '0.01')], NC[(3, '0.01')]
    q4 = rr_ratio(C2b * I('1.7e-5')) ** 4
    lhs2 = C2b * I('1.37e-3') * 4 / PI ** 2 * q4
    certify(lt(lhs2, c0p), f"R4 claimed with C_2(0.01): C_2 gamma_2 (4/pi^2)(R/r)^4 = {up(lhs2):.6f} < 0.026")
    q2 = rr_ratio(C3b * I('4.0e-7')) ** 2
    lhs3 = C3b * I('3.3e-6') * 2 / PI * q2
    certify(lt(lhs3, I('2.58e-4')), f"R3 claimed with C_3(0.01): C_3 gamma_3 (2/pi)(R/r)^2 = {up(lhs3):.6e} < 2.58e-4")
    out(f"  largest admissible gamma_2 with C_2(0.01): {lo(c0p * PI ** 2 / (4 * C2b * q4)):.5e};"
        f" with C_2(1.9e-5): {lo(c0p * PI ** 2 / (4 * NC[(2, '1.9e-5')] * rr_ratio(NC[(2, '1.9e-5')] * I('1.9e-5')) ** 4)):.5e}")

    # F. sharpness constants
    out("\nF. sharpness constants (R2), for every lam in (0, 2/5]")
    # (E3): k = 4 ceil(1/(2 lam)) >= 8, k lam < 2 + 4 lam <= 3.6, |m_k - 2| >= 1/2
    tail8 = 1 + I(1) / 8 + I(1) / 64 + I(1) / 512
    c1s = 1 / (2 * I('3.6') * tail8)
    out(f"  c_1 = 1/(2 * 3.6 * (1 + 1/8 + 1/64 + 1/512)) >= {lo(c1s):.5f}")
    # (E4): k = 4 ceil(1/lam) >= 12, k lam in [4, 5.6), n_k >= sqrt(1 - 0.16) + 5/12
    nmin = iv.sqrt(1 - I('0.16')) + I(5) / 12
    tail12 = 1 + I(1) / 12 + I(1) / 144 + I(1) / 1728
    c2s = 2 * nmin / (I('5.6') ** 3 * tail12)
    out(f"  n_k >= {lo(nmin):.5f};  c_2 = 2 n_min / (5.6^3 (1 + 1/12 + 1/144 + 1/1728)) >= {lo(c2s):.5f}")

    with open(__file__.replace('.py', '_output.txt'), 'w') as fh:
        fh.write("\n".join(LINES) + "\n")


STORE = {}
if __name__ == '__main__':
    main()
