# Curated by Paata Ivanisvili
"""Independent rigorous evaluation (ball arithmetic, python-flint = arb) of the left sides of (Q0), (Q1), (Q2) of
constructor_A4.md, Section 4, at single points (rho, X).  Written from the text of constructor_A4.md (Sections 1, 2.4, 4)
and PLANAR_UPPER.md (Theorem U) only; no code of code_Q2/ or code_A4/ is used (from there only the numbers of the
certificate and of the table of L, and the order of the coefficients in the certificate file).

Functions used:
  U = bound (a) of Theorem U with one lambda in [0.3, 4] (a multiple of 1/1000) per phi-cell, valid because
      Sigma > 2A is proved at the larger end of the cell (Sigma - 2A decreases in |x|, PLANAR_UPPER 2.5); so U >= U_ex,
      the function of constructor_A4.md, 3.2, and N(z) computed with it is a lower bound of N(z) for U_ex.
  L = linear interpolation of code_Q2/lower_target_56.txt minus EL (EL = 0.06 is the L of Theorem 9/10).
N(z) = -(1/pi) int_0^pi W^+ (zhat)_- dphi with W = U - L is bounded from above (so N from below) by piecewise linear
interpolation in phi with explicit second-derivative errors; Fourier coefficients by the trapezoidal rule with an
aliasing bound from analyticity in |Im 2psi| <= ln 2.  (Q1): nodes in beta at a step of 1 degree plus the bound for
the second derivative in beta.  Every number printed is a rigorous lower bound at the given point.
"""
import sys, math
import numpy as np
from flint import arb, arb_mat, ctx

ctx.prec = 120
PI = arb.pi()
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'


def read_cert(fn):
    head, toks = None, []
    for line in open(fn):
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        if head is None:
            head = s.split()
            continue
        toks += s.split()
    assert head[0] == 'y'
    DH, J, DG, PY, PJ, EY, EJ = map(int, head[1:])
    x = [arb(t) for t in toks]                      # the exact decimals, enclosed in balls
    k = 0
    mu = x[k]; k += 1
    h = x[k:k + DH + 1]; k += DH + 1
    g = [[x[k + i * J + j] for j in range(J)] for i in range(DG + 1)]; k += (DG + 1) * J      # g[i][j]: y^i, j = 1..J
    P = [[x[k + i * (PJ + 1) + j] for j in range(PJ + 1)] for i in range(PY + 1)]; k += (PY + 1) * (PJ + 1)
    E = [[x[k + i * (EJ + 1) + j] for j in range(EJ + 1)] for i in range(EY + 1)]; k += (EY + 1) * (EJ + 1)
    assert k == len(x), (k, len(x))
    return dict(mu=mu, h=h, g=g, P=P, E=E, J=J)


def read_L(fn):
    r, v = [], []
    for line in open(fn):
        s = line.split()
        if not s or s[0].startswith('#'):
            continue
        r.append(s[0]); v.append(s[1])
    return [arb(a) for a in r], [arb(b) for b in v], [float(a) for a in r]


def _seg(Ltab, lo, hi):
    R, V, Rf = Ltab
    for i in range(len(Rf) - 1):
        if Rf[i] - 1e-9 <= lo and hi <= Rf[i + 1] + 1e-9:
            return i
    raise AssertionError('rho ball crosses a node of L: %r %r' % (lo, hi))


def L_of(rho, Ltab, EL):
    """linear interpolation of the table in rho (rho a ball inside one table interval, up to 1e-12)"""
    R, V, Rf = Ltab
    i = _seg(Ltab, float(rho.lower()), float(rho.upper()))
    return V[i] + (V[i + 1] - V[i]) * (rho - R[i]) / (R[i + 1] - R[i]) - EL + arb(0, 1e-7)       # 1e-9 overlap x slope < 1e-7


