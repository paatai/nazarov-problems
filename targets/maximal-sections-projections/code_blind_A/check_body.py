"""Curated by Paata Ivanisvili

Numerical check of the construction in blind_reconstruction_A.md (Claim 1, d = 4).

Builds the profile of a body of revolution from the invariant curve of the map F,
solves the two scalar conditions for (C, lambda), and then computes P_K and M_K
by quadratures that do not use the formulas of the proof.
"""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar, fsolve

eps = float(sys.argv[1]) if len(sys.argv) > 1 else 0.005
a0, a1 = 0.50, 0.70
r0, r1 = 0.48, 0.72
va, vs, vb, vc, vd = 0.22, 0.44, 0.76, 0.80, 0.93
R = np.sqrt(1 - eps**2)

phi = lambda v: v/np.sqrt(1 - v*v)
phiinv = lambda t: t/np.sqrt(1 + t*t)
phiR = lambda r: r/np.sqrt(R*R - r*r)
zC = lambda v, C: np.sqrt((2 - v*v)*(1 - v*v) + C*(1 - v*v)**1.5)/v


def smooth_step(x):
    x = np.clip(x, 0.0, 1.0)
    f = lambda t: np.where(t > 0, np.exp(-1.0/np.maximum(t, 1e-300)), 0.0)
    return f(x)/(f(x) + f(1 - x))


chi = lambda v: 1 - smooth_step((v - vb)/(vc - vb))                 # 1 for v<=vb, 0 for v>=vc
chi1 = lambda v: smooth_step((v - va)/(vs - va))*(1 - smooth_step((v - vc)/(vd - vc)))
bump = lambda v: smooth_step((v - 0.80)/0.09)*(1 - smooth_step((v - 0.89)/0.09))


def F(v, z):
    z1 = (np.cbrt(2*v**3 - (v + eps*z)**3) - v)/eps
    r = v + eps*z1
    v2 = phiinv(2*phiR(r) - phi(v))
    return v2, (r - v2)/eps


def Ftilde(v, z, C):
    """F with the error of the ODE curve removed for v >= vc (cf. Lemma 4)."""
    v2, z2 = F(v, z)
    w2, u2 = F(v, zC(v, C))
    err = u2 - zC(w2, C)
    return v2, z2 - (1 - chi(v))*err


def curve(C, n=400):
    top = vd
    A = Ftilde(top, zC(top, C), C)[0]
    v = np.linspace(A, top, n, endpoint=False)
    z = zC(v, C)
    V, Z = [v[::-1]], [z[::-1]]
    while v.max() > va - 0.02:
        v, z = Ftilde(v, z, C)
        V.append(v[::-1]); Z.append(z[::-1])
    V = np.concatenate(V); Z = np.concatenate(Z)
    order = np.argsort(V)
    V, Z = V[order], Z[order]
    keep = np.concatenate(([True], np.diff(V) > 1e-9))
    return CubicSpline(V[keep], Z[keep])


class Body:
    def __init__(self, C, lam, N=20001):
        self.zeta = curve(C)
        v = np.linspace(0, 1, N)
        E = np.zeros_like(v)
        ins = (v > va) & (v < vd)
        E[ins] = chi1(v[ins])*((v[ins] + eps*self.zeta(v[ins]))**3 - v[ins]**3)
        E += eps*lam*bump(v)
        self.v = v
        self.rp = np.cbrt(v**3 + E)
        self.rm = np.cbrt(v**3 - E)
        # x-coordinates as functions of the normal angle psi (v = sin psi): dx = -tan(psi) dr
        self.vp = CubicSpline(self.rp, v)      # v_+(r)
        self.vm = CubicSpline(self.rm, v)      # v_-(r)

    def width(self, r):
        # w(r) = int_r^1 (phi(v_+)+phi(v_-)) dr, substitution r = sin t
        t = np.linspace(np.arcsin(r), np.pi/2, 4001)
        rr = np.sin(t)
        gp = np.where(rr > 0.9999, rr, phi(np.minimum(self.vp(rr), 1 - 1e-12))*np.cos(t))
        gm = np.where(rr > 0.9999, rr, phi(np.minimum(self.vm(rr), 1 - 1e-12))*np.cos(t))
        return np.trapezoid(gp + gm, t)

    def x_table(self, M=8001):
        t = np.linspace(0, np.pi/2, M)
        rr = np.sin(t)
        with np.errstate(divide='ignore', invalid='ignore'):
            gp = np.where(rr > 0.9999, rr, phi(np.minimum(self.vp(rr), 1 - 1e-12))*np.cos(t))
            gm = np.where(rr > 0.9999, rr, phi(np.minimum(self.vm(rr), 1 - 1e-12))*np.cos(t))
        from scipy.integrate import cumulative_simpson
        Xp = cumulative_simpson(gp[::-1], x=-t[::-1], initial=0)[::-1]
        Xm = -cumulative_simpson(gm[::-1], x=-t[::-1], initial=0)[::-1]
        return rr, Xp, Xm


