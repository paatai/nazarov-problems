# Curated by Paata Ivanisvili
"""Check 1 of PLANAR_LOWER.md (evidence only): the angular second derivative of -I(P,V) for P = b u(w), V = (zeta, -rho0-zeta), also with P x V < 0:
   T_+ >= -max( (b|cos w| - rho0)_+ / sin(w)^2 , -(P x V)/z_P )   (Section 3.3 and Remark 3), and convexity of -a in zeta if P satisfies (*) (Section 3.3, type (C))."""
import random
from mpmath import mp, mpf, sin, cos, log, sqrt, pi, diff
mp.dps = 40; random.seed(5)
def I(P, V):
    c = P[1]*V[0]-P[0]*V[1]; d = V[0]-P[0]
    return c*(log(V[0]/P[0])/d if abs(d) > mpf(10)**-25 else 1/P[0])
n = neg = bad = bad2 = 0; worst = mpf(10); w2 = mpf(10)
while n < 4000:
    R = mpf(random.uniform(1, 1.2113)); r0 = mpf(random.uniform(0.56, float(R))); b = mpf(random.uniform(0.56, 1)); w = pi/2+mpf(random.uniform(0, 1))**0.4*(pi/2-0.02)
    if b*(cos(w)+sin(w)) < -r0: continue                                                  # (*)
    zmax = (sqrt(2*R*R-r0*r0)-r0)/2
    if zmax <= 0: continue
    z = zmax*mpf(random.uniform(0.001, 1)); V = (z, -r0-z); P = lambda t: (b*sin(t), b*cos(t))
    T = diff(lambda t: -I(P(t), V), w, 2); p = P(w); X = p[1]*V[0]-p[0]*V[1]
    B = max(max(0, b*abs(cos(w))-r0)/sin(w)**2, -X/p[0]); n += 1; neg += X < 0
    if T < -B-mpf(10)**-12: bad += 1
    if X < 0: worst = min(worst, T+B)
    g = lambda q: -I(p, (q, -r0-q))-r0*log(q/(2*r0)); c = diff(g, z, 2)
    if c < -mpf(10)**-12: bad2 += 1
print("cases %d, with P x V < 0: %d; bound for T_+ violated: %d (smallest T_+ + bound for P x V < 0: %.3e); -a not convex in zeta: %d" % (n, neg, bad, worst, bad2))