def L_slope(rho, Ltab):
    R, V, Rf = Ltab
    i = _seg(Ltab, float(rho.lower()), float(rho.upper()))
    return (V[i + 1] - V[i]) / (R[i + 1] - R[i])


# ---------------------------------------------------------------- planar upper bound (Theorem U)
_I0 = {}


def I0(lam):
    """lam * int_0^pi e^{lam sin m} sin m dm = lam sum_k lam^k B_k / k!, B_k = int_0^pi sin^{k+1}"""
    key = lam.mid().str(30)
    if key in _I0:
        return _I0[key]
    K = 90
    B = [arb(2), PI / 2]
    for k in range(2, K + 1):
        B.append(B[k - 2] * k / (k + 1))
    s, term = arb(0), arb(1)
    for k in range(K + 1):
        s += term * B[k]
        term = term * lam / (k + 1)
    # tail: B_k <= pi, sum_{k>K} lam^k/k! <= lam^{K+1}/(K+1)! / (1 - lam/(K+2))
    tail = PI * term / (1 - lam / (K + 2))           # term = lam^{K+1}/(K+1)! now
    s = s + arb(0, tail.upper())
    _I0[key] = lam * s
    return lam * s


def Jint(lam, t):
    """2 int_0^{sqrt t} sinh(lam tau/sqrt(1+tau^2)) dtau = 2 sum_j lam^{2j+1}/(2j+1)! A_j,
       A_j = int_1^P (1-p^-2)^j dp, P = sqrt(1+t); A_j = (2j A_{j-1} - P u^j)/(2j-1), u = 1-P^-2; 0 <= A_j <= P-1"""
    P = (1 + t).sqrt()
    u = t / (1 + t)
    A = P - 1
    Jm = 32
    s = arb(0)
    c = lam                                           # lam^{2j+1}/(2j+1)!
    uj = arb(1)
    for j in range(Jm + 1):
        if j > 0:
            uj = uj * u
            A = (2 * j * A - P * uj) / (2 * j - 1)
        s += c * A
        c = c * lam * lam / ((2 * j + 2) * (2 * j + 3))
    tail = (P - 1) * c / (1 - lam * lam / ((2 * Jm + 4) * (2 * Jm + 5)))
    s = s + arb(0, tail.abs_upper())
    return 2 * s


def Sigma(lam, t):
    return I0(lam) + Jint(lam, t)


def Aterm(lam, t):
    """A(lam, x) = |x| e^{lam |x|/sqrt(1+x^2)}, x^2 = t"""
    x = t.sqrt()
    return x * (lam * (t / (1 + t)).sqrt()).exp()


def Sser(theta, deriv=False):
    """S(theta) = sum theta^n/(2n+1)!  (or S'), theta >= 0 (upper bound for theta in a ball)"""
    N = 45
    s, term = arb(0), arb(1)
    if not deriv:
        for n in range(N + 1):
            s += term
            term = term * theta / ((2 * n + 2) * (2 * n + 3))
    else:
        term = arb(1) / 6                            # n = 1 coefficient: 1/3!
        for n in range(1, N + 1):
            s += n * term
            term = term * theta / ((2 * n + 2) * (2 * n + 3))
    tail = term * (N + 2) * 4                         # crude, the terms are tiny
    return s + arb(0, tail.abs_upper())


# float table for the choice of lambda (no part of the rigour: any lambda in [0.3,4] is admissible)
LAMS = np.round(np.arange(0.30, 4.0001, 0.01), 2)
TGRID = np.arange(0.0, 3.6001, 0.002)


