# Audit check of Section 8 of constructor_A.md (numerical evidence only; needs python-flint).
# (a) |U(x)| off the cylinder |x'| < 2, by direct high-precision integration of the entire function E
#     over the sphere S^{n-2} (no contour deformation), n = 3, 4, 5.
# (b) relative volume of {V > 0} in B(0,R), V(x) = U(x + R e_1) - U(R e_1); prediction: ~ R^{1-n}, n = 3, 4.
#     n = 3: periodic trapezoid rule with 8 e^X + 200 nodes (spectrally accurate);
#     n = 4: exact formula U = (1/rho) Im Ei(e^{x_1 + i rho}) + O(1)  (0 < rho < pi).
import math
import sys
from flint import acb, arb, ctx


def setprec(bits):
    ctx.prec = bits


def gl(n):
    X, W = [], []
    for k in range(n):
        x, w = arb.legendre_p_root(n, k, weight=True)
        X.append(x)
        W.append(w)
    return X, W


def composite(a, b, pieces, G):
    X, W = G
    h = (b - a) / pieces
    out = []
    for j in range(pieces):
        m = a + h * (arb(j) + arb(1) / 2)
        for x, w in zip(X, W):
            out.append((m + h / 2 * x, w * h / 2))
    return out


class Entire:
    """E(z) = e^{e^z} 1_{inside} - (1/2 pi i) int_Gamma e^{e^zeta}/(zeta - z) dzeta, Gamma = boundary of
    {Re > -L, |Im| < c}, c in (pi/2, 3 pi/2); the value does not depend on (c, L): E is entire."""

    def __init__(self, G):
        self.g = {}
        for c in (2.2, 4.0):
            for L in (3.0, 5.0):
                nodes = []
                C, LL = arb(c), arb(L)
                for (t, w) in composite(-LL, arb(6), 14, G):
                    z1, z2 = acb(t, -C), acb(t, C)
                    nodes.append((z1, z1.exp().exp() * w))
                    nodes.append((z2, -(z2.exp().exp()) * w))
                for (t, w) in composite(-C, C, 6, G):
                    z1 = acb(-LL, t)
                    nodes.append((z1, -(z1.exp().exp()) * w * acb(0, 1)))
                self.g[(c, L)] = nodes

    def __call__(self, z, c=None):
        y, x = abs(float(z.imag)), float(z.real)
        if c is None:
            c = 2.2 if abs(y - 2.2) > abs(y - 4.0) else 4.0
        L = 3.0 if abs(x + 3.0) > abs(x + 5.0) else 5.0
        s = acb(0)
        for (zeta, f) in self.g[(c, L)]:
            s += f / (zeta - z)
        s = s / (2 * arb.pi() * acb(0, 1))
        return (z.exp().exp() if (y < c and x > -L) else acb(0)) - s


def part_a():
    setprec(260)
    G = gl(40)
    E = Entire(G)
    print('contour independence of E and sup |E - e^{e^z}|:')
    for z in [(1, .3), (1.5, 3.0), (.5, 5.0), (-1, 1), (2, 1.2), (-6, .5), (3.5, 1.5), (3.5, 1.7)]:
        zz = acb(arb(z[0]), arb(z[1]))
        a, b = E(zz, 2.2), E(zz, 4.0)
        inside = z[0] >= 0 and abs(z[1]) <= math.pi / 2
        print('  z=%s' % (z,), '|difference| = %.1e' % float(abs((a - b)).mid()),
              '|E - e^{e^z} 1_Pi| = %.4f' % float(abs(a - (zz.exp().exp() if inside else 0)).mid()))
    print('(a) U off the cylinder; columns: n, x1, |x\'|, U, |U|/(1+|x|), size e^{e^{x1}} of the integrand')
    worst = {}
    for n in (3, 4, 5):
        for x1 in (0, 1, 2, 3, 4):
            for rho in (2, 3, 6, 12):
                pieces = 4 + int(math.exp(x1) * rho / 6)
                s, tot = arb(0), arb(0)
                for (p, w) in composite(arb(0), arb.pi() / 2, pieces, G):
                    wt = w * p.cos() ** (n - 3)
                    s += wt * E(acb(arb(x1), arb(rho) * p.sin())).real
                    tot += wt
                u = float((s / tot).mid())
                q = abs(u) / (1 + math.hypot(x1, rho))
                worst[n] = max(worst.get(n, 0), q)
                print('  ', n, x1, rho, '%.6f' % u, '%.4f' % q, '%.1e' % math.exp(min(700, math.exp(x1))), flush=True)
    print('largest |U|/(1+|x|):', worst)


def part_b():
    print('(b) {V>0} in B(0,R); columns: n, R, rel. volume, rel.vol*R^{n-1}, largest |x\'| with V>0 (grid to 2.4)')
    for n in ([int(sys.argv[2])] if len(sys.argv) > 2 else [4, 3]):
        for R in ((1.5, 2.0, 2.5, 3.0, 3.5, 4.0) if n == 4 else (1.5, 2.0, 2.5, 3.0)):
            setprec(int(math.exp(2 * R) / math.log(2)) + 120)
            base = arb(R).exp().exp()
            nx, nr, rmax = 60, 48, 2.4
            vol, mx = 0.0, 0.0
            for i in range(nx):
                x1 = -R + (i + 0.5) * 2 * R / nx
                X = x1 + R
                M = 4 * (int(2 * math.exp(X)) + 50)
                if n == 3:
                    quarter = [((2 * arb.pi() * j / M).sin(), 1 if j in (0, M // 4) else 2) for j in range(M // 4 + 1)]
                eX = arb(X).exp()
                for k in range(nr):
                    rho = (k + 0.5) * rmax / nr
                    if x1 * x1 + rho * rho >= R * R:
                        continue
                    if n == 4:
                        v = acb(arb(X), arb(rho)).exp().ei().imag / arb(rho)
                    else:
                        v = arb(0)
                        for (sn, mult) in quarter:
                            s, c = (arb(rho) * sn).sin_cos()
                            v += mult * (eX * c).exp() * (eX * s).cos()
                        v = v * 2 / M
                    if v - base > 0:
                        vol += (2 * R / nx) * (rmax / nr) * rho ** (n - 2)
                        mx = max(mx, rho)
            sph = 2 * math.pi ** ((n - 1) / 2) / math.gamma((n - 1) / 2)
            ball = math.pi ** (n / 2) / math.gamma(n / 2 + 1) * R ** n
            rel = sph * vol / ball
            print('  ', n, R, '%.5f' % rel, '%.4f' % (rel * R ** (n - 1)), '%.3f' % mx, flush=True)


if __name__ == '__main__':
    if 'a' in sys.argv[1]:
        part_a()
    if 'b' in sys.argv[1]:
        part_b()
