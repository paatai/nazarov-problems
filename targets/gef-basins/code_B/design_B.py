"""Floating-point design for the bridge ("skeleton loop") configuration of g(z) = z e^z.
U_g = log|z| + x - |z|^2/2 has exactly one saddle s = (1-sqrt5)/2, one maximum m = (1+sqrt5)/2 and one zero 0.
Walls for the ASCENDING flow +grad U from the top corners of the box Q_s to the disk |z - m| <= rm:
  W1 (outer, from top-left corner):  integral curve of e^{+i th} grad U  (grad U crosses W1 to its right),
  W2 (inner, from top-right corner): integral curve of e^{-i th} grad U  (grad U crosses W2 to its left).
Design only; verify_B.py certifies everything with ball arithmetic.
Usage: python3 design_B.py [th] [dx] [dy] [rm]"""
import sys
import numpy as np

S = (1 - np.sqrt(5)) / 2
MX = (1 + np.sqrt(5)) / 2


def L(z):
    return 1 / z + 1


def grad(z):
    return np.conj(L(z)) - z


def curve(z0, th, rm, ds=1e-3, nmax=100000):
    rot = np.exp(1j * th)
    z = z0
    pts = [z]
    for _ in range(nmax):
        def v(q):
            g = grad(q)
            return rot * g / abs(g)
        k1 = v(z); k2 = v(z + ds / 2 * k1); k3 = v(z + ds / 2 * k2); k4 = v(z + ds * k3)
        z = z + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(z)
        if abs(z - MX) <= rm:
            return np.array(pts), True
        if abs(z) > 3:
            return np.array(pts), False
    return np.array(pts), False


def walls(th, dx, dy, rm):
    W1, ok1 = curve(S - dx + 1j * dy, th, rm)
    W2, ok2 = curve(S + dx + 1j * dy, -th, rm)
    return W1, ok1, W2, ok2


if __name__ == "__main__":
    th = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    dx = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
    dy = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
    rm = float(sys.argv[4]) if len(sys.argv) > 4 else 0.4
    W1, ok1, W2, ok2 = walls(th, dx, dy, rm)
    for name, W, ok, sg in (("W1", W1, ok1, -1), ("W2", W2, ok2, +1)):
        d = np.diff(W)
        mid = 0.5 * (W[1:] + W[:-1])
        n = sg * 1j * d / np.abs(d)       # W1: right normal (-i d), W2: left normal (+i d)
        marg = (grad(mid) * np.conj(n)).real
        print("%s reached disk %s  end %s  pts %d  min Im %.3f max |z| %.3f  min margin %.3e  min|z| %.3f" % (
            name, ok, np.round(W[-1], 3), len(W), W.imag.min(), np.abs(W).max(), marg.min(), np.abs(W).min()))
    # separatrix itself
    Ws, oks = curve(S + 1e-6j, 0.0, 0.05)
    print("ascending separatrix reaches max: %s, max Im %.3f, min |z| %.3f" % (oks, Ws.imag.max(), np.abs(Ws).min()))
