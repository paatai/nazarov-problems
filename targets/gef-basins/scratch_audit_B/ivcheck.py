"""Second-library cross-check (mpmath.iv, 80 bits) of every certified predicate of Props. D and B.
Method differs from alib.py: the perturbation enters by direct interval propagation,
f = g + [-e,e]^2, f' = g' + [-e,e]^2, f'' = g'' + [-2e,2e]^2 (e >= 1e-7), then L = f'/f, w = f''/f - L^2.
Cover cells are those selected by aud_D.py / aud_B.py (cells_D.npy, cells_B.npy).
Usage: python3 ivcheck.py D|B"""
import sys
import time
import numpy as np
from mpmath import iv

iv.prec = 80
E = iv.mpf('1e-7').b
I0 = iv.mpc(iv.mpf([-E, E]), iv.mpf([-E, E]))
I2 = iv.mpc(iv.mpf([-2 * E, 2 * E]), iv.mpf([-2 * E, 2 * E]))


def ivc(z):
    return iv.mpc(float(z.real), float(z.imag))


def boxc(x0, x1, y0, y1):
    return iv.mpc(iv.mpf([x0, x1]), iv.mpf([y0, y1]))


C41 = iv.mpf(41) / 20
B5 = iv.mpf(1) / 5


def gD(z):
    z2 = z * z
    z3 = z2 * z
    Ex = iv.exp(B5 * z2 * z2)
    q = z2 - C41
    P1 = 4 * B5 * z3
    P2 = 12 * B5 * z2
    return q * Ex, (2 * z + q * P1) * Ex, (2 + 4 * z * P1 + q * P2 + q * P1 * P1) * Ex


def gB(z):
    Ex = iv.exp(z)
    return z * Ex, (1 + z) * Ex, (2 + z) * Ex


class IVModel:
    def __init__(self, g, rmax):
        self.g, self.rmax = g, rmax
        self.n = 0

    def fq(self, z):
        if not (abs(z) < self.rmax) is True:
            raise ValueError("outside Cauchy disk")
        self.n += 1
        g, g1, g2 = self.g(z)
        f, f1, f2 = g + I0, g1 + I0, g2 + I2
        L = f1 / f
        w = f2 / f - L * L
        return f, f1, f2, L, w

    def grad(self, z):
        L = self.fq(z)[3]
        return L.real - z.real, -L.imag - z.imag


def T(x):
    return x is True


def cover_box(pred, x0, x1, y0, y1, depth=0, maxdepth=14):
    try:
        if T(pred(boxc(x0, x1, y0, y1))):
            return True
    except ZeroDivisionError:
        pass
    if depth >= maxdepth:
        print("   FAIL box", x0, x1, y0, y1)
        return False
    if x1 - x0 >= y1 - y0:
        m = 0.5 * (x0 + x1)
        return cover_box(pred, x0, m, y0, y1, depth + 1, maxdepth) and cover_box(pred, m, x1, y0, y1, depth + 1, maxdepth)
    m = 0.5 * (y0 + y1)
    return cover_box(pred, x0, x1, y0, m, depth + 1, maxdepth) and cover_box(pred, x0, x1, m, y1, depth + 1, maxdepth)


def cover_seg(pred, a, b, maxdepth=22):
    A, D = ivc(a), ivc(b) - ivc(a)
    stack = [(0, 1, 0)]
    while stack:
        k, den, d = stack.pop()
        Tt = iv.mpf([iv.mpf(k) / den, iv.mpf(k + 1) / den])
        if T(pred(A + Tt * D)):
            continue
        if d >= maxdepth:
            print("   FAIL seg", a, b, k, den)
            return False
        stack += [(2 * k, 2 * den, d + 1), (2 * k + 1, 2 * den, d + 1)]
    return True


def cover_circ(pred, c, r, maxdepth=20, n0=64):
    Cc, R = ivc(c), iv.mpf(r)
    tp = 2 * iv.pi
    stack = [(k, n0, 0) for k in range(n0)]
    while stack:
        k, den, d = stack.pop()
        ph = iv.mpf([(tp * k / den).a, (tp * (k + 1) / den).b])
        e = iv.mpc(iv.cos(ph), iv.sin(ph))
        if T(pred(Cc + R * e, e)):
            continue
        if d >= maxdepth:
            print("   FAIL arc", k, den)
            return False
        stack += [(2 * k, 2 * den, d + 1), (2 * k + 1, 2 * den, d + 1)]
    return True


def flux(M, z, n, sign):
    ux, uy = M.grad(z)
    return sign * (ux * n.real + uy * n.imag) > 0


def nonzero_grad(M, z):
    ux, uy = M.grad(z)
    return T(ux > 0) or T(ux < 0) or T(uy > 0) or T(uy < 0)


