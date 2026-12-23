# Test of the cone identity (4.5) of constructor_A.md (no proof uses it).
# Cone Sigma over the torus link S^1(r1) x S^1(r2) in S^3 (n = 3, d = 4), measure mu = H^3 on Sigma.
# mu is not reflectionless; for such a cone the identity has one more term:
#   int_0^oo s (1+s^2)^(-2) [ D(s) + h . grad u_s(theta) ] ds = u(theta),  |theta| = 1,
# where u is the 1-homogeneous potential (its value on the ray is computed independently, see below).
# theta = (r1,0,r2,0), nu = (r2,0,-r1,0), h = (r1/r2 - r2/r1) nu (mean curvature of the link in S^3).
import numpy as np
from numpy.polynomial.legendre import leggauss
def grid(n, a, b): x, w = leggauss(n); return a+(b-a)*(x+1)/2, (b-a)*w/2
def test(r1, na=120, nr=140, ns=160):
    r2 = np.sqrt(1-r1*r1); A, wa = grid(na, 0, np.pi); B, wb = A, wa            # cos a, cos b are even: factor 4
    x, wx = grid(nr, 0, 1); rho = x/(1-x); wr = wx/(1-x)**2*rho**2             # rho^2 d rho
    ca = np.cos(A)[:, None, None]; cb = np.cos(B)[None, :, None]; R = rho[None, None, :]
    w3 = 4*r1*r2*wa[:, None, None]*wb[None, :, None]*wr[None, None, :]           # dmu
    q = 1+R*R-2*R*(r1*r1*ca+r2*r2*cb)                                          # |theta-y|^2
    nd = R*r1*r2*(ca-cb)                                                       # y.nu ; dist(y,T_theta) = |y.nu|
    t, wt = grid(ns, 0, 1); s = (t/(1-t))**2; ws = wt*2*t/(1-t)**3             # s in (0,oo)
    D = np.array([4*(nd**2*(q+u*u)**-3*w3).sum() for u in s])
    G = np.array([-(nd*(q+u*u)**-2*w3).sum() for u in s])                      # grad u_s(theta) . nu
    # u(theta) = int dsigma(w) int_0^oo (F(theta-rho w)-F(rho w)) rho^2 drho with F = -|.|^(-2)/2; the integral over rho is elementary:
    # u(theta) = -(1/2) int (2c^2-1)(pi-arccos c)(1-c^2)^(-1/2) dsigma(w), c = theta.w = r1^2 cos a + r2^2 cos b
    v, wv = grid(400, 0, 1); a1 = np.pi*v**3; wa1 = np.pi*3*v**2*wv                     # graded towards a = b = 0
    c = r1*r1*np.cos(a1)[:, None]+r2*r2*np.cos(a1)[None, :]; one = 1-c
    one = r1*r1*2*np.sin(a1/2)[:, None]**2+r2*r2*2*np.sin(a1/2)[None, :]**2          # 1-c without cancellation
    f = (2*c*c-1)*(np.pi-2*np.arcsin(np.minimum(1, np.sqrt(one/2))))/np.sqrt(one*(2-one))
    right = -0.5*4*r1*r2*(f*wa1[:, None]*wa1[None, :]).sum()
    left = ((D+(r1/r2-r2/r1)*G)*s*(1+s*s)**-2*ws).sum()
    return left, right, (D*s*(1+s*s)**-2*ws).sum()
for r1 in (np.sqrt(0.5), 0.6, 0.8, 0.35):
    l, r, dpart = test(r1); print('r1 = %.4f  left %.8f  right %.8f  (part with D alone %.8f)' % (r1, l, r, dpart), flush=True)
