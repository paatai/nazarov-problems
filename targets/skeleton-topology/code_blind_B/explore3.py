import numpy as np
from scipy.integrate import solve_ivp
from explore import g, g1, g2, U, Y, wfun
xs = np.linspace(0.5, 6.0, 55001)
u = U(xs.astype(complex)); du = np.diff(u)
for i in range(1, len(du)):
    if du[i-1] > 0 and du[i] <= 0: print('U|R max x=%.5f U=%.6f' % (xs[i], u[i]))
    if du[i-1] < 0 and du[i] >= 0: print('U|R min x=%.5f U=%.6f' % (xs[i], u[i]))
def newton(z):
    for _ in range(100):
        L = g1(z)/g(z); w = wfun(z); F = np.conj(L) - z
        u = (F + np.conj(w)*np.conj(F)) / (1 - abs(w)**2); z = z + u
        if abs(u) < 1e-15*max(1,abs(z)): return z, True
        if abs(z) > 30: return z, False
    return z, False
found = []
for x in np.linspace(0.5, 10, 191):
    for y in np.linspace(0, 4.5, 91):
        z, ok = newton(complex(x, y))
        if ok and abs(Y(z)) < 1e-9 and z.imag > -1e-9 and all(abs(z-f) > 1e-7 for f in found): found.append(z)
crit = sorted([z for z in found if 0.5 < z.real < 10 and z.imag < 4.5], key=lambda z: (round(z.real,6), z.imag))
for z in crit:
    w = wfun(z); print('  %.10f %+.10fi |w|=%.5f %s U=%.5f' % (z.real, z.imag, abs(w), 'saddle' if abs(w)>1 else 'MAX', U(z)))
np.save('/tmp/crit_upper.npy', np.array(crit))
