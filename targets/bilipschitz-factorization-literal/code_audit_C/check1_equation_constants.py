# Curated by Paata Ivanisvili
# Audit of constructor_C.md (N082): (1) exact equation (3.3)/(3.4) on explicit maps, high precision;
# (2) elementary numerical constants used in the text.
import sympy as sp, mpmath as mp, math, random
mp.mp.dps = 40
x, y = sp.symbols('x y', real=True)
z = x + sp.I*y; zb = x - sp.I*y
dz  = lambda g: (sp.diff(g, x) - sp.I*sp.diff(g, y))/2
dzb = lambda g: (sp.diff(g, x) + sp.I*sp.diff(g, y))/2
def test(h, W, psi, name):
    """U = Re W(h), G = U, F = G/(1+psi).  q := -Lap F / F.  Check (3.3) and (3.4)."""
    hr, hi = sp.expand_complex(sp.expand(h)).as_real_imag()
    hh = hr + sp.I*hi
    U = sp.re(sp.expand(sp.expand_complex(W(hh))))
    G = sp.expand(U); F = G/(1+psi)
    mu = dzb(hh)/dz(hh); p = 2*dz(G); f = 2*dz(F)
    cj = sp.conjugate
    mu2 = sp.expand_complex(mu*cj(mu))
    J = (mu*p - mu2*cj(p))/(1-mu2)
    N = mu*(psi*f + 2*dz(psi)*F) + mu2*(mu*p - cj(p))/(1-mu2)
    lap = lambda g: sp.diff(g, x, 2) + sp.diff(g, y, 2)
    # numerical evaluation with exact derivatives
    e1 = lap(G) - 4*sp.re(sp.expand_complex(dz(J)))
    qF = -lap(F)
    e2 = lap(psi*F) - 4*sp.re(sp.expand_complex(dz(mu*f))) - qF - 4*sp.re(sp.expand_complex(dz(N)))
    e3 = J - mu*f - N
    f1 = sp.lambdify((x, y), [e1, e2, e3, lap(G), lap(F)], 'mpmath')
    worst = 0
    for _ in range(4):
        a, b = mp.mpf(random.uniform(-.6, .6)), mp.mpf(random.uniform(-.6, .6))
        v = f1(a, b)
        worst = max(worst, *(abs(t) for t in v[:3]))
    print(f'{name}: max residual of (3.3), (3.4), J-mu f-N = {mp.nstr(worst, 5)}; Lap G ~ {mp.nstr(abs(v[3]), 5)}, Lap F ~ {mp.nstr(abs(v[4]), 5)}')
R = sp.Rational
test(z + R(1, 10)*zb**2 + R(1, 20)*z*zb, lambda w: w**3 - R(1, 3)*w, R(1, 7)*x*y + R(1, 9)*x**2, 'test 1')
test(z + R(1, 5)*zb + R(1, 12)*zb**3, lambda w: (1+2*sp.I)*w**2 + w**4, R(1, 6)*sp.cos(3*x)*y, 'test 2')

print('\nconstants')
print(' phi0: |w| <=', (1/16)/(1-1/16))
print(' Lemma 5.3 hitting probability log(3/.905)/log 60 =', math.log(3/.905)/math.log(60))
t = .05
print(' Green function of the exterior of B_y, sup bound (1/2pi) log((t^2+.905^2)/(t*.005)) =',
      math.log((t*t + .905**2)/(t*.005))/(2*math.pi))
t0 = 19/20; M = lambda s: (s+t0)/(1+t0*s); Mp = lambda s: (1-t0**2)/(1+t0*s)**2
print(' Moebius map M on D(0,3/4): min|M| =', M(-.75), 'max|M| =', M(.75), "min|M'| =", Mp(.75), "max|M'| =", Mp(-.75))
print(' d_x ratio, 20D_x meets 20D_y: ', (1+20e-4)/(1-20e-4))
print(' cell meeting Delta_0: d_x/d_Q <=', (1+25e-4)/(1-1e-4), ' |z_x-z_Q|/d_Q <=', 25+(1+25e-4)/(1-1e-4))
print(' R_y d_Q/2 <= |z_y-z_Q|-3d_y at |z_y-z_Q|=25 d_Q:', 13, '<=', 25*(1-3e-4)-3)