def run_D():
    DX, DY, YS, Z0, RZ = 0.01, 0.02, 0.26777, 1.43178, 0.15
    YT, YB = YS + DY, YS - DY
    A = np.loadtxt("../scratch_B/verify_D_wall.txt")
    W = A[:, 0] + 1j * A[:, 1]
    M = IVModel(gD, 2)
    res = {}
    for sgn in (1, -1):
        y0, y1 = (YB, YT) if sgn > 0 else (-YT, -YB)
        res['Q%+d Re w<-1' % sgn] = cover_box(lambda z: M.fq(z)[4].real < -1, -DX, DX, y0, y1)
        res['Q%+d sides' % sgn] = (cover_seg(lambda z: M.grad(z)[1] > 0, complex(-DX, y1), complex(DX, y1)) and
                                    cover_seg(lambda z: M.grad(z)[1] < 0, complex(-DX, y0), complex(DX, y0)) and
                                    cover_seg(lambda z: M.grad(z)[0] > 0, complex(-DX, y0), complex(-DX, y1)) and
                                    cover_seg(lambda z: M.grad(z)[0] < 0, complex(DX, y0), complex(DX, y1)))
    res['L'] = cover_seg(lambda z: M.grad(z)[0] < 0, complex(DX, -YT), complex(DX, YT))
    ok = True
    for k in range(len(W) - 1):
        a, b = W[k], W[k + 1]
        d = ivc(b) - ivc(a)
        npl = iv.mpc(d.imag, -d.real)          # -i d
        nmi = iv.mpc(d.imag, d.real)           # i conj(d)
        ok &= cover_seg(lambda z, n=npl: flux(M, z, n, -1), a, b)
        ok &= cover_seg(lambda z, n=nmi: flux(M, z, n, -1), np.conj(a), np.conj(b))
    res['walls'] = ok
    res['circle inflow'] = cover_circ(lambda z, e: flux(M, z, e, +1), complex(Z0, 0), RZ)
    res['circle Rouche'] = cover_circ(lambda z, e: abs(gD(z)[0]) > E, complex(Z0, 0), RZ)

    def nocrit(z):
        g, g1, g2 = gD(z)
        return abs(g1 + I0) - abs(z) * abs(g + I0) > 0
    ok = True
    m, pad = 24, 1e-9
    hs = (2 * RZ + 2 * pad) / m
    for i in range(m):
        for j in range(m):
            x0, x1 = Z0 - RZ - pad + i * hs, (Z0 - RZ - pad + (i + 1) * hs) if i < m - 1 else Z0 + RZ + pad
            y0, y1 = -RZ - pad + j * hs, (-RZ - pad + (j + 1) * hs) if j < m - 1 else RZ + pad
            cx, cy = min(max(Z0, x0), x1), min(max(0.0, y0), y1)
            if (cx - Z0) ** 2 + cy ** 2 > (RZ + 1e-6) ** 2:
                continue
            ok &= cover_box(nocrit, x0, x1, y0, y1)
    res['disk no crit'] = ok
    cells = np.load("cells_D.npy")
    ok = True
    for c in cells:
        ok &= cover_box(lambda z: nonzero_grad(M, z), *c, maxdepth=12)
    res['cover (%d cells)' % len(cells)] = ok
    return res, M.n


def run_B():
    DX = DY = 0.05
    S0, M0, RM = -0.61803, 1.61803, 0.4
    XL, XR = S0 - DX, S0 + DX
    A1, A2 = np.loadtxt("../scratch_B/verify_B_W1.txt"), np.loadtxt("../scratch_B/verify_B_W2.txt")
    W1, W2 = A1[:, 0] + 1j * A1[:, 1], A2[:, 0] + 1j * A2[:, 1]
    M = IVModel(gB, 2.5)
    res = {}
    res['Q Re w<-1'] = cover_box(lambda z: M.fq(z)[4].real < -1, XL, XR, -DY, DY)
    res['Q sides'] = (cover_seg(lambda z: M.grad(z)[1] > 0, complex(XL, DY), complex(XR, DY)) and
                      cover_seg(lambda z: M.grad(z)[1] < 0, complex(XL, -DY), complex(XR, -DY)) and
                      cover_seg(lambda z: M.grad(z)[0] > 0, complex(XL, -DY), complex(XL, DY)) and
                      cover_seg(lambda z: M.grad(z)[0] < 0, complex(XR, -DY), complex(XR, DY)))
    ok = True
    for Wk, s in ((W2, 1), (W1, -1)):
        for k in range(len(Wk) - 1):
            d = ivc(Wk[k + 1]) - ivc(Wk[k])
            n = iv.mpc(-s * d.imag, s * d.real)      # s * i d
            ok &= cover_seg(lambda z, n=n: flux(M, z, n, +1), Wk[k], Wk[k + 1])
    res['walls'] = ok
    res['circle inward'] = cover_circ(lambda z, e: flux(M, z, e, -1), complex(M0, 0), RM)
    ok = True
    m, pad = 32, 1e-9
    hs = (2 * RM + 2 * pad) / m
    for i in range(m):
        for j in range(m):
            x0, x1 = M0 - RM - pad + i * hs, (M0 - RM - pad + (i + 1) * hs) if i < m - 1 else M0 + RM + pad
            y0, y1 = -RM - pad + j * hs, (-RM - pad + (j + 1) * hs) if j < m - 1 else RM + pad
            cx, cy = min(max(M0, x0), x1), min(max(0.0, y0), y1)
            if (cx - M0) ** 2 + cy ** 2 > (RM + 1e-6) ** 2:
                continue
            ok &= cover_box(lambda z: abs(M.fq(z)[4]) < 1, x0, x1, y0, y1)
    res['disk |w|<1'] = ok
    cells = np.load("cells_B.npy")
    ok = True
    for c in cells:
        ok &= cover_box(lambda z: nonzero_grad(M, z), *c, maxdepth=12)
    res['cover (%d cells)' % len(cells)] = ok
    return res, M.n


if __name__ == "__main__":
    t0 = time.time()
    which = sys.argv[1] if len(sys.argv) > 1 else "D"
    res, n = run_D() if which == "D" else run_B()
    for k, v in res.items():
        print("%-28s %s" % (k, "PASS" if v else "FAIL"))
    print("mpmath.iv evaluations: %d, time %.1f s" % (n, time.time() - t0))
    print("ALL IV CHECKS PASSED" if all(res.values()) else "SOME IV CHECK FAILED")
