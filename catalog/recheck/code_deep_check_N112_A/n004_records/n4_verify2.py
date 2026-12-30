# Curated by Paata Ivanisvili
"""Second, independent verification of the n = 4 certificates (nothing shared with n4_verify.py except the file format and the circle rows,
which are recomputed here by a different method).  Differences: D is built by literal polynomial arithmetic in (d,t,Y) from the printed
formulas; positivity of the 4x4 matrix polynomial x^12 D(x) on a segment is shown by positive definiteness of all matrix Bernstein
coefficients (bisection if needed); profiles, polar bound, axial sums and the r_*-minimisation are evaluated with arb balls.
usage: python3 n4_verify2.py certs.json [first last]"""
import json, sys, time
from math import comb
from functools import lru_cache
from flint import fmpq, fmpq_poly, arb, ctx, fmpz
ctx.prec = 128
q0, q1 = fmpq(0), fmpq(1)
def fq(s): a = s.split('/'); return fmpq(int(a[0]), int(a[1]) if len(a) > 1 else 1)
def down(a, D=10**9): return fmpq(int((arb(a) * D).lower().floor().unique_fmpz()), D)
def up(a): return -down(-arb(a))
xp = fmpq_poly([0, 1])
def integ01(p, a=q0, b=q1): P = p.integral(); return P(b) - P(a)

def radii(k):
    """(l, H0, C) for the parameter k as arb balls, from the two comparison profiles"""
    prof = (1 - k * xp)**3; Y = integ01(prof); l = (arb(Y) / arb(6 * integ01(xp * xp * prof))).sqrt()
    b = (4 * Y - 1) / 3; J = b**3 / 3 + integ01(xp * xp * ((1 - xp) / (1 - b))**3, b, q1); H = (arb(Y) / arb(6 * J)).sqrt()
    return l, H, 3 * arb.pi() / 16 / arb(Y)

class Pol:
    """polynomial in (d,t,Y) of degree <= 2 with coefficients fmpq_poly in x; monomials are exponent triples"""
    def __init__(s, c=None): s.c = c or {}
    def __add__(s, o):
        o = o if isinstance(o, Pol) else Pol({(0, 0, 0): fmpq_poly([1]) * o}); r = dict(s.c)
        for k, v in o.c.items(): r[k] = r.get(k, fmpq_poly([0])) + v
        return Pol(r)
    __radd__ = __add__
    def __mul__(s, o):
        if not isinstance(o, Pol): return Pol({k: v * o for k, v in s.c.items()})
        r = {}
        for k, v in s.c.items():
            for k2, v2 in o.c.items(): kk = tuple(a + b for a, b in zip(k, k2)); r[kk] = r.get(kk, fmpq_poly([0])) + v * v2
        return Pol(r)
    __rmul__ = __mul__
    def __neg__(s): return s * fmpq(-1)
    def __sub__(s, o): return s + (-o if isinstance(o, Pol) else -1 * o)
    def __rsub__(s, o): return (-s) + o
one = fmpq_poly([1]); d_, t_, Y_ = Pol({(1, 0, 0): one}), Pol({(0, 1, 0): one}), Pol({(0, 0, 1): one}); ONE = Pol({(0, 0, 0): one})

def ldl(M):
    M = [list(r) for r in M]
    for i in range(4):
        if not M[i][i] > 0: return False
        for j in range(i + 1, 4):
            f = M[j][i] / M[i][i]
            for k in range(j, 4): M[k][j] -= f * M[k][i]
        for j in range(i + 1, 4):
            for k in range(j, 4): M[j][k] = M[k][j]
    return True
def matpos(E, a, b, depth=0):
    """E: dict (i,j) -> fmpq_poly; all matrix Bernstein coefficients on [a,b] positive definite, else bisect"""
    N = max(p.degree() for p in E.values()); L = {}
    for key, p in E.items():
        c = p(fmpq_poly([a, b - a])); L[key] = [sum((c[i] * fmpq(comb(k, i), comb(N, i)) for i in range(min(k, c.degree()) + 1)), q0) for k in range(N + 1)]
    ok = all(ldl([[L[min(i, j), max(i, j)][k] for j in range(4)] for i in range(4)]) for k in range(N + 1))
    if ok: return 1
    if depth > 9: raise AssertionError('positivity on [%s,%s]' % (float(a), float(b)))
    m = (a + b) / 2; return matpos(E, a, m, depth + 1) + matpos(E, m, b, depth + 1)