def _build_table():
    xg, wg = np.polynomial.legendre.leggauss(64)
    m = (xg + 1) * np.pi / 2
    I0f = np.array([lam * np.sum(wg * np.exp(lam * np.sin(m)) * np.sin(m)) * np.pi / 2 for lam in LAMS])
    xs, ws = np.polynomial.legendre.leggauss(48)
    X = np.sqrt(TGRID)
    tau = (xs[None, :] + 1) * X[:, None] / 2                     # (nt, 48)
    fr = tau / np.sqrt(1 + tau ** 2)
    Sig = np.empty((len(TGRID), len(LAMS)))
    for il, lam in enumerate(LAMS):
        J = np.sum(ws[None, :] * np.sinh(lam * fr), axis=1) * X / 2
        Sig[:, il] = I0f[il] + 2 * J
    A = X[:, None] * np.exp(LAMS[None, :] * np.sqrt(TGRID / (1 + TGRID))[:, None])
    return Sig, A


SIGF, AF = _build_table()


def best_lambda(rho, t):
    it = min(len(TGRID) - 1, int(round(t / 0.002)))
    ok = SIGF[it] > 2 * AF[it] * 1.001
    b = np.where(ok, LAMS * np.pi - 2 * rho * np.log(SIGF[it]), np.inf)
    i = int(np.argmin(b))
    if not np.isfinite(b[i]):
        return None
    return int(round(LAMS[i] * 1000))


# ---------------------------------------------------------------- Fourier set-up
NS = 128                       # samples in theta = 2 psi
MM = 63                        # modes kept
ETA2 = 0.5                     # e^{-eta}, eta = ln 2
TH = [2 * PI * k / NS for k in range(NS)]
COS = [t.cos() for t in TH]
SIN = [t.sin() for t in TH]
C2 = [(1 + c) / 2 for c in COS]
S2 = [(1 - c) / 2 for c in COS]
SC = [s / 2 for s in SIN]

Dcos = arb_mat(MM + 1, NS)
Dsin = arb_mat(MM + 1, NS)
for k in range(NS):
    Dcos[0, k] = arb(1) / NS
    for m in range(1, MM + 1):
        Dcos[m, k] = 2 * (m * TH[k]).cos() / NS
        Dsin[m, k] = 2 * (m * TH[k]).sin() / NS


def phi_setup(nphi):
    ph = [PI * l / nphi for l in range(nphi + 1)]
    Ec = arb_mat(nphi + 1, MM + 1)
    Es = arb_mat(nphi + 1, MM + 1)
    for l in range(nphi + 1):
        for m in range(1, MM + 1):
            Ec[l, m] = m * (2 * m * ph[l]).cos()
            Es[l, m] = m * (2 * m * ph[l]).sin()
    return ph, Ec, Es


def alias_errors(B):
    """bounds, for a function bounded by B on |Im theta| <= ln 2: (error of each node value of zhat,
       error of the mean a_0, error added to sum 4 m^3 |a_m|)"""
    tot = arb(0)
    t3 = arb(0)
    for m in range(1, MM + 1):
        am = 2 * B * (arb(2) ** (-(NS + m)) + arb(2) ** (-(NS - m))) / (1 - arb(2) ** (-NS))
        tot += m * am
        t3 += 4 * m ** 3 * am
    M = MM + 1
    tot += 2 * B * arb(2) ** (-M) * 2 * (M + 1)                       # sum_{m>=M} m 2^-m = 2^-M 2(M+1)
    t3 += 8 * B * arb(2) ** (-M) * M ** 3 / (1 - (arb(1) / 2) * (1 + arb(1) / M) ** 3)
    a0 = 2 * B * arb(2) ** (-NS) / (1 - arb(2) ** (-NS))
    return arb(0, tot.upper()), arb(0, a0.upper()), t3.upper()


# ---------------------------------------------------------------- the functions of Section 2.4
def poly(c, y):
    s = arb(0)
    for i in reversed(range(len(c))):
        s = s * y + c[i]
    return s


def dpoly(c, y):
    s = arb(0)
    for i in reversed(range(1, len(c))):
        s = s * y + i * c[i]
    return s


