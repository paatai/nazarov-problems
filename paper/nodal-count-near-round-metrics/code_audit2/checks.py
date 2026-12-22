# Curated by Paata Ivanisvili
"""Numerical checks for the paper audit 2 of nodal-count-near-round-metrics (evidence only).

1. Lemma 3.3 (period formula (3.6), area form) and Lemma 3.4 (density of the projected torus), b = b_2.
2. Lemma 9.1(c) and the mean formulas of Sections 9.5 and 10.4.
3. Section 3: means of f along geodesics of exp(2 eps f) g_0 against the averaged function (Lemma 3.2, first order).
4. Formula (2.9) for the Weyl quantization, and the solution of the transport equation (5.6), symbolically.
5. Remark 10.3: Liouville form, on the elliptic billiard-type example S_1, S_2 of a Liouville metric.
6. Lemma 7.1: number of components of {F != 0} in the set P for random data.
"""
import math
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy import ndimage

rng = np.random.default_rng(7)


def b2(z):
    return (z[0]**2 - z[2]**2)*(1 + z[1]**2)


def gradb2(z):
    x, y, w = z
    g = np.array([2*x*(1 + y*y), 2*y*(x*x - w*w), -2*w*(1 + y*y)])
    return g - (g@np.asarray(z))*np.asarray(z)


def level_curve(E, n=4000):
    """Gamma_E for b_2, E in (0, 1), parametrized by the Hamiltonian flow dz/dt = z x grad b (theta_2 = B' t)"""
    th = brentq(lambda t: 1 - math.cos(t)**4 - E, 1e-9, math.pi/2)
    z0 = np.array([math.sin(th), math.cos(th), 0.0])
    f = lambda t, z: np.cross(z, gradb2(z))
    ev = lambda t, z: z[2] if t > 1e-6 else 1.0
    ev.direction = 0
    s = solve_ivp(f, (0, 200), z0, rtol=1e-12, atol=1e-13, events=ev, max_step=0.02)
    hits = [t for t, z in zip(s.t_events[0], s.y_events[0]) if np.abs(z - z0).max() < 1e-6]
    T = hits[0]
    s = solve_ivp(f, (0, T), z0, rtol=1e-12, atol=1e-13, t_eval=np.linspace(0, T, n + 1), max_step=0.02)
    return T, s.y.T


def area_above(E):
    """sigma of the component of {b_2 >= E} around e_1, E > 0"""
    f = lambda t: math.sin(t)*2*0.5*math.acos(min(1.0, E/(1 - math.cos(t)**4)))
    th = brentq(lambda t: 1 - math.cos(t)**4 - E, 1e-9, math.pi/2)
    return quad(f, th, math.pi - th, limit=400)[0]


def check1():
    E = 0.5
    T, Z = level_curve(E)
    h = 1e-4
    dA = (area_above(E - h) - area_above(E + h))/(2*h)      # = 2 pi |dr/dE| = 2 pi/|B'|
    print("1. period of the flow of b on Gamma_E: %.8f, 2 pi/|B'| from the area: %.8f" % (T, dA))
    Bp = 2*math.pi/T
    n = len(Z) - 1
    # torus map x(theta_1, theta_2): theta_1 is a fibre coordinate; the Jacobian does not depend on its choice
    x = rng.normal(size=3); x /= np.linalg.norm(x)
    x = np.array([0.35, 0.8, 0.48]); x /= np.linalg.norm(x)
    v = Z@x
    idx = [i for i in range(n) if v[i]*v[i + 1] < 0]
    res = []
    for i in idx:
        lam = v[i]/(v[i] - v[i + 1]); z = Z[i] + lam*(Z[i + 1] - Z[i]); z /= np.linalg.norm(z)
        tang = np.cross(x, z)
        slope = abs(gradb2(z)@tang)
        dens = Bp/(4*math.pi**2*slope)
        # direct: |d x / d(theta)| by finite differences: rotate the frame (x, xi, z) along Gamma
        dth = 2*math.pi/n
        zp, zm = Z[(i + 2) % n], Z[(i - 2) % n]
        def base(zz):                       # the point of the great circle of zz closest to x
            p = x - (x@zz)*zz
            return p/np.linalg.norm(p)
        dx = (base(zp) - base(zm))/(4*dth)
        res.append((dens, 1/(4*math.pi**2*np.linalg.norm(dx))))
    print("   Lemma 3.4: densities (formula, finite differences):", ["(%.5f, %.5f)" % r for r in res], "number of sheets", len(res))


