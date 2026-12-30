# Curated by Paata Ivanisvili
# Taylor models of indep_verify.cpp (mode "cells") against 400-digit values of matrix_from_43.py at random points and corners of the cells
import sys, random
sys.argv, cells, npt = ['matrix_from_43.py', sys.argv[1]], sys.argv[2], int(sys.argv[3])
exec(open(__file__.replace('check_cells2', 'matrix_from_43')).read().split("if __name__")[0]); mp.dps = 400; random.seed(8)
lines = open(cells).read().strip().split('\n'); idx = [(d-j, j) for d in range(9) for j in range(d+1)]; bad = tests = 0; mx = 0; big = 0
for c in range(0, len(lines), 12):
    h = lines[c].split(); r, end = int(h[1]), int(h[2]); u0, hu, v0, hv = [mpf(float(q)) for q in h[3:7]]; F = [[mpf(q) for q in l.split()] for l in lines[c+1:c+12]]
    for t in range(npt):
        x, y = [mpf(random.choice([-1, 1, random.uniform(-1, 1)])) for _ in 'xy']; v = v0+hv*y
        if v < 1e-9 or (r < 3 and v > 3.1415): y = mpf(random.uniform(-.9, .3)); v = v0+hv*y
        if end: z = exp(u0)*(1+x)/2; z = max(z, exp(mpf(-190))); x = 2*z/exp(u0)-1; u = log(z)
        else: u = u0+hu*x
        th, ph = random.uniform(.2, 1.3), random.uniform(0, 6.28); X, _ = scaled(r, u, v, [sin(mpf(th))*cos(mpf(ph)), sin(mpf(th))*sin(mpf(ph)), cos(mpf(th))])
        for k in range(11):
            p = sum(q*x**i*y**j for (i, j), q in zip(idx, F[k][1:])); g = abs(p-X[k]); tests += 1; big = max(big, F[k][0])
            if g > F[k][0]+mpf(10)**-200: bad += 1; print('VIOLATION', h, k, mp.nstr(g, 4), mp.nstr(F[k][0], 4))
            elif F[k][0] > 0: mx = max(mx, g/F[k][0])
print('cells %d, tests %d, violations %d, largest ratio error/bound %s, largest bound %s' % (len(lines)//12, tests, bad, mp.nstr(mx, 4), mp.nstr(big, 3)))
