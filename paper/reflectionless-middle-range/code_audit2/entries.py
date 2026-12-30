# Curated by Paata Ivanisvili
# Compares the interval entries of verify_S.cpp (printed by drv.cpp) with the own matrix at random points of its four regions.
# drv.cpp: copy verify_S.cpp next to it, compile with g++ -O2 -march=native -frounding-math -ffp-contract=off -std=c++17 -o drv drv.cpp ; python3 entries.py ./drv
import numpy as np, subprocess, sys
from mat import matrix, geom, SP, L, MM, CERT
rng = np.random.default_rng(8); n = 3000; reg = rng.integers(4, size=n); s = rng.uniform(1.333, 1.4, n); u = np.where(reg < 3, rng.uniform(-30, -1, n), rng.uniform(-2.75, 2.75, n)); v = np.where(reg < 3, rng.uniform(.01, 3.13, n), rng.uniform(.01, 2.75, n))
k = (reg < 3) | ((np.hypot(u, v) > .37) & (np.hypot(u-1, v) > .37)); reg, s, u, v = reg[k], s[k], u[k], v[k]; n = len(s)
out = subprocess.run([sys.argv[1], CERT], input='\n'.join('%d %.17g %.17g %.17g' % t for t in zip(reg, u, v, s)), capture_output=True, text=True).stdout.split('\n')[:n]; E = np.array([[float(x) for x in l.split()] for l in out]).reshape(n, 11, 2)
IJ = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]; bad = 0; worst = 0; wid = 0
for i in range(n):
    si, z = s[i:i+1], np.exp(u[i]); j0, jd = si[0]-.86, si[0]-.65; n0 = 1-(SP-si[0])/2
    if reg[i] == 0: a, om, mode = np.array([z]), v[i:i+1], 'x'
    elif reg[i] == 3: a, om, mode = np.array([np.hypot(u[i], v[i])]), np.array([np.arctan2(v[i], u[i])]), 'o'
    else: a, om, mode = np.array([z if reg[i] == 1 else 1/z]), v[i:i+1], 'o'
    M, H = matrix(si, mode, a, om); M = M[0]; r, R, R2, _, _, pr, pt, _ = [x[0] for x in geom(mode, a, om)]; w = r*R/((1+R2)/2)
    be = [(-si[0]-1, -si[0]-.2, -si[0]-2.6, -si[0]-1.4), (-j0, -j0, -j0-2, -2*jd-2+j0), (MM, MM, MM+2, SP+1.2), (0, 0, 0, 0)][reg[i]]
    if reg[i]:
        if reg[i] == 3: P1 = (u[i]-1)/r; P2 = v[i]/r; B = [[P1, P2], [-P2, P1]]
        else: c, q = pr/R, pt/R; B = [[c, -q], [q, c]]
        S = np.eye(4); S[:2, :2] = B; S[0, 2] = -n0/r; M = S.T @ M @ S
    f = np.array([z**(-b/2) for b in be]) if reg[i] < 3 else np.ones(4); fac = w/z if reg[i] < 2 else w; X = M*np.outer(f, f)*fac**(si[0]-1.4); best = None      # near x and 0 the program uses the factor (w/z)^(s-7/5)
    for sg in (1, -1):                                   # orientation of the tangential direction
        g = np.array([1, sg, 1, 1]); Y = X*np.outer(g, g); t = max(max(E[i, e, 0]-Y[ij], Y[ij]-E[i, e, 1], 0)/abs(X).max() for e, ij in enumerate(IJ)); best = t if best is None else min(best, t)
    worst = max(worst, best); wid = max(wid, (E[i, :, 1]-E[i, :, 0]).max())
print('%d random points in the four regions %s: largest distance of the own entries from the intervals, relative to the largest entry: %.1e; largest width of the intervals %.1e' % (n, [int((reg == q).sum()) for q in range(4)], worst, wid))
