# Curated by Paata Ivanisvili
# Sanity test of S1: |G_s| = 2a(s) of the evolution (S an interval of length 1) against R(Delta, sigma_2-s, g(s)+s).
import numpy as np
from test_S2 import evolution, gfun
def Rfun(D, q, g):
    H = D+2*q; best1 = 1+H/(2*g); best2 = np.inf
    for c in np.linspace(D, H+2*g, 42)[1:]:
        L0 = max(4/c, 4/np.pi/np.sqrt(c*c-D*D))
        for L in L0*np.array([1, 1.05, 1.2, 1.5, 2, 3]):
            Pi = 2/np.pi*np.arccos(D/c)-L*q
            p = np.linspace(0, 2/L, 400)
            PZ = max(0, np.max(2/np.pi*np.arccos(np.clip((H+2*g-2*p)/c, -1, 1))-L*p))
            if Pi > PZ: best2 = min(best2, (1-PZ)/(Pi-PZ))
    return best1, best2
rng = np.random.default_rng(5); worst = 0
for trial in range(25):
    N = rng.integers(2, 5)
    lens = rng.exponential(1.0, N)**1.5+0.02; gaps = rng.exponential(rng.choice([0.05, 0.3, 1.0]), N-1)+0.02
    tot = lens.sum(); lens /= tot; gaps /= tot
    x = 0; iv = []
    for i in range(N):
        iv.append((x, x+lens[i])); x += lens[i]+(gaps[i] if i < N-1 else 0)
    so = np.sort(lens)[::-1]; ev = evolution(iv, 300); D = so[0]-so[1]
    line = []
    for idx in [10, 100, 200, 290]:
        s, a = ev[idx]; g = gfun(iv, s)+s; r1, r2 = Rfun(D, so[1]-s, g)
        rat = 2*a/min(r1, r2); worst = max(worst, rat); line.append((round(2*a, 3), round(r1, 3), round(r2, 3)))
    if trial < 10: print(np.round(so, 3), "D=%.3f" % D, line)
print("worst |G|/R:", worst)
