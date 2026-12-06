import sys
import numpy as np
from fastms import QexpPField, crit_points, trace_all2
from cusp3 import field
c, A, Bq = [float(x) for x in sys.argv[1:4]]
a = A - 0.5 + 1.0 / c; b = Bq + 1.0 / (2 * c * c)
F = field(c, a, b)
r = np.sqrt(c); Bx = r + 1.5
crit, Lp = crit_points(F, Bx, h=0.03)
U = lambda z: F.U(np.array([z]))[0]
sad = np.abs(Lp) > 1
for k in range(len(crit)):
    print("   %s %-24s |w|=%8.4f U=%9.5f" % ("sad" if sad[k] else "max", np.round(crit[k], 5), abs(Lp[k]), U(crit[k])))
zer = np.array([r + 0j, -r + 0j])
for k in np.nonzero(sad)[0]:
    s, w = crit[k], Lp[k]
    if s.real < -1e-9 or s.imag < -1e-9: continue
    desc = 1j * np.exp(-0.5j * np.angle(w))
    st = np.array([s + 1e-7 * desc, s - 1e-7 * desc])
    end, fin = trace_all2(F, st, -1, zer, crit, ds=0.002, nmax=80000, rz=0.005, rc=0.002, box=Bx + 4)
    print("sad", np.round(s, 4), "->", end, np.round(fin, 3))
# path of the right-going separatrix of the upper axis saddle
ax = [k for k in np.nonzero(sad)[0] if abs(crit[k].real) < 1e-6 and crit[k].imag > 0][0]
s, w = crit[ax], Lp[ax]
desc = 1j * np.exp(-0.5j * np.angle(w))
z = s + 1e-7 * (desc if desc.real > 0 else -desc)
pts = []
for it in range(400000):
    n = abs(F.grad(np.array([z]))[0])
    dt = min(0.002 / n, 0.05)
    # RK4 on dz/dt = -grad
    def fgrad(q):
        return -F.grad(np.array([q]))[0]
    k1 = fgrad(z); k2 = fgrad(z + dt / 2 * k1); k3 = fgrad(z + dt / 2 * k2); k4 = fgrad(z + dt * k3)
    z = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    if it % 200 == 0: pts.append((z, U(z)))
    if abs(z - r) < 0.005 or abs(z) > Bx + 3: break
for p, u in pts[::max(1, len(pts) // 40)]:
    print("  path %-22s U=%.4f" % (np.round(p, 4), u))
print("  end", np.round(z, 4))
