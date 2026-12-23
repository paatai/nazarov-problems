# Curated by Paata Ivanisvili
"""Independent evaluation of the function E(s) of (6.6) directly from its definition, of (S1)-(S3), of F(q) = (1-s^2)^(-(n-1)/2) E(s) against the program,
of A_1, J_phi2 by quadrature of the definition in Lemma 7.1, and of the numerical constants in the text. mpmath; evidence only."""
from mpmath import mp, mpf, quad, sqrt, cos, sin, acos, atan, tan, pi, log, gamma, findroot, matrix, inf
import sys, os; mp.dps = 20
def eta_(d):
    f = lambda h: (d-1)*d*quad(lambda a: cos(a)**(d-2)*(cos(a)-h), [0, acos(h)])-h**d
    a, b = mpf('.3'), 1-mpf(10)**-12
    for _ in range(60):
        m = (a+b)/2
        if f(m) > 0: a = m
        else: b = m
    return (a+b)/2
def setup(d):
    h = eta_(d); n = d-1; r = (((1/mpf(n))-h**n/d*(1-sqrt(1-h*h)))/(1-h))-1; a0 = acos(h); t0 = tan(a0); return h, n, r, a0, t0
def calE(d, s, P):
    h, n, r, a0, t0 = P; p0 = acos(s); de = atan(r*s/sqrt(1-s*s)); As = acos(h-s/d); lo = max(de, -a0)
    return n*d*quad(lambda w: sin(p0-w)**(n-1)*(cos(w)-h), [lo, (lo+As)/2, As])-sin(p0-As)**n*cos(As)
print("d, c_d, (S1) t0^2 < rho, (S2) eps < eta, (1+rho)eps^2 < 1, (S3) s_+ < gamma, max of E(s)/s^2 over 60 points of (-eps,s_+), E near 0, F against the program")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code'))
import circumradius_functions as cf
from flint import arb
for d in (3, 4, 5, 7, 10, 30, 125, 1000):
    P = setup(d); h, n, r, a0, t0 = P; g = d*h/(d+1); eps = d*(1-h); sp = t0/sqrt(t0**2+r**2)
    pts = [-eps+(sp+eps)*(mpf(i)+mpf('.5'))/60 for i in range(60)]; v = max(calE(d, s, P)/s**2 for s in pts)
    F = cf.Fixed(d); dm = 0; ee = d*t0**2/2
    for s in (-eps*mpf('.8'), -eps*mpf('.3'), sp*mpf('.4'), sp*mpf('.9')):
        q = s/sqrt(1-s*s)/ee; a = calE(d, s, P)*(1-s*s)**(-mpf(n-1)/2); x0 = arb(-1) if d == 3 and q < -1/float(F.rhohat.mid()) else None
        dm = max(dm, abs(a-mpf(float(F.F(arb(float(q)), 0, x0const=x0)[0].mid()))))
    print("%5d %.6f  %s %s %s %s  %.5f  %.1e  %.1e"%(d, g, t0**2 < r, eps < h, (1+r)*eps**2 < 1, sp < g, v, calE(d, mpf(10)**-4, P), dm), flush=True)
