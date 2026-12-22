"""
Audit 2, part 2: one correction (Proposition 7.1) for general (N,p), with the exact nonlinear maps.

An exact deviation r of the arriving curve on [X,X+3] is produced by a compactly supported change of the potential
at the positions [X-6.5,X-5.5] (upstream).  Then hat b' is computed from (7.2), the leaving curve, tilde M and
varphi from (3.9), and the arriving curve is pushed through the correction to the positions [X+10,X+13].

Printed:  old = sup|E'| and new = sup|bar E'| over one period, ratio = new/old, ratio/zeta;
          |new-(-L')|/new: relative error of the prediction bar E' = -L' (formulas (7.9), (7.11), (7.12); only O(e^2) neglected);
          (ii)/old: error in part (ii) of the window condition at the start;
          leaving: error in (3.10) for the corrected leaving curve;
          wrong sign: |new/old| at four points if hat b is replaced by -hat b (it must be about 2).
"""
import sys
import mpmath as mp
from geometry_and_curves import Par

mp.mp.dps = 55


def h(t): return mp.exp(-1 / t) if t > 0 else mp.mpf(0)
def dh(t): return mp.exp(-1 / t) / t ** 2 if t > 0 else mp.mpf(0)


def S(x):                                   # smooth step with transition on [-0.2,0.2]
    a, b = h(mp.mpf(1) / 5 + x), h(mp.mpf(1) / 5 - x)
    return a / (a + b)


def dS(x):
    a, b = h(mp.mpf(1) / 5 + x), h(mp.mpf(1) / 5 - x)
    da, db = dh(mp.mpf(1) / 5 + x), -dh(mp.mpf(1) / 5 - x)
    return (da * b - a * db) / (a + b) ** 2


def chi(x): return S(x) - S(x - 1)
def dchi(x): return dS(x) - dS(x - 1)


