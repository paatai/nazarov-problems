# Curated by Paata Ivanisvili
"""Exact verification of certificates for the case n=4 (arXiv:2612.41854v1, Sections 5-6, with own changes).

All inequalities are checked in exact rational arithmetic (fmpq, fmpq_poly); transcendental numbers (pi, square roots, cube roots,
two families of integrals) are enclosed in ball arithmetic and rounded outwards to rationals.

Three kinds of certificates:
  'plain' : no normalized nonball solution with k in [k0,k1], s in [u,v], c in [c0,c1]   (uses theta>=0)
  'axial' : the same, under the additional condition  r0 <= r_*=min rho <= r1            (field rs)
  'ball'  : every normalized solution with k<=k1, 1<=s<=v, c<=c1, r0<=r_* is the ball    (theta>0, D>=0)
Changes with respect to the text: multiplier be0 for 3z^2+2|grad z|^2-z t>=0; zonal test of type 7
(z >= c/h_bar near the axis, h_bar = support function of  {|x.e|<=r1} cap H*B); 'ball' certificates instead of the local theorem."""
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from flint import fmpq, fmpq_poly, arb, acb, ctx, fmpz
import zonal
ctx.prec = 200

BITS = 44
TEXT_FORMAT = False        # True: accept only the literal ingredients of the text (no beta_0, no type 7, K_2=9(v^3-1)/4)


def q(s):
    f = Fr(s)
    return fmpq(f.numerator, f.denominator)