def check2():
    err = 0
    for _ in range(200):
        x = rng.normal(size=3); x /= np.linalg.norm(x)
        E = rng.uniform(-0.95, 0.95)
        al = 0.5*math.acos(E)
        vals = []
        for ph in (al, -al):
            ct = -(x[0]*math.cos(ph) + x[2]*math.sin(ph))/x[1]
            s = 1/math.sqrt(1 + ct*ct)
            z = np.array([s*math.cos(ph), s*ct, s*math.sin(ph)])
            assert abs(z@x) < 1e-10
            t = np.cross(x, z); q = 1e-6
            f = lambda w: (w[0]**2 - w[2]**2)/(w[0]**2 + w[2]**2)
            vals.append(abs(f(z*math.cos(q) + t*math.sin(q)) - f(z*math.cos(q) - t*math.sin(q)))/(2*q))
        err = max(err, abs(abs(vals[0] - vals[1]) - 4*(1 - E*E)*abs(x[0]*x[2])/abs(x[1]))/(1 + max(vals)))
    # means over great circles
    m = 0
    for _ in range(50):
        z = rng.normal(size=3); z /= np.linalg.norm(z)
        u = np.cross(z, [0.3, 0.5, 0.9]); u /= np.linalg.norm(u); w = np.cross(z, u)
        t = 2*np.pi*np.arange(64)/64
        p = np.outer(np.cos(t), u) + np.outer(np.sin(t), w)
        m = max(m, abs((8/3*(p[:, 2]**4 - p[:, 0]**4)).mean() - b2(z)), abs((p[:, 0]**4).mean() - 3/8*(1 - z[0]**2)**2),
                abs((p[:, 1]**2).mean() - (1 - z[1]**2)/2))
    print("2. Lemma 9.1(c): relative error %.1e; means over great circles: error %.1e" % (err, m))


def check3():
    """geodesic flow of exp(2 eps f) g_0: Hamiltonian exp(-eps f)|xi|; orbit averages of f against b along the orbit"""
    f = lambda x: 8/3*(x[2]**4 - x[0]**4) + 0.3*x[1]**3 + 0.2*x[0]*x[1]
    gf = lambda x: np.array([-32/3*x[0]**3 + 0.2*x[1], 0.9*x[1]**2 + 0.2*x[0], 32/3*x[2]**3])
    fb = lambda z: b2(z) - 0.1*z[0]*z[1]           # mean of x0 x1 over C_z is -z0 z1/2, odd parts vanish
    out = []
    for eps in (0.04, 0.02, 0.01):
        x0 = np.array([0.2, 0.55, 0.8]); x0 /= np.linalg.norm(x0)
        v = np.cross(x0, [0.9, 0.1, 0.3]); v /= np.linalg.norm(v)
        y0 = np.concatenate([x0, v*math.exp(eps*f(x0))])

        def rhs(t, y):
            x, xi = y[:3], y[3:]
            n = np.linalg.norm(xi); e = math.exp(-eps*f(x))
            g = gf(x); g = g - (g@x)*x
            return np.concatenate([e*xi/n, e*n*eps*g - (e*n)*x])      # tangential force and constraint force
        L = 2*math.pi*round(60/eps/6)
        s = solve_ivp(rhs, (0, L), y0, rtol=1e-10, atol=1e-11, dense_output=True, max_step=0.1)
        t = np.linspace(0, L, 60000)
        Y = s.sol(t)
        w = np.sin(np.pi*t/L)**4; w /= w.sum()          # smooth weights
        F = np.array([f(Y[:3, k]) for k in range(len(t))])@w
        Zt = np.cross(Y[:3].T, Y[3:].T); Zt /= np.linalg.norm(Zt, axis=1)[:, None]
        B = np.array([fb(z) for z in Zt])@w
        H = [math.exp(-eps*f(Y[:3, k]))*np.linalg.norm(Y[3:, k]) for k in (0, -1)]
        out.append((eps, F, B, (F - B)/eps, abs(H[1] - H[0])))
    print("3. orbit averages of f and of the averaged function:", ["eps=%.2f: %.5f, %.5f, quotient of the difference and eps %.3f" % o[:4] for o in out])