def conditions(C, lam):
    b = Body(C, lam)
    rr, Xp, Xm = b.x_table()
    w = CubicSpline(rr, Xp - Xm)
    w1 = float(w(r1))
    V1 = quad(lambda s: 2*s*w(s), r1, 1, epsabs=1e-13, epsrel=1e-12, limit=400)[0]
    q = R*R - r1*r1
    return np.array([(w1 - 2*np.sqrt(q))/eps**2, (V1 - 4/3*q**1.5)/eps**2])


def solve():
    sol = fsolve(lambda p: conditions(*p), [0.0, 0.5], epsfcn=1e-6, xtol=1e-10)
    return sol, conditions(*sol)


if __name__ == "__main__":
    print("eps", eps, "R", R)
    (C, lam), res = solve()
    print("C, lambda", C, lam, "residual/eps^2", res)

    def g0(l):
        # limit function g(0, lambda) of Section 6 for the cut-offs of this file
        D = lambda x: (3*x*x*zC(x, 0.0)*chi1(x) + l*bump(x))**2/(9*x*x*(1 - x*x)**1.5)
        I = quad(lambda x: float(D(x))/x**3, r1, 0.98, limit=400)[0]
        return 2*I - 2*np.sqrt(1 - r1*r1)/r1**2
    print("limit values: C = 0, lambda_* =", brentq(g0, 0, 20))
    b = Body(C, lam)
    rr, Xp, Xm = b.x_table()
    print("max |r_+ - v|, |r_- - v|:", np.abs(b.rp - b.v).max(), np.abs(b.rm - b.v).max())
    # the profile f(x): upper boundary
    xs = np.concatenate([Xm, Xp[::-1][1:]])
    fs = np.concatenate([rr, rr[::-1][1:]])
    f = CubicSpline(xs, fs)
    xl, xr = xs[0], xs[-1]

    def section(s, h):
        # 3-volume of K cap {y1 = s x + h}
        g = lambda x: f(x)**2 - (s*x + h)**2
        grid = np.linspace(xl, xr, 2001)
        val = np.where(grid > -9, g(grid), 0)
        pos = np.where(val > 0)[0]
        if len(pos) == 0:
            return 0.0
        i, j = pos[0], pos[-1]
        a = xl if i == 0 else brentq(g, grid[i-1], grid[i])
        c = xr if j == len(grid)-1 else brentq(g, grid[j], grid[j+1])
        X, W = np.polynomial.legendre.leggauss(400)
        X = 0.5*(c - a)*X + 0.5*(a + c); W = 0.5*(c - a)*W
        return np.sqrt(1 + s*s)*np.pi*np.dot(W, np.maximum(g(X), 0))

    target = 4*np.pi/3*R**3
    print("c1 =", target, " c2 =", 4*np.pi/3)
    # support function h(psi) from the profile, for the independent brightness check
    psi = np.concatenate([np.arcsin(b.v), np.pi - np.arcsin(b.v)[::-1][1:]])
    rad = np.concatenate([b.rp, b.rm[::-1][1:]])
    XX = np.concatenate([CubicSpline(rr, Xp)(b.rp), CubicSpline(rr, Xm)(b.rm)[::-1][1:]])
    hh = XX*np.cos(psi) + rad*np.sin(psi)
    H = CubicSpline(psi, hh)
    print("max |h-1| =", np.abs(hh - 1).max())

    def brightness(a):
        # volume of the 3-dimensional projection, a = <u,e>, from its support function
        X, W = np.polynomial.legendre.leggauss(600)
        beta = 0.5*np.pi*(X + 1); W = 0.5*np.pi*W
        c = np.sqrt(1 - a*a)*np.cos(beta)
        dc = -np.sqrt(1 - a*a)*np.sin(beta)
        ddc = -np.sqrt(1 - a*a)*np.cos(beta)
        p = np.arccos(c)
        sp = np.sin(p)
        dp = -dc/sp
        ddp = (-ddc - np.cos(p)*dp**2)/sp
        ht = H(p); h1 = H(p, 1)*dp; h2 = H(p, 2)*dp**2 + H(p, 1)*ddp
        return 2*np.pi/3*np.dot(W, ht*(h2 + ht)*(ht*np.sin(beta) + h1*np.cos(beta)))

    print("  a      M_K(u)      (M-c1)/(c2-c1)   P_K(u)-c2")
    for a in [0.05, 0.2, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.99]:
        s = a/np.sqrt(1 - a*a)
        opt = minimize_scalar(lambda h: -section(s, h), bracket=(-0.3, 0.0, 0.3), tol=1e-12)
        M = -opt.fun
        print(f"{a:5.2f}  {M:.9f}  {(M-target)/(4*np.pi/3-target):+.6f}   {brightness(a)-4*np.pi/3:+.2e}")
