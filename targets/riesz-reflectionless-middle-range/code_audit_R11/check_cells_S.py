# Curated by Paata Ivanisvili
# Models of indep_verify_S.cpp (mode "cells": polynomials in x, y, sigma plus remainder) against 400-digit values of matrix_S.py at random points (p,s) of the boxes
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); cells, npt = sys.argv[2], int(sys.argv[3])
exec(open(os.path.join(HERE, 'matrix_S.py')).read().split("if __name__ == '__main__'")[0]); mp.dps = 400; random.seed(8)
lines = open(cells).read().strip().split('\n'); idx = [(d-j, j) for d in range(9) for j in range(d+1)]; bad = tests = 0; mx = big = 0
for c in range(0, len(lines), 12):
    h = lines[c].split(); r, end = int(h[1]), int(h[2]); u0, hu, v0, hv, s0, hs = [Fr(float(q)) for q in h[3:9]]; F = [[mpf(q) for q in l.split()] for l in lines[c+1:c+12]]
    for t in range(npt):
        x, y, sg = [Fr(random.choice([-1, 1, random.uniform(-1, 1)])) for _ in 'xys']; v = v0+hv*y
        if v < Fr(1, 10**9) or (r < 3 and v > Fr(31415, 10**4)): y = Fr(random.uniform(-.9, .3)); v = v0+hv*y
        setS(s0+hs*sg); xx = Q(x)
        if end: z = max(exp(Q(u0))*(1+xx)/2, exp(mpf(-190))); xx = 2*z/exp(Q(u0))-1; u = log(z)
        else: u = Q(u0+hu*x)
        X = scaledS(r, u, Q(v), unit()); mon = [xx**i*Q(y)**j for i, j in idx]; ps = [Q(sg)**k for k in range(4)]
        for k in range(11):
            p = sum(ps[l]*sum(a*b for a, b in zip(F[k][1+45*l:46+45*l], mon)) for l in range(4)); g = abs(p-X[k]); tests += 1; big = max(big, F[k][0])
            if g > F[k][0]+mpf(10)**-200: bad += 1; print('VIOLATION', h, k, mp.nstr(g, 4), mp.nstr(F[k][0], 4))
            elif F[k][0] > 0: mx = max(mx, g/F[k][0])
print('boxes %d, tests %d, violations %d, largest ratio error/bound %s, largest bound %s' % (len(lines)//12, tests, bad, mp.nstr(mx, 4), mp.nstr(big, 3)))
