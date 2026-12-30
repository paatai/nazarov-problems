# Curated by Paata Ivanisvili
# Own values of the scaled matrix (matrix_from_43.py, 400 digits) at random points of the cells printed by cells_driver: they must lie in polynomial +- remainder.
import sys, random
from mpmath import mp, mpf, sin, cos
sys.argv, cells, npt = ['matrix_from_43.py', sys.argv[1]], sys.argv[2], int(sys.argv[3])
exec(open(__file__.replace('check_cells', 'matrix_from_43')).read().split("if __name__")[0])
mp.dps = 400; random.seed(5); lines = open(cells).read().strip().split('\n'); idx = [(d-j, j) for d in range(9) for j in range(d+1)]; bad = tests = 0; mxr = 0
for c in range(0, len(lines), 12):
    h = lines[c].split(); r, end = int(h[1]), int(h[2]); u0, hu, v0, hv, TT = map(float, h[3:]); F = [[mpf(q) for q in l.split()] for l in lines[c+1:c+12]]
    for t in range(npt):
        du = 0 if end else hu*random.choice([-1, 1, random.uniform(-1, 1)]); dv = hv*random.choice([-1, 1, random.uniform(-1, 1)])
        if v0+dv < 1e-9: dv += 1e-3*hv
        if r < 3 and v0+dv > 3.1415: dv = random.uniform(-hv, 3.1415-v0)
        u = -random.uniform(80, 200) if end else u0+du
        if r == 3 and v0+dv <= 0: dv = 0
        th, ph = random.uniform(.2, 1.3), random.uniform(0, 6.28); w3 = [sin(mpf(th))*cos(mpf(ph)), sin(mpf(th))*sin(mpf(ph)), cos(mpf(th))]
        X, _ = scaled(r, mpf(u), mpf(v0)+mpf(dv), w3)
        for k in range(11):
            lo = hi = mpf(0)
            for (i, j), a, b in zip(idx, F[k][1::2], F[k][2::2]):
                m_ = mpf(du)**i*mpf(dv)**j; lo += min(a*m_, b*m_); hi += max(a*m_, b*m_)
            gap = max(lo-X[k], X[k]-hi, 0); tests += 1; rem = F[k][0]
            if gap > rem*(1+mpf(10)**-12)+mpf(10)**-60: bad += 1; print('VIOLATION', h, k, mp.nstr(gap, 5), mp.nstr(rem, 5))
            elif rem > 0: mxr = max(mxr, gap/rem)
print('cells %d, tests %d, violations %d, largest ratio error/bound %s' % (len(lines)//12, tests, bad, mp.nstr(mxr, 4)))
