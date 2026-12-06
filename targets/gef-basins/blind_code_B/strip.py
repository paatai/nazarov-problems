import numpy as np, sys
from explore import *
delta, rho, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
ang = np.radians(float(sys.argv[4]))
Z = np.array([delta] + [rho * np.exp(2j * np.pi * k / n) for k in range(n)])
L = Land(Z)
# find rim radius along this angle: max of U along ray
rs = np.linspace(0.5, 2.3, 2000)
pts = delta * 0 + rs * np.exp(1j * ang)
Uv = L.U(pts)
r_rim = rs[np.argmax(Uv)]
print('rim radius along angle: %.4f U=%.4f' % (r_rim, Uv.max()))
rr = np.linspace(r_rim - 0.3, r_rim + 1.0, 131)
P0 = rr * np.exp(1j * ang)
fin, hit = rk4_paths(L, P0, +1, h=0.004, nsteps=8000, targets=Z, rstop=0.02)
cur = None
for r, hh in zip(rr, hit):
    if hh != cur:
        print('  from r=%.4f -> zero %d (%s)' % (r, hh, np.round(Z[hh], 3) if hh >= 0 else None)); cur = hh
