import numpy as np
from explore import g, g1, g2, U, Y, wfun
xs = np.linspace(3.0, 10.0, 70001)
u = U(xs.astype(complex))
du = np.diff(u)
for i in range(1, len(du)):
    if du[i-1] > 0 and du[i] <= 0: print('U|R local max near x=%.5f U=%.6f' % (xs[i], u[i]))
    if du[i-1] < 0 and du[i] >= 0: print('U|R local min near x=%.5f U=%.6f' % (xs[i], u[i]))
# normalized Newton for Y(z) = conj(L) - z = 0 : dY = conj(w) conj(dz) - dz
def newton(z):
    for _ in range(100):
        L = g1(z)/g(z); w = wfun(z)
        F = np.conj(L) - z
        # solve conj(w) conj(u) - u = -F ; write u: system [ -1, conj(w) ; w, -1 ] [u; conj u] = [-F; -conj F]
        cw = np.conj(w)
        det = 1 - abs(w)**2
        u = (F + cw*np.conj(F)) / det   # from -u + cw*ubar = -F, w*u - ubar = -Fbar
        # verify: -u + cw*conj(u) = -F ?
        z = z + u
        if abs(u) < 1e-15*max(1,abs(z)): return z, True
        if abs(z) > 30: return z, False
    return z, False
found = []
for x in np.linspace(3.5, 9.5, 121):
    for y in np.linspace(-3.5, 3.5, 141):
        z, ok = newton(complex(x, y))
        if ok and abs(Y(z)) < 1e-9 and all(abs(z-f) > 1e-7 for f in found): found.append(z)
for z in sorted(found, key=lambda z: (round(z.real,6), z.imag)):
    if 3.5 < z.real < 9.5 and abs(z.imag) < 3.5:
        w = wfun(z); print('  %.12f %+.12fi |w|=%.6f %s U=%.6f' % (z.real, z.imag, abs(w), 'saddle' if abs(w)>1 else 'MAX', U(z)))
