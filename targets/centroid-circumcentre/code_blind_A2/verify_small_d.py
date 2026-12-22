# Curated by Paata Ivanisvili
"""N121, blind reconstruction A2: rigorous verification of  Lambda(a) < 0,  0 < a <= d(1-h),  for 3 <= d <= DMAX  (ball arithmetic, library Arb).

k = d-1, g = d h/(d+1) = c_d, sin psi = a, b = cos psi, cos al(a) = h + a/d,  f_psi(s) = cos^k(s-psi) (cos s - g) sin s.
M(psi)      = int_0^{al(a)} f_psi(s) ds                     (psi of both signs)
Lambda(a)   = M(psi) - M(-psi)                              (d = 3 and a >= g: the upper limit in M(-psi) is pi/2 - psi)
G(a)        = d(d+1)/a * Lambda(a),   -dG/dpsi = (d-1) a H(a),
H(a)        = (F(a)-F(-a))/a + d int_{-(al(-a)+psi)}^{al(a)-psi} cos^k,   F(a) = cos^k(al(-a)+psi) (b - sin al(-a)).
Steps for each d:
0  enclosure of h: the function Phi(h) = int_h^1 (t-g) t^(d-2) sqrt(1-t^2) dt - h^d/((d-1)d(d+1)) is strictly decreasing; signs at two points
1  d(1-h) < g for d >= 4
2  H > 0 on [0, a1], a1 = 0.2 d(1-h) (0.1 d(1-h) for d >= 100); as G(0+) = 0, this gives G < 0 on (0, a1]
3  Lambda < 0 on [a1, d(1-h)] by the mean value form in psi on adaptive cells
Every comparison  x > 0  is true only if the whole ball is positive."""
import sys, time
from flint import arb, acb, ctx
ctx.prec = 120
A = arb


def mid(x):
    return A(x.mid())


def lo(x):
    return A(x.lower())


def up(x):
    return A(x.upper())


def integ(f, B):
    """enclosure of int_0^B f for an entire f and a ball B: the integral to the midpoint, and (B - mid) * f(B) for the rest"""
    m = mid(B); v = acb.integral(lambda s, _: f(s), acb(0), acb(m)).real
    return v if B.rad() == 0 else v + (B - m) * f(acb(B)).real


def approx_h(d):
    """non-rigorous starting value by bisection"""
    k1 = A(1) / ((d - 1) * d * (d + 1)); x, y = A(1) / 2, A(1) - A(10) ** (-12)
    for _ in range(62):
        h = mid((x + y) / 2)
        if Phi(d, h, k1).mid() > 0:
            x = h
        else:
            y = h
    return mid((x + y) / 2)


def Phi(d, h, k1):
    g = A(d) * h / (d + 1)
    return integ(lambda s: s.cos() ** (d - 2) * s.sin() ** 2 * (s.cos() - g), h.acos()) - k1 * h ** d


