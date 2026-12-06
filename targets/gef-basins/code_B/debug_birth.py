import sys
import numpy as np
from fastms import Field, gef, crit_points, zeros_of, trace_all, trace_all2

seed, t = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
c0, c1 = gef(150, rng), gef(150, rng)
F = Field(np.cos(t) * c0 + np.sin(t) * c1)
z, Lp = crit_points(F, 4.0, h=0.08)
zer = zeros_of(F, 5.5)
s0 = complex(sys.argv[3])
i = int(np.argmin(np.abs(z - s0)))
s, w = z[i], Lp[i]
print("saddle", i, s, abs(w))
near = np.argsort(np.abs(z - s))[:5]
for k in near:
    print("  crit", k, z[k], abs(Lp[k]), "max" if abs(Lp[k]) < 1 else "sad")
al = np.angle(w)
asc = np.exp(-0.5j * al)
for ds in [0.002, 0.0005]:
    st = np.array([s + 1e-7 * asc, s - 1e-7 * asc])
    end, fin = trace_all(F, st, +1, zer, z, ds=ds, nmax=int(40 / ds), rz=0.01, rc=0.002, box=5.5)
    print(ds, end, np.round(fin, 4))
    end, fin = trace_all2(F, st, +1, zer, z, ds=ds, nmax=int(40 / ds), rz=0.01, rc=0.002, box=5.5)
    print("natural-time", ds, end, np.round(fin, 4))
