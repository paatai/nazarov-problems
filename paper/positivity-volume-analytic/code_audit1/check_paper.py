"""Independent checks for the audit of paper/positivity-volume-analytic (evidence only, not part of any proof).
1. recursion (8.3) for the lift to the sphere (exact, symbolic);
2. bounds for the three sides of the rectangle in Lemma 8.1 (numerical quadrature);
3. |U| for |x'| >= 2 by direct integration, without the deformation of the contour;
4. inequality (4.2) in Lemma 4.3 for random conjugation-invariant zero sets (q = 0);
5. numerical constants in (5.2), (5.3), (6.4) and in Appendix A.
"""
import random, math
import sympy as sp
import numpy as np
from scipy.integrate import quad

random.seed(1); np.random.seed(1)

# 1 ---------------------------------------------------------------------------
def lift_ok(n, j, N, Y, ys):
    x0 = sp.symbols('x0'); r2 = sum(y**2 for y in ys)
    c = [sp.Integer(1)]
    i = 0
    while 2*(i+1) <= N-j:
        c.append(-sp.Rational((N-j-2*i)*(N-j-2*i-1), 2*(i+1)*(2*i+2*j+n))*c[i]); i += 1
    F = sp.expand(Y*sum(c[i]*r2**i*x0**(N-j-2*i) for i in range(len(c))))
    lap = sp.expand(sum(sp.diff(F, v, 2) for v in [x0, *ys]))
    return lap == 0 and sp.Poly(F, x0, *ys).is_homogeneous
res = []
for n in (3, 4, 5):
    ys = sp.symbols('y1:%d' % (n+1))
    H = {1: ys[0], 2: ys[0]*ys[1], 3: ys[0]*ys[1]*ys[2], 4: sp.expand(sp.re(1)*(ys[0]**4-6*ys[0]**2*ys[1]**2+ys[1]**4))}
    for j, Y in H.items():
        for N in range(j, j+5):
            res.append(lift_ok(n, j, N, Y, ys))
print('1. lift (8.3): %d cases, all harmonic and homogeneous: %s' % (len(res), all(res)))

# 2 ---------------------------------------------------------------------------
worst = {}
for n in range(3, 10):
    p = (n-4)/2; w = [0, 0]
    for rho in (2, 2.5, 4, 10, 50):
        for x1 in (0, .5, 2, 7, 40):
            f = lambda t: (t*math.sqrt(t*t+4*rho*rho)/rho**2)**p
            hor = quad(f, 0, x1+1, limit=200)[0]/rho
            g = lambda s: (math.hypot(x1+1, s-rho)*math.hypot(x1+1, s+rho)/rho**2)**p
            ver = quad(g, -rho, rho, limit=200)[0]/rho
            bh = (1+x1)**.5 if n == 3 else (2+x1)**(n-3)
            bv = 2*rho if n == 3 else 2*(x1+3)**(n-4)
            w = [max(w[0], hor/bh), max(w[1], ver/bv)]
    worst[n] = tuple(round(v, 3) for v in w)
print('2. Lemma 8.1, (integral)/(printed bound), horizontal and vertical side, must be <= 1:', worst)

# 3 ---------------------------------------------------------------------------
GX, GW = np.polynomial.legendre.leggauss(60)
def panels(cuts):
    x = np.concatenate([(b-a)/2*GX+(a+b)/2 for a, b in zip(cuts, cuts[1:])])
    w = np.concatenate([(b-a)/2*GW for a, b in zip(cuts, cuts[1:])])
    return x, w
def E(z, h, a=-0.5):
    """entire function with (8.1): exp exp minus/plus the Cauchy integral over the boundary of {Re > a, |Im| < h}, pi/2 < h < 3pi/2"""
    z = np.asarray(z, complex)
    x, w = panels([a, 0, .5, 1, 1.5, 2, 2.5, 3, 4]); y, v = panels(np.linspace(-h, h, 7))
    zeta = np.concatenate([x-1j*h, x+1j*h, a+1j*y]); dz = np.concatenate([w, -w, -1j*v]).astype(complex)
    I = (np.exp(np.exp(zeta))*dz)[None, :]/(zeta[None, :]-z.reshape(-1, 1))
    I = (I.sum(1)/(2j*np.pi)).reshape(z.shape)
    inside = (z.real > a) & (abs(z.imag) < h)
    with np.errstate(all='ignore'):
        return np.where(inside, np.exp(np.exp(np.where(inside, z, 0))), 0)-I