def rat_lo(a, bits=BITS):
    """rational <= every point of the ball a (exact lower end, rounded down to a multiple of 2^-bits)"""
    man, ex = a.lower().man_exp()
    man, ex = fmpz(man), int(ex)
    v = fmpq(man) * (fmpq(fmpz(2) ** ex) if ex >= 0 else fmpq(1, fmpz(2) ** (-ex)))
    t = v * fmpq(fmpz(2) ** bits)
    r = fmpq(t.p // t.q, fmpz(2) ** bits)
    assert r <= v
    return r


def rat_hi(a, bits=BITS): return -rat_lo(-a, bits)


# ---------------- a priori functions ----------------
def I0(k): return (1 - (1 - k) ** 4) / (4 * k)
def I2(k): return fmpq(1, 3) - fmpq(3, 4) * k + fmpq(3, 5) * k ** 2 - fmpq(1, 6) * k ** 3
def J2(k):
    b = (4 * I0(k) - 1) / 3
    return b ** 3 / 3 + (1 - b) * (b * b / 4 + 2 * b * (1 - b) / 20 + 2 * (1 - b) ** 2 / 120)
def Cb(k): return 3 * arb.pi() / (16 * arb(I0(k)))        # kappa_4/(2 kappa_3 I_0) = 3 pi/(16 I_0)
def lb(k): return (arb(I0(k)) / (6 * arb(I2(k)))).sqrt()
def Hb(k): return (arb(I0(k)) / (6 * arb(J2(k)))).sqrt()


_memo = {}
def apriori(k):
    """(C_lo, C_hi, l_lo, H0_hi) rationals"""
    key = str(k)
    if key not in _memo:
        c = Cb(k)
        _memo[key] = (rat_lo(c), rat_hi(c), rat_lo(lb(k)), rat_hi(Hb(k)))
    return _memo[key]


def box_data(c):
    """derived rational data of the box, or None if the box contains no parameters of a nonball solution"""
    k0, k1, u, v, c0, c1 = [q(c[s]) for s in ("k0", "k1", "u", "v", "c0", "c1")]
    assert 0 < k0 < k1 < 1 and 1 <= u < v and c0 < c1
    Cm = apriori(k0)[0]; Cp = apriori(k1)[1]; l0 = apriori(k0)[2]; H1 = apriori(k1)[3]
    L = u * l0; H = v * H1
    if L >= 1 or H <= 1: return None                      # min rho<1<max rho for a nonball
    r = None
    if "rs" in c and c["rs"] is not None:
        r0, r1 = q(c["rs"][0]), q(c["rs"][1])
        assert 0 <= r0 < r1 <= 1
        if r1 < L: return None
        if r0 > L: L = r0
        r = (r0, r1)
    cm = max(fmpq(1), Cm, c0); cp = min(v * Cp, c1)
    if cm > cp: return None
    return dict(k0=k0, k1=k1, u=u, v=v, Cm=Cm, Cp=Cp, L=L, H=H, cm=cm, cp=cp, rs=r)


# ---------------- polynomials on [0,1] ----------------
_bin = [[fmpz.bin_uiui(i, j) for j in range(i + 1)] for i in range(64)]


def bern_pos(p, depth=0, maxdepth=30):
    """p>0 on [0,1] for an fmpq_poly p (Bernstein coefficients, exact, bisection)"""
    N = p.degree()
    if N < 0: return False
    co = [p[i] for i in range(N + 1)]
    if co[0] <= 0 or sum(co[1:], co[0]) <= 0: return False
    sc = [co[j] / _bin[N][j] for j in range(N + 1)]
    ok = True
    for i in range(N + 1):
        b = fmpq(0)
        for j in range(i + 1): b += sc[j] * _bin[i][j]
        if b <= 0: ok = False; break
    if ok: return True
    if depth >= maxdepth: return False
    half = fmpq_poly([0, fmpq(1, 2)])
    return bern_pos(p(half), depth + 1, maxdepth) and bern_pos(p(half + fmpq(1, 2)), depth + 1, maxdepth)


# ---------------- zonal test of type 7 ----------------
@lru_cache(None)
def beta7(p, qq, r1s, Hs):
    """rational lower bound of  [int_0^phi0 W sin^2/cos(phi0-phi) + int_phi0^{pi/2} W sin^2] / int_0^{pi/2} W sin^2,
    W=cos^{2p} sin^{2qq}, cos phi0 = r1/H"""
    r1, H = q(r1s), q(Hs)
    phi0 = (arb(r1) / arb(H)).acos()
    f1 = lambda t, _: t.cos() ** (2 * p) * t.sin() ** (2 * qq + 2) / (acb(phi0) - t).cos()
    f2 = lambda t, _: t.cos() ** (2 * p) * t.sin() ** (2 * qq + 2)
    half = arb.pi() / 2
    i1 = acb.integral(f1, 0, phi0).real
    i2 = acb.integral(f2, phi0, half).real
    # total: int_0^{pi/2} cos^{2p} sin^{2qq+2}
    tot = arb.pi() / 4 * arb(zonal.pint(zonal.Wpoly(p, qq)))
    return rat_lo((i1 + i2) / tot)


FUNS = ["psi", "N", "b", "y", "a0", "mu", "nu", "beta", "ga", "eta", "Hx", "be0"]
NN = ("D", "E", "F", "B", "tau", "U1", "U2", "W1", "W2", "Z", "th")
SC = ("A", "R", "T", "D", "E", "F", "G", "P", "Q", "W", "B", "tau", "U1", "U2", "W1", "W2", "Z", "th",
      "J0", "J1", "O0", "O1", "hX0", "hX1", "hd0", "hd1", "ht0", "ht1")


def check(cert, verbose=False):
    kind = cert["kind"]
    bd = box_data(cert)
    if bd is None: return True
    def fail(msg):
        if verbose: print("  FAIL:", msg)
        return False
    s = {a: q(b) for a, b in cert["scal"].items()}
    xs = [q(t) for t in cert["x"]]
    F = {f: [q(t) for t in cert["fun"][f]] for f in FUNS}
    L, H, cm, cp, u, v, Cm, Cp = [bd[t] for t in ("L", "H", "cm", "cp", "u", "v", "Cm", "Cp")]
    ns = len(xs) - 1
    if TEXT_FORMAT and (any(t != 0 for t in F["be0"]) or (kind == "axial" and any(t[0] not in (4, 5) or t[1] + t[2] > 80 for t in cert["ax"]["wt"]))): return fail("not in the format of the text")
    if not (xs[0] * H <= 1 and xs[-1] * L >= 1): return fail("grid")
    if any(xs[i] >= xs[i + 1] for i in range(ns)): return fail("grid order")
    for a in NN:
        if s[a] < 0: return fail("sign " + a)
    for f in FUNS:
        if len(F[f]) != len(xs): return fail("length")
        if f != "psi" and any(t < 0 for t in F[f]): return fail("sign " + f)
    zm, zp = cm / H, cp / L
    ball = kind == "ball"
    i1 = -5
    if ball:
        if not (u == 1 and cm == 1 and Cm <= 1): return fail("ball box")
        if fmpq(1) not in xs: return fail("node 1")
        i1 = xs.index(fmpq(1))
        if not 1 <= i1 <= ns - 1: return fail("node 1 interior")
        for f in ("y", "Hx", "mu", "nu", "beta", "be0"):
            if any(F[f][i] != 0 for i in (i1 - 1, i1, i1 + 1)): return fail("ball zeros " + f)
        if any(s[a] != 0 for a in ("U1", "U2", "W2", "O0")): return fail("ball zeros scal")
        if s["th"] <= 0: return fail("theta")
        # the three affine coefficients at c=1 are determined by D=0, grad D=0 at the ball
        s["hX0"] = -(F["eta"][i1] - 3 * F["b"][i1] - F["a0"][i1] - F["ga"][i1] * (1 - zm) + 2 * s["W1"]) / 3
        s["hd0"] = -F["eta"][i1] + 3 * F["b"][i1] + F["a0"][i1] + F["ga"][i1] * (1 - zm)
        s["ht0"] = -F["psi"][i1]
    A, R, T, D, E, Fs, G, P, Q, W, B, tau, U1, U2, W1, W2, Z, th = [s[t] for t in SC[:18]]
    # ---------- spectral part ----------
    qj = {}
    for j in range(2, 162, 2):
        r = fmpq((-1) ** (j // 2), j + 1); lam = fmpq(j * (j + 2)); t = -lam * r
        qj[j] = A + R * r + (T - tau) * t - D * r * r + E * r * t - Fs * t * t + B * lam
        if j == 2: qj[j] += -G + Z + 2 * (P + Q * r + W * t)
        if qj[j] < th: return fail("q_%d" % j)
    r = fmpq(1, 161); lam = fmpq(160 * 162)
    sig = B - Fs - abs(T - tau) * r - D * r * r / lam - E * r * r
    if sig < 0 or A - abs(R) * r + sig * lam < th: return fail("tail")
    # ---------- zonal gain ----------
    GG = [fmpq(0), fmpq(0)]; qy = fmpq(0)
    if kind == "axial":
        r0, r1 = bd["rs"]
        ax = cert["ax"]
        w0, w1, qy = q(ax["w0"]), q(ax["w1"]), q(ax["qy"])
        bq = [q(t) for t in ax["bq"]]
        if w0 < 0 or w1 < 0 or qy < 0: return fail("ax sign")
        if qy == 0 and any(t != 0 for t in bq): return fail("bq")
        if sig <= 0 or A - abs(R) * r < th: return fail("ax tail")
        dj = {j: w0 * (-1) ** (j // 2) - w1 / (j + 1) for j in range(2, 162, 2)}
        for i in range(1, len(bq) + 2):
            dj[2 * i] += (bq[i - 1] if i - 1 < len(bq) else 0) - (bq[i] if i < len(bq) else 0) + (qy if i == 1 else 0)
        # upper bound for r1^(1/3)
        cr = rat_hi((arb(r1).log() / 3).exp()) if r1 != 1 else fmpq(1)
        G0 = [w0 * (c / r1 - 1) + w1 * (1 - (1 + 2 * c) * cr / 3) for c in (cm, cp)]
        Ds = 3 + 12 * H ** 3 * (H * H / (L * L) - 1) / (H ** 3 - L ** 3)
        for ty, p, qh, w in ax["wt"]:
            w = q(w)
            if w < 0: return fail("wt sign")
            if w == 0: continue
            M = zonal.Mrow(p, qh)
            if 2 * (p + qh) > 160: return fail("zonal degree")
            if ty == 4:
                for j, m in M.items(): dj[j] += w * m
                rh = [L ** 3 - 1] * 2
            elif ty == 5:
                if qh < 1: return fail("type 5")
                Rr = zonal.Rrow(p, qh)
                for j in M: dj[j] += w * (Ds * M[j] - Rr[j])
                rh = [-Ds + (Ds - 3) * L ** 3] * 2
            elif ty == 7:
                for j, m in M.items(): dj[j] += w * m * fmpq((-1) ** (j // 2), j + 1)
                be = beta7(p, qh, str(r1), str(H))
                rh = [c / H * be - 1 for c in (cm, cp)]
            else: return fail("type")
            G0 = [g + w * t for g, t in zip(G0, rh)]
        cost = arb(0)
        for j in dj:
            if dj[j] != 0:
                if qj[j] <= th: return fail("ax q_j")
                cost += arb(dj[j] * dj[j] / (qj[j] - th))
        for t in bq:
            if t != 0: cost += arb(t * t / qy)
        cost += arb((w0 + w1 / 163) ** 2 / (324 * sig))
        ch = rat_hi(cost)
        GG = [2 * g - ch for g in G0]
    # ---------- matrix M at the vertices ----------
    for i in range(ns):
        h = xs[i + 1] - xs[i]
        db, dy, dN, dpsi = [(F[f][i + 1] - F[f][i]) / h for f in ("b", "y", "N", "psi")]
        for e in (i, i + 1):
            x = xs[e]
            for c in (cm, cp):
                for z in (zm, c * x):
                    w, d = c * x - z, z - 1
                    PP = c * F["b"][e] + db * w + dy + F["Hx"][e] - B * 9 / x ** 8
                    QQ = c * F["eta"][e] + F["b"][e] + dpsi - dN * d
                    Ne = F["N"][e] - 2 * F["be0"][e]
                    if PP < 0 or Ne < 0 or 4 * PP * Ne < QQ * QQ: return fail("M at node %d" % e)
    # ---------- pointwise form ----------
    if G <= 0: return fail("G")
    pt = Fs - W * W / G
    if pt <= 0: return fail("t pivot")
    Vmax = (v if TEXT_FORMAT else min(cp / Cm, v)) * v * v - 1      # V=A s^2-1, A<=min(c_+/C_-,v)
    K2 = fmpq(9, 4) * Vmax
    for i in range(ns):
        h = xs[i + 1] - xs[i]
        x = fmpq_poly([xs[i], h])                      # x = x_i + h*u, u in [0,1]
        fu = {f: fmpq_poly([F[f][i], F[f][i + 1] - F[f][i]]) for f in FUNS}
        x2 = x * x; x3 = x2 * x; x6 = x3 * x3; x8 = x6 * x2; x12 = x6 * x6
        X6 = x3 - x6                                   # x^6 X
        XX = x6 * (1 - x3) * (1 - x3)                  # x^12 X^2
        Sx = 1 + 2 * H * H * x2
        for ic, c in enumerate((cm, cp)):
            sfx = str(ic)
            J, O, hX, hd, ht = [s[t + sfx] for t in ("J", "O", "hX", "hd", "ht")]
            qq = c * x - 1
            e11 = fu["eta"] * qq - 3 * x * fu["b"] * qq - 3 * x * fu["y"] - fu["Hx"] * (1 / (L * L) - x2) - 3 * fu["be0"] \
                - fu["a0"] * qq - fu["ga"] * (1 - zm) * qq - fu["mu"] * (1 - zm) - fu["nu"] * (zp - 1) - fu["beta"] * Sx + GG[ic]
            e11 = e11 * x12 - A * XX - hX * X6 * x6 - U1 * (x8 - c / Cp * x12) - U2 * (c / Cm * x12 - x8) \
                - W1 * (x6 - u * u * x8) - W2 * (v * v * x8 - x6) - Z * K2 * XX - 3 * qy * XX
            e1d = x6 * (fu["eta"] * (qq - 1) + 3 * x * fu["b"] - 6 * fu["be0"] - hd + fu["a0"] - fu["ga"] * (qq - (1 - zm))
                        - fu["mu"] + fu["nu"] - fu["beta"] * Sx) - R * X6
            e1t = x6 * (-1 * fu["psi"] + fu["be0"] - ht + fu["beta"]) - T * X6
            e1Y = -2 * P * X6 - 2 * J * (1 - x6) - 2 * O * x6
            if ball and ic == 0 and i in (i1 - 1, i1):
                # divide by xi=x-1 (as polynomials in the local variable); exact divisibility is checked
                xi = x - 1
                q11, r11 = divmod(e11, xi * xi)
                qd, rd = divmod(e1d, xi); qt, rt = divmod(e1t, xi); qY, rY = divmod(e1Y, xi)
                if any(t != 0 for t in (r11, rd, rt, rY)): return fail("ball divisibility")
                e11, e1d, e1t, e1Y = q11, qd, qt, qY
            edd = -1 * fu["eta"] - 3 * fu["be0"] + D + fu["ga"]
            edt = fu["N"] + fu["be0"] - E
            b1, bt, bY, bdt, bdY, btY = e1d / 2, e1t / 2, e1Y / 2, edt / 2, -Q, -W
            a11 = e11 - bY * bY / G; a1d = b1 - bY * (bdY / G); a1t = bt - bY * (btY / G)
            add = edd - bdY * bdY / G; adt = bdt - bdY * btY / G
            a11 = a11 - a1t * a1t / pt; a1d = a1d - a1t * adt / pt; add = add - adt * adt / pt
            if not bern_pos(fmpq_poly(add)): return fail("d pivot seg %d c%d" % (i, ic))
            det = a11 * add - a1d * a1d
            if not bern_pos(det): return fail("det seg %d c%d" % (i, ic))
    return True


def to_cert(box, o, kind, digits=11):
    """round solver output to decimals, clip signs"""
    def rs(v, nonneg):
        if nonneg and v < 1e-12: return "0"
        return "%.*g" % (digits, v)
    sc = {a: rs(o[a], a in NN) for a in SC}
    fun = {f: [rs(t, f != "psi") for t in o[f]] for f in FUNS}
    cert = dict(box); cert["kind"] = kind
    cert["x"] = ["%.10g" % t for t in o["xs"]]
    if kind == "ball":
        i1 = cert["x"].index("1")
        for f in ("y", "Hx", "mu", "nu", "beta", "be0"):
            for i in (i1 - 1, i1, i1 + 1): fun[f][i] = "0"
        for a in ("U1", "U2", "W2", "O0"): sc[a] = "0"
    if kind == "axial":
        nz = o["qy"] > 1e-9
        cert["ax"] = dict(w0=rs(o["w0"], True), w1=rs(o["w1"], True), qy=rs(o["qy"], True) if nz else "0",
                          bq=[rs(t, False) if nz else "0" for t in o["bq"]],
                          wt=[[t[0], t[1], t[2], rs(w, True)] for t, w in zip(o["zt"], o["wt"]) if w > 1e-9])
    cert["scal"] = sc; cert["fun"] = fun
    return cert