def multipliers(ce, rho, X):
    y = rho.log()
    J = ce['J']
    h = poly(ce['h'], y); hp = dpoly(ce['h'], y)
    g = [poly([ce['g'][i][j] for i in range(len(ce['g']))], y) for j in range(J)]
    gp = [dpoly([ce['g'][i][j] for i in range(len(ce['g']))], y) for j in range(J)]
    u = X / (1 + X)
    du = 1 / ((1 + X) * (1 + X))

    def two(Mat):
        f = arb(0); fy = arb(0); fX = arb(0)
        for i in range(len(Mat)):
            for j in range(len(Mat[0])):
                c = Mat[i][j]
                f += c * y ** i * u ** j
                if i > 0:
                    fy += c * i * y ** (i - 1) * u ** j
                if j > 0:
                    fX += c * j * y ** i * u ** (j - 1) * du
        return f, fy, fX
    F, Fy, FX = two(ce['P'])
    e, ey, eX = two(ce['E'])
    return dict(y=y, h=h, hp=hp, g=g, gp=gp, F=F, Fy=Fy, FX=FX, e=e, ey=ey, eX=eX)


def sample_point(ce, mp, rho, X, c2, s2, sc):
    """the functions z0, ..., zd and the functions whose means enter l, at one value of theta (generic arithmetic)"""
    mu = ce['mu']; J = ce['J']
    h, hp, g, gp = mp['h'], mp['hp'], mp['g'], mp['gp']
    CC = 1 + X * c2
    C = CC.sqrt()
    iC = 1 / C
    iC3 = iC * iC * iC
    opC = 1 + C
    W0 = X * c2 / CC
    gsum0 = 0
    Gc = 0
    W0p = 1                                  # W0^{j-1}
    for j in range(1, J + 1):
        br = (2 * j + 1) - 2 * j * W0
        gsum0 = gsum0 + gp[j - 1] * c2 * W0p * W0 + g[j - 1] * c2 * W0p * br        # g_j' c2 W0^j + g_j gamma_j C^2
        Gc = Gc + g[j - 1] * c2 * W0p * br * (1 - W0)                               # g_j gamma_j
        W0p = W0p * W0
    z0o = -rho * s2 * iC + mu * rho * c2 / opC + gsum0
    z0 = z0o + (hp / 2 + 2 * h) * X * s2 * c2 - h / 2 * c2 * (1 + X * s2)
    return dict(z0=z0, z0o=z0o,
                z11=-arb(3) / 2 * h * s2 * c2 - Gc * c2,
                z22=-2 * rho * s2 * iC3 + h * (2 * s2 * c2 + c2 * c2 / 2) - Gc * s2,
                z12=sc * (-2 * rho * iC3 + h * (c2 - 2 * s2) - 2 * Gc),
                zd=-rho * c2 * (1 + C + CC) * iC3 / opC,
                mA=c2 * (C + 2) * iC / (opC * opC), mB=2 * iC / opC, mC=c2 * (2 * C + 1) * iC3 / (opC * opC),
                mD=s2 * iC3, mE=Gc * c2, mF=Gc * s2)


def samples(ce, mp, rho, X):
    """values at theta_k of z0, z11, z22, z12, zd and of the functions whose means enter l"""
    out = {k: [] for k in ('z0', 'z0o', 'z11', 'z22', 'z12', 'zd', 'mA', 'mB', 'mC', 'mD', 'mE', 'mF')}
    for k in range(NS):
        d = sample_point(ce, mp, rho, X, C2[k], S2[k], SC[k])
        for key in out:
            out[key].append(d[key])
    return out