class Corr:
    def __init__(s, N, p, delta, sg, zeta, eps='1e-26', sign=1):
        P = s.P = Par(N, p, delta, K=30)
        s.sg, s.sign, s.eps = sg, sign, mp.mpf(eps)
        s.X = -mp.log(mp.mpf(zeta)) / P.kap
        s.cacheE = {}
        # Gauss-Legendre nodes for c_E
        s.cE = None
        s.cE = s.compute_cE()

    # time coordinates -------------------------------------------------------------
    def Y(s, x, t=1): return s.P.Yz(t * s.sg, mp.exp(-s.P.kap * x))
    def dY(s, x, t=1):
        z = mp.exp(-s.P.kap * x); return -s.P.kap * z * s.P.dYz(t * s.sg, z)
    def pos(s, y, t=1): return -mp.log(s.P.Zinv(t * s.sg, y)) / s.P.kap
    def W(s, x, t=1): return s.P.Gam(t * s.sg, s.Y(x, t) - s.Y(x - 1, t))
    def psi(s, x): return s.pos(s.Y(x), -1)
    def dpsi(s, x): return s.dY(x) / s.dY(s.psi(x), -1)
    def alpha(s, x): return s.psi(x + 1) - s.psi(x) - 1

    # one iteration (6.2), J_n (6.3) -------------------------------------------------
    def it(s, x, r, phi1):
        P = s.P; y = s.Y(x)
        sn = r + phi1(x, y)
        y1 = y + P.gam(s.sg, s.W(x + 1) + sn)
        xn = s.pos(y1); rn = s.W(x + 1) + sn - P.w0(s.sg, y1)
        a, b = s.Y(x + 1), y1
        J = mp.mpf(0)                       # 3-point Gauss is exact to relative order (b-a)^6
        for c, w in ((-mp.sqrt(mp.mpf(3) / 5), mp.mpf(5) / 9), (mp.mpf(0), mp.mpf(8) / 9), (mp.sqrt(mp.mpf(3) / 5), mp.mpf(5) / 9)):
            z = (a + b) / 2 + c * (b - a) / 2
            J += w * (P.w0(s.sg, z) - P.Gam(s.sg, z - y)) * (b - a) / 2
        return xn, rn, J

    # the upstream perturbation -----------------------------------------------------
    def bump(s, x):
        t = x - s.X + 6
        if abs(t) >= 0.5: return mp.mpf(0), mp.mpf(0)
        u = 1 - 4 * t * t; B = mp.exp(1 - 1 / u)
        return B, B * (-8 * t) / u ** 2

    def up(s, xb):
        """deviation r and potential E of the arriving curve at the position xb in [X,X+3]"""
        key = mp.nstr(xb, 45)
        if key in s.cacheE: return s.cacheE[key]
        n = int(mp.ceil(xb - s.X)) + 7
        x0 = xb - n
        for _ in range(4):
            x, r, E = x0, mp.mpf(0), mp.mpf(0)
            for i in range(n):
                B, dB = s.bump(x)
                x1, r1, J = s.it(x, r, (lambda xx, yy: s.eps * dB / s.dY(xx)) if dB else (lambda xx, yy: 0))
                E += s.eps * B - J; x, r = x1, r1
            if abs(x - xb) < mp.mpf(10) ** -48: break
            x0 -= x - xb
        s.cacheE[key] = (r, E)
        return r, E

    def compute_cE(s):
        n = 48; num = den = mp.mpf(0)
        for k in range(n):                  # trapezoidal rule, integrand in C_c^infty
            t = s.X + mp.mpf('0.8') + mp.mpf('1.4') * (k + mp.mpf(1) / 2) / n
            w = chi(t - s.X - 1) / s.alpha(t + 4)
            num += w * s.up(t)[1]; den += w
        return -num / den

    # the correction (7.2) and the leaving curve -------------------------------------
    def dbh(s, sv):
        t = sv - 5 - s.X - 1
        if t <= mp.mpf('-0.2') or t >= mp.mpf('1.2'): return mp.mpf(0)
        return s.sign * chi(t) * (s.up(sv - 5)[1] + s.cE) / s.alpha(sv - 1)

    def om(s, sv):
        d = s.dbh(sv)
        return d / s.dY(sv, -1) if d else d

    def Minv_pos(s, sv):                    # position s-1+nu(s) of tilde M^{-1}(tilde Y(s))
        o = s.om(sv)
        if not o: return sv - 1, s.Y(sv - 1, -1)
        y = s.Y(sv, -1) - s.P.gam(-s.sg, s.W(sv, -1) + o)
        return s.pos(y, -1), y

    def M_pos(s, sp):
        sv = sp + 1
        if not (s.X + 4.7 < sp < s.X + 6.3): return sv
        for _ in range(6):
            d = s.Minv_pos(sv)[0] - sp
            sv -= d
            if abs(d) < mp.mpf(10) ** -48: break
        return sv

    def phi1(s, x, y=None):
        if not (s.X + 4.7 <= x <= s.X + 7.3): return mp.mpf(0)
        y = s.Y(x); sp = s.pos(y, -1); sv = s.M_pos(sp)
        val = s.W(sv, -1) + s.om(sv) - s.W(sp, -1) - s.om(sp)                                   # tilde w(M(y))-tilde w(y)
        return val - s.P.phi0(y)

    def push(s, xb, n):
        x0 = xb - n
        for _ in range(4):
            x, r = x0, s.up(x0)[0]
            for i in range(n):
                x, r, J = s.it(x, r, lambda xx, yy: s.phi1(xx, yy))
            if abs(x - xb) < mp.mpf(10) ** -45: break
            x0 -= x - xb
        return x0, r

    def minusLprime(s, x):
        X = s.X; tot = mp.mpf(0)
        for i in range(1, 9):
            a = s.dbh(s.psi(x + i + 1)); b = s.dbh(s.psi(x + i) + 1)
            if a: tot -= a * s.dpsi(x + i + 1)
            if b: tot += b * s.dpsi(x + i)
        for k in (-2, -1, 0, 1, 2):
            t = x + k - X - 1
            if -0.2 < t < 1.2:
                r, E = s.up(x + k)
                tot += s.sign * (dchi(t) * (E + s.cE) + chi(t) * r * s.dY(x + k))
        return tot