class Dim:
    def __init__(s, d):
        s.d, s.k = d, d - 1; k1 = A(1) / ((d - 1) * d * (d + 1)); h0 = approx_h(d); e = A(10) ** (-14)
        assert Phi(d, h0 - e, k1) > 0 and Phi(d, h0 + e, k1) < 0
        s.h = (h0 - e).union(h0 + e); s.g = A(d) * s.h / (d + 1); s.amax = d * (1 - s.h)

    def dF(s, a):
        d, k = s.d, s.k; c = s.h - a / d; al = c.acos(); sg = al.sin(); psi = a.asin(); b = psi.cos(); S = (al + psi).cos(); dS = -(al + psi).sin() * (1 / (d * sg) + 1 / b)
        return k * S ** (k - 1) * dS * (b - sg) + S ** k * (-a / b - c / (d * sg))

    def I(s, a):
        psi = a.asin(); f = lambda y: y.cos() ** s.k
        return integ(f, (s.h - a / s.d).acos() + psi) + integ(f, (s.h + a / s.d).acos() - psi)

    def M(s, a, psi, top=None):
        al = (s.h + a / s.d).acos() if top is None else top
        return integ(lambda t: (t - psi).cos() ** s.k * (t.cos() - s.g) * t.sin(), al)

    def dM(s, a, psi):
        c = s.h + a / s.d; al = c.acos(); k = s.k
        return -(psi.cos() / s.d) * (al - psi).cos() ** k * (c - s.g) + k * integ(lambda t: (t - psi).cos() ** (k - 1) * (t - psi).sin() * (t.cos() - s.g) * t.sin(), al)

    def dMlong(s, psi):                      # d = 3, a >= g:  d/dpsi of int_0^{pi/2-psi} cos^k(s+psi)(cos s-g) sin s ds
        k = s.k
        return -k * integ(lambda t: (t + psi).cos() ** (k - 1) * (t + psi).sin() * (t.cos() - s.g) * t.sin(), A.pi() / 2 - psi)

    # step 2
    def near_zero(s, a1, n=48):
        S = A(0); worst = None; old = None       # S: lower bound of int_{-x}^{x} F'; on the cell [x,y] the quotient int_{-a}^{a} F' / a is
        for j in range(n):                       # bounded below by (S + (a-x) v)/a, which is monotone in a, so by its values at the ends
            x, y = mid(a1 * j / n), mid(a1 * (j + 1) / n) if j < n - 1 else a1; c = x.union(y); v = lo(s.dF(c)) + lo(s.dF(-c))
            S2 = lo(S + (y - x) * v); new = lo(S2 / y); q = v if j == 0 else (new if new < old else old); S, old = S2, new
            H = q + s.d * lo(s.I(c))
            if not H > 0:
                return None
            worst = H if worst is None or H < worst else worst
        return lo(worst)

    # step 3
    def cell(s, x, y):
        """True if Lambda < 0 on [x,y]"""
        a = x.union(y); psi = a.asin(); m = mid(a); pm = m.asin(); d = s.d; ok = True; best = None
        inside = s.h + y / d < 1
        for case in (0, 1):                  # 0: upper limit al(-a) (needs a <= g); 1: upper limit pi/2 - psi (needs a >= g; only d = 3)
            if case == 0 and x > s.g or case == 1 and (d > 3 or y < s.g):
                continue
            if inside:
                low = s.M(-m, -pm) if case == 0 else s.M(-m, -pm, A.pi() / 2 - pm); dl = s.dM(-a, -psi) if case == 0 else None
                val = s.M(m, pm) - low; der = s.dM(a, psi) + dl if case == 0 else s.dM(a, psi) - s.dMlong(psi)
                L = val + der * (psi - pm)
            else:                            # last cell: al(a) in [0, al(x)], the integrand is >= 0 there
                L = up(s.M(x, psi, top=(s.h + x / d).acos())) - (s.M(-a, -psi) if case == 0 else s.M(-a, -psi, A.pi() / 2 - psi))
            if not L < 0 or inside and not L < val / 3:      # L < 0 is what is needed; the second condition only asks for a comfortable margin
                return None
            best = L if best is None or L.upper() > best.upper() else best
        return up(best * d * (d + 1) / x)

    def far(s, a1):
        end = up(s.amax); stack = [(a1, end)]; n = 0; worst = None
        while stack:
            x, y = stack.pop(); r = s.cell(x, y)
            if r is None:
                assert (y - x) > s.amax / 5000, (s.d, x, y)
                z = mid((x + y) / 2); stack += [(x, z), (z, y)]; continue
            n += 1; worst = r if worst is None or r > worst else worst
        return n, worst


if __name__ == '__main__':
    d0, d1 = (int(v) for v in sys.argv[1:3]) if len(sys.argv) > 2 else (3, 99); t0 = time.time(); summary = [None, None]; done = 0
    for d in range(d0, d1 + 1):
        X = Dim(d)
        if d >= 4:
            assert X.amax < X.g
        a1 = mid(X.amax * A('0.2' if d < 100 else '0.1')); H = X.near_zero(a1); assert H is not None and H > 0, d
        n, w = X.far(a1); assert w < 0; done += 1
        summary = [H if summary[0] is None or H < summary[0] else summary[0], w if summary[1] is None or w > summary[1] else summary[1]]
        if d <= 12 or d % 10 == 0 or d == d1:
            print('d = %4d  c_d = %s  d(1-h) = %s  H >= %.3f on [0,a1]   G <= %.4f on [a1,d(1-h)]  (%d cells)' % (d, X.g.str(12, radius=True), X.amax.str(8, radius=True), float(H.mid()), float(w.mid()), n), flush=True)
    print('verified for all %d integers d in [%d, %d]: Lambda(a) < 0 for 0 < a <= d(1-h).  min of the lower bounds of H: %.4f; max of the upper bounds of G: %.5f;  %.0f s' % (done, d0, d1, float(summary[0].mid()), float(summary[1].mid()), time.time() - t0))