def Eval(z):
    """use the contour whose horizontal lines are farther from z"""
    z = np.asarray(z, complex); e1, e2 = E(z, 2.4), E(z, 3.6)
    return np.where(abs(abs(z.imag)-2.4) > abs(abs(z.imag)-3.6), e1, e2)
def U(n, x1, rho):
    s, w = panels(np.linspace(-np.pi/2, np.pi/2, 61))
    k = np.cos(s)**(n-3)*w
    return (Eval(x1+1j*rho*np.sin(s)).real*k).sum()/k.sum()
z0 = np.array([3+1j, 2.5+.3j, 1+1.2j]); z1 = np.array([2+2.3j, 1+6j, -3+1j, 3+3j])
print('3. independence of the contour:', '%.1e' % max(abs(E(z1, 2.45)-E(z1, 3.7))/1), ' |E-exp exp| inside:', abs(Eval(z0)-np.exp(np.exp(z0))).round(3), ' |E| outside:', abs(Eval(z1)).round(3))
out = [(n, x1, r, abs(U(n, x1, r))) for n in (3, 4, 5, 6) for x1 in (0, 1, 2, 2.5, 3) for r in (2, 3, 5, 9)]
print('   max over n = 3..6, x1 <= 3, 2 <= |x\'| <= 9 of |U|: %.3f, of |U|/(1+|x|): %.3f;  exp(exp(3)) = %.1e' % (max(o[3] for o in out), max(o[3]/(1+math.hypot(o[1], o[2])) for o in out), math.exp(math.exp(3))))
print('   for comparison |U| at |x\'| = 1, x1 = 3: ', [round(abs(U(n, 3, 1))) for n in (3, 4, 5)])

# 4 ---------------------------------------------------------------------------
viol = 0; tests = 0
for _ in range(400):
    m0 = random.randint(1, 30); rho = 10**random.uniform(-3, -1.3)
    sp_ = random.choice([.01, .1, 1])
    zs = []
    for _ in range(m0):
        a, b = random.uniform(-.7, .7), abs(random.gauss(0, sp_))
        zs += [complex(a, b), complex(a, -b)] if random.random() < .6 else [complex(a, 0)]
    zs = np.array(zs); zst = zs.real + 1j*abs(zs.imag)
    for _ in range(25):
        t = random.uniform(-.25, .25)
        d = abs(t-zs); near = d < 2*rho; band = abs(t-zs.real) < 2*rho
        Z1 = np.log(3*rho/abs(t-zs.real[band])).sum(); Z2 = (rho**2/np.maximum(d, 2*rho)**2).sum(); Z3 = band.sum()
        S0 = (1/(t-2j*rho-zst)).sum()
        rhs = Z1+3*Z2+Z3+rho*abs(S0)
        ph = np.exp(1j*np.linspace(0, 2*np.pi, 181))
        lhs = max(np.log(abs(t+rho*e-zs)).sum() for e in ph)-np.log(d).sum()
        tests += 1; viol += lhs > rhs+1e-9
print('4. inequality (4.2): %d tests, %d violations' % (tests, viol))

# 5 ---------------------------------------------------------------------------
d = .1; s = 1.
print('5. (5.2): transversal term/delta <= %.4f; exponent -0.49/3+0.02 = %.4f < -1/8; (5.3): 3*3.9+0.04 = %.2f; '
      'log(2+sqrt3) = %.4f <= 4/3; max (1-1/m)^(-m) = %.3f' % (d/16/(2*(s-d)), -.49/3+.02, 3*3.9+.04, math.log(2+3**.5), max((1-1/m)**-m for m in range(2, 200))))
