"""Floating-point design of the verification geometry for g(z) = (z^2 - c) exp(b z^4), c = 41/20, b = 1/5.

Produces (and, when run as a script, saves to design_D.npz):
  ys      : the saddle s_+ = i*ys of U_g on the positive imaginary axis,
  W       : polyline from P0 = (dx, ys+dy) to the circle |z - sqrt(c)| = rz, obtained by integrating the
            rotated field e^{i theta} (-grad U_g), so that -grad U_g crosses W from left to right.
This is design only; all claims are checked by verify_D.py with ball arithmetic.
Usage: python3 design_D.py [theta] [dx] [dy] [rz]"""
import sys
import numpy as np
from scipy.optimize import brentq

C = 41 / 20
B = 1 / 5


def L(z):
    return 2 * z / (z * z - C) + 4 * B * z ** 3


def Lp(z):
    return (-2 * z * z - 2 * C) / (z * z - C) ** 2 + 12 * B * z * z


def grad(z):
    return np.conj(L(z)) - z


def Ufun(z):
    return np.log(np.abs(z * z - C)) + (B * z ** 4).real - 0.5 * np.abs(z) ** 2


def saddle_y():
    # U_y(0, y) = -Im L(iy) - y ;  root in (0.1, 0.5)
    fy = lambda y: (-L(1j * y).imag - y)
    return brentq(fy, 0.1, 0.5, xtol=1e-15)


def rotated_curve(z0, theta, rz, ds=1e-3, nmax=200000):
    zc = np.sqrt(C)
    rot = np.exp(1j * theta)
    pts = [z0]
    z = z0
    for _ in range(nmax):
        def v(q):
            g = -grad(q)
            return rot * g / abs(g)
        k1 = v(z); k2 = v(z + ds / 2 * k1); k3 = v(z + ds / 2 * k2); k4 = v(z + ds * k3)
        z = z + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(z)
        if abs(z - zc) <= rz:
            return np.array(pts), True
        if abs(z) > 3:
            return np.array(pts), False
    return np.array(pts), False


if __name__ == "__main__":
    theta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.15
    dx = float(sys.argv[2]) if len(sys.argv) > 2 else 0.005
    dy = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
    rz = float(sys.argv[4]) if len(sys.argv) > 4 else 0.15
    ys = saddle_y()
    s = 1j * ys
    w = Lp(s)
    print("saddle i*%.12f  w=%s |w|=%.6f  U=%.8f  U(0)=%.8f" % (ys, w, abs(w), Ufun(s), Ufun(0j)))
    # Hessian data on Q
    xs = np.linspace(-dx, dx, 21)
    yy = np.linspace(ys - dy, ys + dy, 201)
    X, Y = np.meshgrid(xs, yy)
    Z = X + 1j * Y
    print("max Re w on Q = %.5f (need < -1)" % Lp(Z).real.max())
    print("min U_y top = %.3e, max U_y bottom = %.3e" % (
        (-L(xs + 1j * (ys + dy)).imag - (ys + dy)).min(), (-L(xs + 1j * (ys - dy)).imag - (ys - dy)).max()))
    yl = np.linspace(-(ys + dy), ys + dy, 2001)
    print("max U_x on left wall x=dx: %.3e" % (L(dx + 1j * yl).real - dx).max())
    P0 = dx + 1j * (ys + dy)
    W, ok = rotated_curve(P0, theta, rz)
    print("theta=%.3f reached disk: %s, end %s, npts %d, max imag %.4f" % (theta, ok, np.round(W[-1], 4), len(W), W.imag.max()))
    # margin along W:  <-grad, n>, n = -i d/|d|
    d = np.diff(W)
    mid = 0.5 * (W[1:] + W[:-1])
    n = -1j * d / np.abs(d)
    marg = ((-grad(mid)) * np.conj(n)).real
    print("min inflow margin along W = %.4e ; min |grad| = %.4e" % (marg.min(), np.abs(grad(mid)).min()))
    side = 1.35796 + 0.43446j
    print("min distance from W to side saddle = %.4f" % np.abs(W - side).min())
    np.savez("design_D.npz", W=W, ys=ys, theta=theta, dx=dx, dy=dy, rz=rz)
