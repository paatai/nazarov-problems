# Curated by Paata Ivanisvili
# Relation of the identity in 4.1 to the "key equality" (Lemma 3.1) of Engelstein and Guillen-Mola, arXiv:2501.13869:
#   int_{B(x0,r)} |(y-x0)^perp|^2 dmu = (1/2) H . int_{B(x0,r)} (r^2-|y-x0|^2)(y-x0) dmu   (mu n-uniform, C^2 near x0, H = trace of II).
# (1) symbolic: integrating it against (n+3) r (r^2+s^2)^{-(n+5)/2} dr over r > 0 gives 4.1:
#     (n+1) int |(y-x0)^perp|^2 rho^{-n-3} dmu = H . int (y-x0) rho^{-n-1} dmu.
# (2) numerical test of both on the 3-uniform cone x4^2 = x1^2+x2^2+x3^2 at x0 = (1,0,0,1)/sqrt2 (mu = H^3).
import sympy as sp, numpy as np
a, s, r, n = sp.symbols('a s r n', positive=True)
w = (n+3)*r*(r**2+s**2)**(-(n+5)/2)
for N in range(1, 7):
    wN = w.subs(n, N)
    I0 = sp.simplify(sp.integrate(wN, (r, a, sp.oo)))
    I2 = sp.simplify(sp.integrate((r**2-a**2)*wN, (r, a, sp.oo)))
    R = (a**2+s**2)
    print('n=%d:' % N, sp.simplify(I0-R**(-sp.Rational(N+3, 2))) == 0, sp.simplify(I2-sp.Rational(2, N+1)*R**(-sp.Rational(N+1, 2))) == 0)

# cone: point (t w, +-t)/sqrt2 with w in S^2, dH^3 = t^2 dt dw / 2 ; both sheets
x0 = np.array([1., 0, 0, 1])/np.sqrt(2)
gc, wc = np.polynomial.legendre.leggauss(400)
def balls(R):
    # integrals over B(x0,R) of 1, |y_perp|^2 and (R^2-|y-x0|^2)(y-x0).nu ; tangent space at x0: (e1+e4)/sqrt2, e2, e3 ; normal nu = (e1-e4)/sqrt2
    m = mp = mb = 0.
    for sg in (1, -1):
        # |y-x0|^2 = 1+t^2-t(c+sg) for y=(t w, sg t)/sqrt2, c = w1 ; dw = 2 pi dc
        for c, wq in zip(gc, wc):
            p = (c+sg)/2; disc = p*p-1+R*R
            if disc <= 0: continue
            lo, hi = max(0, p-np.sqrt(disc)), p+np.sqrt(disc)
            if hi <= lo: continue
            t = (hi+lo)/2+(hi-lo)/2*gc; wt = (hi-lo)/2*wc
            yn = t*(c-sg)/2
            dm = np.pi*wq*wt*t*t
            m += dm.sum(); mp += (dm*yn**2).sum(); mb += (dm*(R*R-1-t*t+2*t*p)*yn).sum()
    return m, mp, mb
# mean curvature of the cone at |x|=1: principal curvatures in the two directions of S^2: +-1, so |H| = 2 (sign: towards the axis)
for R in (.3, .7, 1., 1.5, 3.):
    m, mp, mb = balls(R)
    print('R=%.1f  mass/(4 pi R^3/3) = %.6f   int |y_perp|^2 = %.8f   (1/2) H.b = %.8f' % (R, m/(4*np.pi*R**3/3), mp, .5*(-2)*mb))