def scalpos(p, a, b, depth=0):
    """p > 0 on [a,b]: Bernstein coefficients, bisection"""
    c = p(fmpq_poly([a, b - a])); N = max(c.degree(), 0)
    if all(sum((c[i] * fmpq(comb(k, i), comb(N, i)) for i in range(k + 1)), q0) > 0 for k in range(N + 1)): return True
    if depth > 40 or not (p(a) > 0 and p(b) > 0): return False
    m = (a + b) / 2; m = fmpq(int((m * 10**15).p // (m * 10**15).q), 10**15); return scalpos(p, a, m, depth + 1) and scalpos(p, m, b, depth + 1)

@lru_cache(None)
def cosmom(a, b):
    """int_0^pi cos^(2a) sin^(2b) dphi / pi, exact"""
    r = q1
    for i in range(a): r *= fmpq(2 * i + 1, 2 * (i + 1 + b))
    s = q1
    for i in range(b): s *= fmpq(2 * i + 1, 2 * i + 2)
    return r * s
def Ucoef():
    """U_j(cos) = sum_i c_i cos^(j-2i): coefficients of U_j as list by power of cos"""
    U = [[1], [0, 2]]
    for j in range(2, 161): a = [0] + [2 * c for c in U[-1]]; b = U[-2]; U.append([a[i] - (b[i] if i < len(b) else 0) for i in range(len(a))])
    return U
UC = Ucoef()
CR = {}
def circ(p, h):
    """rows M_j, S_j (P'' part) for P = cos^(2p) sin^(2h+2):  P'' = 2p(2p-1) c^(2p-2) s^(2h+4) - [2p(2h+3) + (2h+2)(2p+1)] c^(2p) s^(2h+2) + (2h+2)(2h+1) c^(2p+2) s^(2h)"""
    if (p, h) in CR: return CR[p, h]
    A, B = 2 * p, 2 * h + 2; I0 = cosmom(p, h + 1); M, S = {}, {}
    # d^2/dphi^2 (c^A s^B) = A(A-1) c^(A-2) s^(B+2) - (A(B+1) + B(A+1)) c^A s^B + B(B-1) c^(A+2) s^(B-2)
    for j in range(2, 2 * (p + h) + 1, 2):
        m = s = q0
        for i, c in enumerate(UC[j]):
            if c == 0: continue
            e = i // 2; m += c * cosmom(p + e, h + 1)
            v = -(A * (B + 1) + B * (A + 1)) * cosmom(p + e, h + 1)
            if A: v += A * (A - 1) * cosmom(p - 1 + e, h + 2)
            if h >= 1: v += B * (B - 1) * cosmom(p + 1 + e, h)
            s += c * v
        M[j], S[j] = m / I0, s / I0
    CR[p, h] = (M, S); return M, S

def check(r):
    u_ = fmpq(1, 10**r['u']); f = lambda n: int(n) * u_; k0, k1, u, v, c0, c1 = [fq(s) for s in r['box']]; eps = fq(r['eps']); r0, r1 = [fq(s) for s in r['r']] if 'r' in r else (q0, q1)
    l, _, C0 = radii(k0); _, H0, C1 = radii(k1); L = max(down(arb(u) * l), r0); H = up(arb(v) * H0); Cm, Cp = down(C0), up(C1)
    cm = max(q1, Cm, c0, down((1 / arb(Cp)).root(3))); cp = min(v * Cp, c1)
    if cm > cp or L >= 1 or H <= 1 or r1 < L: return 'empty'
    As, R, Ts, Ds, Es, Fs, Gs, Ps, Qd, Ws, B, tau, U1, U2, Z, th = [f(n) for n in r['S']]; ends = [cm, cp] if cp > cm else [cm]; assert len(r['E']) == len(ends)
    assert min(Ds, Es, Fs, B, tau, U1, U2, Z, th) >= 0
    xs = [fmpq(int(n), 10**7) for n in r['x']]; N = len(xs) - 1; assert xs[0] <= 1 / H and xs[-1] >= 1 / L
    ph, Ng, b, y, a0, ga, eta, Hx = [[f(n) for n in a] for a in r['F']]; FE = [[[f(n) for n in a] for a in e] for e in r['FE']]; Ec = [[f(n) for n in e] for e in r['E']]
    assert all(t >= 0 for a in (Ng, b, y, a0, ga, eta, Hx) for t in a) and all(t >= 0 for e in FE for a in e for t in a) and all(e[5] >= 0 and e[6] >= 0 for e in Ec)
    ps = [f(r['psi0'])]
    for i in range(N): ps.append(ps[-1] + (xs[i + 1] - xs[i]) * (ph[i] + ph[i + 1]) / 2)
    # spectral numbers
    q = {}
    for j in range(2, 161, 2):
        s = 1 if j % 4 == 0 else -1; rj = fmpq(s, j + 1); tj = fmpq(-s * j * (j + 2), j + 1)
        q[j] = As + R * rj + (Ts - tau) * tj - Ds * rj**2 + Es * rj * tj - Fs * tj**2 + B * j * (j + 2) + ((-Gs + Z + 2 * (Ps + Qd * rj + Ws * tj)) if j == 2 else q0); assert q[j] >= th
    rb = fmpq(1, 161); sg = B - Fs - abs(Ts - tau) * rb - Ds * rb**2 / 25920 - Es * rb**2; assert sg >= 0 and As - abs(R) * rb + 25920 * sg >= th
    # axial part
    GG = [q0] * len(ends); qq = q0
    if 'ax' in r:
        a = r['ax']; w0, w1 = f(a['w'][0]), f(a['w'][1]); qq = f(a['q']); bb = [f(n) for n in a['b']]; GG = [f(n) for n in a['G']]; assert w0 >= 0 and w1 >= 0 and qq > 0
        Dst = 3 + 12 * H**3 * (H**2 / L**2 - 1) / (H**3 - L**3); dj = {j: w0 * (1 if j % 4 == 0 else -1) - w1 / (j + 1) for j in q}; s4 = s5 = q0
        for ty, p, h, w in a['wt']:
            w = f(w); assert w >= 0 and ty in (4, 5) and p + h <= 80; M, S = circ(p, h)
            if ty == 4: s4 += w
            else: s5 += w; assert h >= 1
            for j in M: dj[j] += w * (M[j] if ty == 4 else Dst * M[j] - S[j])
        for i in range(1, 13): dj[2 * i] += bb[i - 1] - (bb[i] if i < 12 else q0)
        dj[2] += qq; cost = sum((t * t for t in bb), q0) / qq + sum((dj[j]**2 / (q[j] - th) for j in q if dj[j] != 0), q0)
        if w0 > 0 or w1 > 0: assert sg > 0 and As - abs(R) * rb >= th; cost += (w0 + w1 / 163)**2 / (324 * sg)
        lo = max(r0, L); K = 400
        for e, c in enumerate(ends):
            best = None
            for i in range(K):                     # monotone enclosure on 400 pieces of the radius interval, sharpened by the mean value form
                A_, B_ = lo + (r1 - lo) * i / K, lo + (r1 - lo) * (i + 1) / K; m = (A_ + B_) / 2; X = arb(m, float((B_ - A_) / 2) * 1.0001 + 1e-30)
                F = 2 * w0 * (c / arb(m) - 1) + 2 * w1 * (1 - (1 + 2 * c) * arb(m).root(3) / 3) + 2 * s4 * (m**3 - 1); dF = -2 * w0 * c / X**2 - 2 * w1 * (1 + 2 * c) / 9 / X.root(3)**2 + 6 * s4 * X**2
                val = (F + dF * (X - m)).lower(); best = val if best is None or val < best else best
            GG[e] = min(GG[e], down(best + 2 * s5 * (-Dst + (Dst - 3) * L**3) - cost))      # own admissible value of G_*(c); at most the stored one
    if eps > 0: assert L >= fmpq(84, 100) and H <= fmpq(122, 100)
    # lower bound of z on the segments
    zl = []; cJ = arb(H * H - L * L); Jf = lambda X: L * L * X + (cJ * (1 - L * L * X * X)).sqrt()
    for i in range(N):
        if not r.get('J', 0): zl.append(fmpq_poly([cm / H])); continue
        A_, B_ = max(xs[i], 1 / H), min(xs[i + 1], 1 / L); m = (A_ + B_) / 2; J = Jf(arb(m)); sl = down(-(L * L - cJ * L * L * m / (cJ * (1 - L * L * m * m)).sqrt()) / J**2); v0 = down(1 / J) - (B_ - A_) * fmpq(2, 10**9); lin = fmpq_poly([v0 - sl * m, sl])
        # lin <= 1/J  <=>  1 - L^2 x lin >= 0 and (1 - L^2 x lin)^2 >= (H^2-L^2)(1-L^2 x^2) lin^2 : exact polynomial check on [A_,B_]
        rem = 1 - L * L * xp * lin; assert lin(A_) > 0 and lin(B_) > 0 and scalpos(rem, A_, B_) and scalpos(rem * rem - (H * H - L * L) * (1 - L * L * xp * xp) * lin * lin, A_, B_), 'minorant of 1/J'
        zl.append(cm * lin)
    zp = cp / L; pieces = 0; K2 = 9 * (v**3 - 1) / 4; x = xp; x12 = x**12; x6 = x**6; x8 = x**8
    for i in range(N):
        a, bb_ = xs[i], xs[i + 1]; h = bb_ - a; lin = lambda g: fmpq_poly([g[i] - (g[i + 1] - g[i]) / h * a, (g[i + 1] - g[i]) / h]); s = lambda g: (g[i + 1] - g[i]) / h
        for X0, n in ((a, i), (bb_, i + 1)):       # matrix condition, l. 415-418
            for c in ends:
                for z in (zl[i](X0), c * X0):
                    m11 = c * b[n] + s(b) * (c * X0 - z) + s(y) + Hx[n] - B * (3 / X0**4)**2; m12 = (c * eta[n] + b[n] + ph[n] - s(Ng) * (z - 1)) / 2; assert m11 >= 0 and m11 * Ng[n] >= m12**2, 'matrix'
        psi = ps[i] + ph[i] * (x - a) + s(ph) * (x - a)**2 / 2
        for e, c in enumerate(ends):
            Js, Os, hX, hd, ht, W1, W2 = Ec[e]; mu, nu, be = [lin(g) for g in FE[e]]; z = ONE + d_; w = Pol({(0, 0, 0): c * x}) - z
            # everything multiplied by x^12;  rho^k x^12 = x^(12-k), X x^12 = x^9 - x^12, X^2 x^12 = x^6 (1-x^3)^2
            X_ = x**9 - x12; X2 = x6 * (1 - x**3)**2; g_ = x6; r4 = x8
            I = (lin(eta) * x12) * (z * w) - (3 * x * x12) * (lin(b) * w + lin(y)) - ONE * (lin(Hx) * (1 / L**2 - x * x) * x12) + (x12 * (-1 * psi) * ONE + x12 * lin(Ng) * d_) * t_
            M0 = U1 * (r4 - c / Cp * x12) + U2 * (c / Cm * x12 - r4) + W1 * (g_ - u * u * r4) + W2 * (v * v * r4 - g_)
            Q = As * X2 * ONE + R * X_ * d_ + Ts * X_ * t_ - Ds * x12 * (d_ * d_) + Es * x12 * (d_ * t_) - Fs * x12 * (t_ * t_) - Gs * x12 * (Y_ * Y_) + 2 * Y_ * (Ps * X_ * ONE + Qd * x12 * d_ + Ws * x12 * t_ + (Js * (g_ - x12) + Os * x12) * ONE) \
                + hX * X_ * ONE + hd * x12 * d_ + ht * x12 * t_ + M0 * ONE + Z * K2 * X2 * ONE
            Sx = 1 + 2 * H * H * x * x; zlo = zl[i]
            D = I - Q + ONE * (x12 * (eps * th + GG[e]) - 3 * qq * X2) - x12 * ((lin(a0) * ONE + lin(ga) * (z - zlo * ONE)) * w) - (x12 * mu) * (z - zlo * ONE) - (x12 * nu) * (zp * ONE - z) - (x12 * be) * (Sx * z - t_)
            g2 = lambda *k: D.c.get(k, fmpq_poly([0])); hf = fmpq(1, 2); assert all(sum(k) <= 2 for k in D.c)
            E = {(0, 0): g2(0, 0, 0), (0, 1): hf * g2(1, 0, 0), (0, 2): hf * g2(0, 1, 0), (0, 3): hf * g2(0, 0, 1), (1, 1): g2(2, 0, 0), (1, 2): hf * g2(1, 1, 0), (1, 3): hf * g2(1, 0, 1), (2, 2): g2(0, 2, 0), (2, 3): hf * g2(0, 1, 1), (3, 3): g2(0, 0, 2)}
            pieces += matpos(E, a, bb_)
    return pieces

if __name__ == "__main__":
    R = json.load(open(sys.argv[1]))['records']; a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = min(len(R), int(sys.argv[3])) if len(sys.argv) > 3 else len(R); t = time.time(); bad = tot = 0
    for i in range(a, b):
        try: k = check(R[i]); tot += k if isinstance(k, int) else 0
        except AssertionError as ex: bad += 1; print(i, R[i]['box'], R[i].get('r'), 'FAILS:', ex, flush=True)
    print('second verification: records %d..%d, failures %d, matrix Bernstein pieces %d, %.1f s' % (a, b - 1, bad, tot, time.time() - t))
