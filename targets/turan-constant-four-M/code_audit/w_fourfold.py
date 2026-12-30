# Curated by Paata Ivanisvili
# Resolution of the flagged cases: k=2, degrees (2,2), fourfold real zero t. (a) recompute with the TRUE zeros of the Wronskian of the
# numerical V; (b) solve for V in 60 digits with the exact fourfold zero (Taylor exponents (0,5),(1,4),(2,3) at t) and test (W).
import numpy as np, mpmath as mp
from w_real import solve, value
from w_test import ratio_mp, wron_poly
from numpy.polynomial import polynomial as P

rng = np.random.default_rng(5)
flag = 0; mx = 0; seen = []
for rep in range(12):
    t0 = rng.normal(); t = np.ones(4)*t0
    mu = np.sort(rng.normal(size=2))*10**rng.uniform(-0.5, 0.8); mu = mu-mu.mean()+np.arange(2)*0.3
    for pol in solve(mu, (2, 2), t, rng, 12):
        for q in range(60):
            x = t0+10**rng.uniform(-3, 0)*rng.normal(size=2)
            if abs(x[0]-x[1]) < 1e-4: continue
            a = value(mu, pol, t, x)
            if a > 1:
                b, tt = ratio_mp(mu, pol, x, 60); flag += 1; mx = max(mx, float(b))
                if len(seen) < 4: seen.append((a, float(b), [mp.nstr(z-mp.mpf(float(t0)), 5) for z in tt], x-t0))
print("(a) flagged", flag, "largest ratio with the true zeros", mx)
for s in seen: print("   prescribed-t ratio %.4f, true-zero ratio %.6f, true zeros minus t:" % (s[0], s[1]), s[2], "x-t:", s[3])

# (b) exact fourfold zero at 0 (translation), frequencies +-m: V = <P1 e^{imz}, P2 e^{-imz}>, deg 2,2
mp.mp.dps = 60
def exact_V(m, typ):
    """P1,P2 of degree 2 such that V has exponents typ at 0"""
    if typ == (2, 3): return [[0, 0, 1], [0, 0, 1]]
    # f = P1 e^{imz} + P2 e^{-imz} with a zero of order 5 (6 unknown coefficients, up to a factor) gives the space for (0,5)
    if typ == (0, 5):
        A = mp.matrix(5, 6)
        for r in range(5):
            for c in range(3):
                if r >= c:
                    A[r, c] = (1j*m)**(r-c)/mp.factorial(r-c); A[r, 3+c] = (-1j*m)**(r-c)/mp.factorial(r-c)
        B = A[:, 0:5]; v = mp.lu_solve(B, -A[:, 5]); v = [v[i] for i in range(5)]+[mp.mpc(1)]
        return [v[0:3], v[3:6]]
    if typ == (1, 4):   # z * V', V' = degrees (1,1), zero of order 3
        A = mp.matrix(3, 4)
        for r in range(3):
            for c in range(2):
                if r >= c:
                    A[r, c] = (1j*m)**(r-c)/mp.factorial(r-c); A[r, 2+c] = (-1j*m)**(r-c)/mp.factorial(r-c)
        v = mp.lu_solve(A[:, 0:3], -A[:, 3]); v = [v[i] for i in range(3)]+[mp.mpc(1)]
        return [[0]+v[0:2], [0]+v[2:4]]
rng = np.random.default_rng(1); 
for typ in ((2, 3), (1, 4), (0, 5)):
    worst = 0
    for rep in range(4000):
        m = mp.mpf(float(10**rng.uniform(-1, 1)))
        p1, p2 = exact_V(m, typ)
        lead = p1[2]*p2[2]*(-2j*m)      # Wr(P1 e^{im}, P2 e^{-im}) = lead z^4 + ..., exactly lead*z^4
        x = 10**rng.uniform(-3, 1)*rng.normal(size=2); x = [mp.mpf(float(u)) for u in x]
        f = lambda z: (mp.polyval(list(reversed(p1)), z)*mp.expj(m*z), mp.polyval(list(reversed(p2)), z)*mp.expj(-m*z))
        a, b = f(x[0]), f(x[1]); D = abs((a[0]*b[1]-a[1]*b[0])/lead)
        worst = max(worst, D/(abs(x[1]-x[0])*max(abs(x[0]), abs(x[1]))**4))
    print("(b) exponents at the fourfold zero", typ, "largest ratio", mp.nstr(worst, 12))