def strip_bounds(ce, mp, rho, X):
    """crude bounds of |function| on |Im theta| <= ln 2 (|c^2|,|s^2| <= 9/8, |sc| <= 5/8, Re(1+Xc^2) >= 1-X/8)"""
    Xu = arb(X.upper())
    assert Xu < 7
    cb, scb = arb(9) / 8, arb(5) / 8
    R = 1 - Xu / 8
    ic = 1 / R.sqrt()
    cm = (1 + Xu * cb).sqrt()
    wb = Xu * cb / R
    mu = ce['mu'].abs_upper(); J = ce['J']
    h = arb(mp['h'].abs_upper()); hp = arb(mp['hp'].abs_upper())
    rh = arb(rho.abs_upper())
    gs0 = arb(0); Gcb = arb(0); gs0o = arb(0)
    for j in range(1, J + 1):
        gj = arb(mp['g'][j - 1].abs_upper()); gpj = arb(mp['gp'][j - 1].abs_upper())
        br = (2 * j + 1) + 2 * j * wb
        gs0 += gpj * cb * wb ** j + gj * cb * wb ** (j - 1) * br
        Gcb += gj * cb * wb ** (j - 1) * br * (1 + wb)
    z0o = rh * cb * ic + mu * rh * cb + gs0
    B = dict(
        z0=z0o + (hp / 2 + 2 * h) * Xu * cb * cb + h / 2 * cb * (1 + Xu * cb),
        z0o=z0o,
        z11=arb(3) / 2 * h * cb * cb + Gcb * cb,
        z22=2 * rh * cb * ic ** 3 + h * (arb(5) / 2) * cb * cb + Gcb * cb,
        z12=scb * (2 * rh * ic ** 3 + 3 * h * cb + 2 * Gcb),
        zd=rh * cb * (1 + cm + 1 + Xu * cb) * ic ** 3,
        mA=cb * (cm + 2) * ic, mB=2 * ic, mC=cb * (2 * cm + 1) * ic ** 3, mD=cb * ic ** 3, mE=Gcb * cb, mF=Gcb * cb)
    return {k: arb(v.upper()) for k, v in B.items()}


# ---------------------------------------------------------------- one point
def evaluate(ce, Ltab, rho, X, EL=arb('0.06'), nphi=512, nbeta=90, verbose=False):
    d = evaluate_full(ce, Ltab, rho, X, EL, nphi, nbeta)
    return d['q0'], d['q1'], d['q2'], d['info']


_COS2 = {}