def run(N, p, delta, sg, zeta, wrong=False, grid=32):
    C = Corr(N, p, delta, sg, zeta); X = C.X
    # old error, and window condition (ii) at the start
    e = ii = mp.mpf(0)
    for k in range(grid):
        x = X + mp.mpf('0.6') + mp.mpf(k) / grid
        r, E = C.up(x); e = max(e, abs(r * C.dY(x)))
        if k % 8 == 0:
            x1, r1, J = C.it(x, r, lambda a, b: 0)
            ii = max(ii, abs(C.up(x1)[1] - E + J), abs(C.up(x1)[0] - r1))
    # corrected leaving curve, (3.10):  (y, -tilde w(tilde M(y))) -> (tilde M^{-1}(y), -tilde w(y))
    lv = mp.mpf(0)
    for u in ('5.1', '5.6', '6.0', '6.4', '6.9'):
        sp = X + mp.mpf(u); y = C.Y(sp, -1); sv = C.M_pos(sp)
        q = -(C.W(sv, -1) + C.om(sv)); x = C.pos(y)
        q1 = q + C.P.phi0(y) + C.phi1(x); y1 = y + C.P.gam(sg, q1)
        sm, ym = C.Minv_pos(sp)
        lv = max(lv, abs(y1 - ym), abs(q1 + C.W(sp, -1) + C.om(sp)))
    # -L' on a fine grid, and the true new error at the places where it is largest
    Lp = [C.minusLprime(X + mp.mpf('0.6') + mp.mpf(k) / grid) for k in range(grid)]
    order = sorted(range(grid), key=lambda k: -abs(Lp[k]))
    dif = e1 = mp.mpf(0)
    for k, n in ((order[0], 10), (order[3], 11), (order[-1], 10), (order[7], 9)):
        xb = X + mp.mpf('0.6') + mp.mpf(k) / grid + n
        x0, r = C.push(xb, n); v = r * C.dY(xb)
        e1 = max(e1, abs(v)); dif = max(dif, abs(v - C.minusLprime(x0)))
    line = (f"N={N:2d} p={p} sigma={sg:+d} delta={delta} zeta={zeta:<7s}: old {mp.nstr(e, 4)} new {mp.nstr(e1, 4)} "
            f"ratio {mp.nstr(e1 / e, 4)} ratio/zeta {mp.nstr(e1 / e / mp.mpf(zeta), 4)} | |new-(-L')|/new {mp.nstr(dif / e1, 3)} "
            f"| (ii)/old {mp.nstr(ii / e, 3)} | leaving {mp.nstr(lv, 3)}")
    if wrong:
        D = Corr(N, p, delta, sg, zeta, sign=-1); w = mp.mpf(0)
        for k in range(4):
            xb = X + mp.mpf('10.6') + mp.mpf(k) / 4
            w = max(w, abs(D.push(xb, 10)[1] * D.dY(xb)) / abs(D.up(xb - 10)[0] * D.dY(xb - 10)))
        line += f" | wrong sign: ratio {mp.nstr(w, 4)}"
    print(line, flush=True)


if __name__ == "__main__":
    print(__doc__)
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        run(6, 1, '0.02', 1, '0.004')
    else:
        for N, p in ((6, 1), (8, 3)):
            for sg in (1, -1):
                for z in ('0.004', '0.001'):
                    run(N, p, '0.02', sg, z, wrong=(z == '0.001' and sg == 1))
        run(12, 3, '0.02', 1, '0.001')
        run(6, 1, '0.02', 1, '0.00025')
