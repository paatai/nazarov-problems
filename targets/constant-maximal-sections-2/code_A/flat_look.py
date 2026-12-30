# Curated by Paata Ivanisvili
# Look at one minimiser of flat_cell.py: directions, m-values, ridge amplitudes.
import numpy as np, sys
from flat_cell import Flat, LM
N = int(sys.argv[1]); lat = sys.argv[2]; sd = int(sys.argv[3]); sigma = float(sys.argv[4])
k2 = (0, 1) if lat == 'sq' else (-0.5, np.sqrt(3)/2)
F = Flat(N, (1, 0), k2, sigma)
rng = np.random.default_rng(sd)
c = rng.normal(size=F.n)*np.exp(-F.hl/(1+2*rng.random()))/F.hl
c /= np.sqrt(2*np.sum(F.hl**2*c**2))
c, f, mm, E = LM(F, c, it=1000)
print("f", f)
A = F.quad(c); Eq = A @ c
rows = []
for d in range(F.nd):
    I = np.nonzero(F.dirn == d)[0]
    amp = np.sqrt(sum(2*(F.xl[i]*c[F.self[i]])**2 for i in I if F.self[i] >= 0))
    q = np.sqrt(2*np.sum(Eq[I]**2))
    rows.append((amp, tuple(F.X[I[0]]), mm[I[0]], q, [float("%.2e" % (F.xl[i]*c[F.self[i]])) for i in I if F.self[i] >= 0]))
rows.sort(key=lambda t: -t[0])
for r in rows[:24]:
    print("amp %.2e" % r[0], "dir", r[1], "m %.3f" % r[2], "rms of [(d_u g)^2]_u %.2e" % r[3], r[4])