def evaluate_full(ce, Ltab, rho, X, EL=arb('0.06'), nphi=512, nbeta=90, lams=None):
    """rigorous lower bounds of the left sides of (Q0), (Q1), (Q2) at (rho, X), and the data used for cells"""
    global _PH
    if _PH is None or _PH[0] != nphi:
        _PH = (nphi,) + phi_setup(nphi)
    _, ph, Ec, Es = _PH
    rho = arb(rho) if not isinstance(rho, arb) else rho
    X = arb(X) if not isinstance(X, arb) else X
    mu = ce['mu']
    w = rho - 1
    mp = multipliers(ce, rho, X)
    smp = samples(ce, mp, rho, X)
    Bd = strip_bounds(ce, mp, rho, X)
    hphi = PI / nphi
    # Fourier coefficients and zhat at the phi nodes
    coef, zh, ez, mean = {}, {}, {}, {}
    for key in ('z0', 'z11', 'z22', 'z12', 'zd', 'z0o', 'mA', 'mB', 'mC', 'mD', 'mE', 'mF'):
        v = arb_mat([[a] for a in smp[key]])
        errn, err0, err3 = alias_errors(Bd[key])
        if key == 'z12':
            a = Dsin * v
            zv = Es * a
        else:
            a = Dcos * v
            zv = Ec * a
        mean[key] = a[0, 0] + err0 if key != 'z12' else arb(0)
        if key in ('z0', 'z11', 'z22', 'z12', 'zd'):
            coef[key] = [a[m, 0] for m in range(MM + 1)]
            zh[key] = [zv[l, 0] + errn for l in range(nphi + 1)]
            s3 = arb(0)
            for m in range(1, MM + 1):
                s3 += 4 * m ** 3 * a[m, 0].abs_upper()
            ez[key] = arb((hphi * hphi / 8 * (s3 + err3)).upper())        # bound of |zhat - interpolant| on a phi-cell
    # the functions l
    h, hp, F, Fy, FX, e, ey, eX = (mp[k] for k in ('h', 'hp', 'F', 'Fy', 'FX', 'e', 'ey', 'eX'))
    l0 = (w * mean['z0o'] + w / 16 * (hp * X + h * (4 + 3 * X)) + rho * (3 * rho - 2) / 2 + X * Fy + (2 + X) * F
          + 2 * (1 + X) * (F + X * FX))
    l11 = -rho * w * mean['mA'] / 2 - arb(3) / 16 * w * h - w * mean['mE'] + e / 2 - 3 * F - 2 * X * FX
    l22 = (-rho * w * mean['mA'] / 2 + rho * (4 * rho - 3) / 2 * mean['mB'] - (1 + X) * rho * w * mean['mC']
           - 2 * rho * w * mean['mD'] - w * h / 16 - w * mean['mF'] + e / 2 + X * (2 * e + ey) / 2
           + (1 + X) * (e + X * eX) - F)
    ld = -2 * e - X * eX
    # W = U - L on the phi-cells; weights omega_l with int W^+ zhat_- <= sum omega_l b_l + e_z (S1 + S2)
    Lr = L_of(rho, Ltab, EL)
    rf = float(rho.mid()); Xf = float(X.mid())
    om = [arb(0)] * (nphi + 1)
    S1 = arb(0); S2 = arb(0)
    Wmax = arb(0)
    lam_used = []
    if nphi not in _COS2:
        _COS2[nphi] = [ph[l].cos() ** 2 for l in range(nphi + 1)]
    tnode = [(X * _COS2[nphi][l]) for l in range(nphi + 1)]
    Wnode, eWphi = [], []
    for k in range(nphi):
        kk = k if k < nphi // 2 else nphi - 1 - k                  # mirror: same lambda on mirrored cells
        tmid = Xf * math.cos(math.pi * (kk + 0.5) / nphi) ** 2
        lk = best_lambda(rf, tmid) if lams is None else lams[k]
        if lk is None:
            raise RuntimeError('no lambda with Sigma > 2A at t=%g' % tmid)
        lam = arb(lk) / 1000
        lam_used.append(lk)
        ta, tb = tnode[k], tnode[k + 1]
        tlo = arb(min(ta.lower(), tb.lower())).nonnegative_part() if True else None
        thi = arb(max(ta.upper(), tb.upper()))
        sa, sb = Sigma(lam, ta), Sigma(lam, tb)
        shi = Sigma(lam, thi)
        if not (shi - 2 * Aterm(lam, thi) > 0):
            raise RuntimeError('case (a) not proved')
        Wa = lam * PI - 2 * rho * sa.log() - Lr
        Wb = lam * PI - 2 * rho * sb.log() - Lr
        Wpa = arb(max(Wa.upper(), arb(0)))
        Wpb = arb(max(Wb.upper(), arb(0)))
        Wmax = arb(max(Wmax, Wpa, Wpb))
        # second derivative of W in phi on the cell
        slo = Sigma(lam, tlo)
        th_hi = lam * lam * thi / (1 + thi)
        St = lam * Sser(th_hi) / (1 + tlo).sqrt()
        Stt = lam * (Sser(th_hi) / (2 * (1 + tlo) ** arb(1.5)) + lam * lam * Sser(th_hi, True) / (1 + tlo) ** arb(2.5))
        lt = St / slo
        ltt = Stt / slo + lt * lt
        eW = arb((hphi * hphi / 8 * 2 * rho * (ltt * X * X + 2 * X * lt)).upper())
        Wnode.append((Wpa, Wpb)); eWphi.append(eW)
        om[k] = om[k] + hphi * (Wpa / 3 + Wpb / 6 + eW / 2)
        om[k + 1] = om[k + 1] + hphi * (Wpa / 6 + Wpb / 3 + eW / 2)
        S1 += hphi * (Wpa + Wpb) / 2
        S2 += hphi * eW
    def Nlow(vals, e_z):
        s = arb(0)
        for l in range(nphi + 1):
            b = vals[l].lower()
            if b < 0:
                s += om[l] * arb(-b)
        return -(s + e_z * (S1 + S2)) / PI
    q0core = l0 + Nlow(zh['z0'], ez['z0'])
    q0 = q0core + (1 + mu) * w * w / X if X > 0 else q0core
    q2 = ld + Nlow(zh['zd'], ez['zd'])
    # (Q1): beta nodes in [0, pi/2]
    hb = PI / 2 / nbeta
    Cb = arb_mat(nbeta + 1, 3)
    for i in range(nbeta + 1):
        b = hb * i
        cb_, sb_ = b.cos(), b.sin()
        Cb[i, 0] = cb_ * cb_; Cb[i, 1] = sb_ * sb_; Cb[i, 2] = sb_ * cb_
    Zs = arb_mat(3, nphi + 1)
    for l in range(nphi + 1):
        Zs[0, l] = zh['z11'][l]; Zs[1, l] = zh['z22'][l]; Zs[2, l] = zh['z12'][l]
    Zb = Cb * Zs
    vals = []
    for i in range(nbeta + 1):
        s = arb(0)
        for l in range(nphi + 1):
            bl = Zb[i, l].lower()
            if bl < 0:
                s += om[l] * arb(-bl)
        e_z = Cb[i, 0] * ez['z11'] + Cb[i, 1] * ez['z22'] + Cb[i, 2] * ez['z12']
        Nb = -(s + e_z * (S1 + S2)) / PI
        vals.append(Cb[i, 0] * l11 + Cb[i, 1] * l22 + Nb)
    # second derivative in beta: |f_A''| <= 4 (|gamma| + |kappa|)
    sa_ = arb(0); sb2 = arb(0)
    for m in range(1, MM + 1):
        sa_ += m * (coef['z11'][m] - coef['z22'][m]).abs_upper()
        sb2 += m * coef['z12'][m].abs_upper()
    Gam = (l11 - l22).abs_upper() / 2 + Wmax * (sa_ + sb2) / 2
    q1nodes = min(v.lower() for v in vals)
    q1 = arb(q1nodes) - hb * hb / 2 * Gam
    ib = int(np.argmin([float(v.lower()) for v in vals]))
    info = dict(l0=l0, l11=l11, l22=l22, ld=ld, beta_min_deg=ib * 90.0 / nbeta, ez=ez, lam=lam_used[:4] + lam_used[nphi // 2 - 2:nphi // 2],
                Gam=Gam, Wmax=Wmax)
    return dict(q0=q0, q1=q1, q2=q2, info=info, q0core=q0core, vals1=vals, zh=zh, ez=ez, Wnode=Wnode, eWphi=eWphi,
                l=dict(l0=l0, l11=l11, l22=l22, ld=ld))


_PH = None

if __name__ == '__main__':
    import time
    D = HERE + '/..'
    ce = read_cert(D + '/code_Q2/certificate_56c.txt')
    Ltab = read_L(D + '/code_Q2/lower_target_56.txt')
    pts = [(0.6899, 0.5249), (0.7699, 0.6488), (1.1401, 2.9551), (1.0, 2.205), (0.581, 0.08), (1.1571, 2.617), (0.86, 1.369)]
    for (r, X) in pts:
        t0 = time.time()
        q0, q1, q2, info = evaluate(ce, Ltab, arb(repr(r)), arb(repr(X)))
        print('rho %.4f X %.4f  Q0 >= %.6f  Q1 >= %.6f (beta %.0f deg)  Q2 >= %.6f   %.1fs' % (r, X, float(q0.lower()), float(q1.lower()), info['beta_min_deg'], float(q2.lower()), time.time() - t0))
        sys.stdout.flush()
