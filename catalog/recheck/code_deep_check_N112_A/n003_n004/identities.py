# Curated by Paata Ivanisvili
"""
Floating point test (quadrature on S^2; NOT part of the proof) of the identities behind (F4) of PROOF_n3_n4.md, with random polynomials, on three explicit smooth
bodies given by their support functions: an ellipsoid with three different axes, h = 1+P4(z)/60+x^2y^2/30, h = 1+P6(z)/50.   Printed residuals (should be ~ 1e-14):
 - trace family: identity (4);  polar family: the same identity for the polar body, transported by theta -> nu (the two halves of (3));
 - total mass of the change of variables theta -> nu (should be 1);  area: the area identity (first special case of (F4));
 - div1, div2: the two divergence identities of arXiv:2612.41854 (Section on n = 3) with a random test function.
Uses the 1-homogeneous extension of h and exact Hessians generated with sympy.   needs numpy, sympy.   Usage: python3 identities.py   (about 15 s)
"""
import numpy as np, sympy as sy
X = sy.symbols('x0:3', real=True); r = sy.sqrt(sum(v * v for v in X))
bodies = {'ellipsoid': sy.sqrt(X[0] ** 2 * sy.Rational(81, 100) + X[1] ** 2 + X[2] ** 2 * sy.Rational(36, 25)),
          'P4 body': r * (1 + sy.Rational(1, 60) * (35 * X[2] ** 4 / r ** 4 - 30 * X[2] ** 2 / r ** 2 + 3) / 8 + sy.Rational(1, 30) * X[0] ** 2 * X[1] ** 2 / r ** 4),
          'deg 6 body': r * (1 + sy.Rational(1, 50) * (231 * X[2] ** 6 / r ** 6 - 315 * X[2] ** 4 / r ** 4 + 105 * X[2] ** 2 / r ** 2 - 5) / 16)}
n = 40
g, w = np.polynomial.legendre.leggauss(n); ph = 2 * np.pi * np.arange(2 * n) / (2 * n)
ct = np.repeat(g, 2 * n); p = np.tile(ph, n); wt = np.repeat(w / 2, 2 * n) / (2 * n); st = np.sqrt(1 - ct ** 2)
u = np.stack([st * np.cos(p), st * np.sin(p), ct], 1); e1 = np.stack([ct * np.cos(p), ct * np.sin(p), -st], 1); e2 = np.stack([-np.sin(p), np.cos(p), 0 * p], 1)
rng = np.random.default_rng(1)
def rand_poly(): return rng.normal(size=(4, 4))
for name, h in bodies.items():
    gr = [sy.diff(h, v) for v in X]; he = [[sy.diff(gi, v) for v in X] for gi in gr]
    fh = sy.lambdify(X, h, 'numpy'); fg = sy.lambdify(X, gr, 'numpy'); fH = sy.lambdify(X, he, 'numpy')
    def data(U):
        """support function h at U: value, grad vector in R^3 (support point), 2x2 matrix A in the frame (E1,E2)"""
        return fh(*U.T), np.stack([np.broadcast_to(q, len(U)) for q in fg(*U.T)], 1), np.array([[np.broadcast_to(q, len(U)) for q in row] for row in fH(*U.T)]).transpose(2, 0, 1)
    H0, P0, HH = data(u)
    v = np.stack([(P0 * e1).sum(1), (P0 * e2).sum(1)], 1)
    A = np.stack([np.stack([np.einsum('ni,nij,nj->n', a, HH, b) for b in (e1, e2)], 1) for a in (e1, e2)], 1)
    F = H0; W = (v * v).sum(1); R = np.sqrt(F * F + W); trA = A[:, 0, 0] + A[:, 1, 1]; det = A[:, 0, 0] * A[:, 1, 1] - A[:, 0, 1] ** 2
    dD = np.einsum('ni,nij,nj->n', v, A, v); dP = W * trA - dD; dS = det
    print(name, 'min det A %.3f' % det.min(), 'range h', F.min(), F.max())
    I = lambda f: (wt * f).sum()
    # div1, div2 for random polynomials phi(F,R)
    for _ in range(2):
        c = rand_poly(); Fi = [F ** i for i in range(4)]; Ri = [R ** i for i in range(4)]
        phi = sum(c[i, j] * Fi[i] * Ri[j] for i in range(4) for j in range(4)); p1 = sum(c[i, j] * i * F ** (i - 1) * Ri[j] for i in range(1, 4) for j in range(4)); p2 = sum(c[i, j] * j * Fi[i] * R ** (j - 1) for i in range(4) for j in range(1, 4))
        d1 = I((2 * F ** 2 - W) * phi - F * W * p1) - I((2 * phi + W * p2 / R) * dS + p1 * dP + F * p2 / R * dD)
        d2 = I(4 * F * W * phi - W ** 2 * p1) - I(phi * dP + (3 * phi + W * p2 / R) * dD)
        # my two families (I_x): <-2F phi + phi_1 W> + int phi dtau + int phi_2/R dD = 0
        d3 = I(-2 * F * phi + p1 * W) + I(phi * trA) + I(p2 / R * dD)
        print('   div1 %.2e div2 %.2e trace family %.2e' % (d1, d2, d3))
    # polar body: radial function at u is 1/h ; its support function at nu=T(theta) ; use change of variables theta->nu with Jacobian F det/R^3
    J = F * det / R ** 3; print('   total mass of T_* : %.12f' % I(J))
    # second family for the polar pulled back: gamma/F^2, alpha/R^2
    al = np.where(W > 1e-14, dD / np.maximum(W, 1e-300), trA / 2); ga = trA - al
    # test function psi(F,R): C_gamma = phi+psi/F^2-psi_F W/(F R^2), J2 = -2psi/R - psi_R W/F^2 integrated against sigma_2 = J sigma_1
    c = rand_poly(); psi = sum(c[i, j] * F ** i * R ** j for i in range(4) for j in range(4)); pF = sum(c[i, j] * i * F ** (i - 1) * R ** j for i in range(1, 4) for j in range(4)); pR = sum(c[i, j] * j * F ** i * R ** (j - 1) for i in range(4) for j in range(1, 4))
    d4 = I((-2 * psi / R - pR * W / F ** 2) * J) + I((psi / F ** 2 - pF * W / (F * R ** 2)) * ga) + I(psi / R ** 2 * al)
    print('   polar family (psi) %.2e' % d4)
    # area identity: <F^2-r^2> with r = radial function of the same body (computed by the polar change of variables): surface area = <F^2-W/2>
    print('   area: <F^2-W/2>-<det A> %.2e' % (I(F ** 2 - W / 2) - I(det)))