def check4():
    th, h = sp.symbols('theta h', real=True)
    S, A, g, k = [sp.Function(n)(th) for n in ('S', 'A', 'g', 'k')]
    # Weyl quantization of a = g(theta) I^2 + k(theta) I :  -h^2 (g d^2 + g' d + g''/4) + (h/i)(k d + k'/2)
    u = sp.exp(sp.I*S/h)*A
    Pu = -h**2*(g*u.diff(th, 2) + g.diff(th)*u.diff(th) + g.diff(th, 2)*u/4) + h/sp.I*(k*u.diff(th) + k.diff(th)*u/2)
    e = sp.expand(sp.simplify(Pu*sp.exp(-sp.I*S/h)))
    X = 2*g*S.diff(th) + k
    L0 = (g*S.diff(th)**2 + k*S.diff(th))*A
    L1 = (X*A.diff(th) + X.diff(th)*A/2)/sp.I
    print("4. (2.9): order h^0:", sp.simplify(e.coeff(h, 0) - L0), " order h^1:", sp.simplify(e.coeff(h, 1) - L1))
    # transport equation (5.6) in one variable direction: omega.d beta = fh - m
    s, nu, om, q, m = sp.symbols('s nu omega q m', real=True)
    beta = sp.Function('beta')(th)
    fh = m + om*beta.diff(th)
    c0 = sp.exp(sp.I*s*nu*beta)
    mu1 = 2*s*om*q - 2*s**2*nu*m
    print("   (5.6):", sp.simplify(2*s/sp.I*om*c0.diff(th) + (2*s*om*q - mu1 - 2*s**2*nu*fh)*c0))


def check5():
    """Liouville metric (a1(P1)+a2(P2))(dP1^2+dP2^2): S = int sqrt(a1+c) +- int sqrt(a2-c) are eikonal functions with a common density"""
    x, y, c = sp.symbols('x y c', real=True)
    a1, a2 = sp.Function('a1')(x), sp.Function('a2')(y)
    lam = a1 + a2
    u, v = sp.sqrt(a1 + c), sp.sqrt(a2 - c)
    rho = 1/(u*v)                         # density with respect to the area measure lam dx dy
    e1 = sp.simplify((u**2 + v**2)/lam - 1)
    d = [sp.simplify(sp.diff(rho*u, x) + sgn*sp.diff(rho*v, y)) for sgn in (1, -1)]   # lam div(rho grad S), conformal invariance
    b1, b2_ = sp.symbols('beta1 beta2', positive=True)
    A1sq = (1 + b1/b2_)/4
    print("5. Remark 10.3: eikonal", e1, " divergence", d, " A_1^2/beta_1 - (1/beta_1+1/beta_2)/4 =", sp.simplify(A1sq/b1 - (1/b1 + 1/b2_)/4))


def check6():
    worst = 0
    for _ in range(40):
        a = rng.uniform(0, 2*np.pi); d = rng.uniform(0.5, 2.6)
        x1, x2 = np.array([np.cos(a), np.sin(a)]), np.array([np.cos(a + d), np.sin(a + d)])
        A2 = rng.uniform(0.3, 0.9)
        r = rng.uniform(5, 25)
        be = rng.uniform(0, 2*np.pi, 2)
        lm, lp = math.floor((be[0] - r)/math.pi), math.ceil((be[0] + r)/math.pi)
        t1 = np.linspace(math.pi*lm, math.pi*lp, 60*(lp - lm) + 1)
        t2 = np.linspace(be[1] - r, be[1] + r, int(40*r))
        T1, T2 = np.meshgrid(t1, t2, indexing='ij')
        M = np.linalg.inv(np.array([x1, x2]))
        y = np.einsum('ij,jkl->ikl', M, np.array([T1 - be[0], T2 - be[1]]))
        pert = 0.05*(1 - A2)*np.sin(1.3*y[0] + 0.7*y[1] + 0.4*np.sin(0.9*y[1]))
        F = np.cos(T1) + A2*np.cos(T2) + pert
        n = ndimage.label(F > 0)[1] + ndimage.label(F < 0)[1]
        assert n <= lp - lm + 1, (n, lp - lm + 1)
        worst = max(worst, n/(lp - lm + 1))
    print("6. Lemma 7.1: components of {F != 0} in P at most l_+ - l_- + 1 in all 40 examples; largest quotient %.2f" % worst)


if __name__ == "__main__":
    for c in (check1, check2, check3, check4, check5, check6):
        c()
