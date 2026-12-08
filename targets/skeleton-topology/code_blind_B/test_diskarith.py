"""Self-test: disk enclosures (own arithmetic) must contain high-precision mpmath values."""
import numpy as np, mpmath as mp
from diskarith import D, fields, load_coeffs
mp.mp.dps = 60
C = load_coeffs('../code_B/g125_coeffs.txt')
Cm = [mp.mpf(float(c)) for c in C]           # exact binary64 values
def exact(z):
    z = mp.mpc(z)
    g = g1 = g2 = g3 = mp.mpc(0)
    for k in range(len(Cm)-1, -1, -1):
        g3 = g3*z + g2; g2 = g2*z + g1; g1 = g1*z + g; g = g*z + Cm[k]
    g2 *= 2; g3 *= 6
    L = g1/g; w = g2/g - L**2; wp = g3/g - 3*(g2/g)*L + 2*L**3
    return dict(g=g, g1=g1, g2=g2, L=L, w=w, Y=mp.conj(L)-z, G=g1-mp.conj(z)*g, wp=wp)
rng = np.random.default_rng(1)
bad = 0; worst = {}
centers = 2.5 + 6*rng.random(40) + 1j*(-2.5 + 5*rng.random(40))
for rad in (0.0, 1e-3, 1e-2):
    Z = D(centers, np.full(40, rad))
    F = fields(C, Z, need_wp=True)
    for i, z0 in enumerate(centers):
        for t in range(3 if rad > 0 else 1):
            if rad > 0:
                ang = rng.random()*2*np.pi; rr = rad*np.sqrt(rng.random())
                zz = mp.mpc(float(z0.real), float(z0.imag)) + mp.mpc(rr*np.cos(ang), rr*np.sin(ang))
            else:
                zz = mp.mpc(float(z0.real), float(z0.imag))
            E = exact(zz)
            for key in ('g','g1','g2','L','w','Y','G','wp'):
                Xd = F[key]; c = Xd.c[i]; r = Xd.r[i]
                d = abs(E[key] - mp.mpc(c.real, c.imag))
                if not np.isfinite(r): continue
                if d > r: bad += 1; print('FAIL', key, z0, rad, float(d), r)
                worst[key] = max(worst.get(key, 0), float(d/r) if r > 0 else 0)
print('containment failures:', bad)
print('max (true error)/(radius):', {k: round(v, 4) for k, v in worst.items()})
# relative radius at a point (rounding error only) and on 1e-3 disks
Z = D(centers, np.zeros(40)); F = fields(C, Z)
print('point eval: max r/|g| =', np.max(F['g'].r/np.abs(F['g'].c)), ' max r_Y =', np.max(F['Y'].r))
Z = D(centers, np.full(40, 1e-3)); F = fields(C, Z)
print('1e-3 disks: median r_Y =', np.median(F['Y'].r), ' median r_w =', np.median(F['w'].r))
