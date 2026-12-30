# Curated by Paata Ivanisvili
# Tests for Section 8 (b) of the text on Theorem H+ (kernel facts and the self-interaction inequality).
import warnings
import numpy as np
from scipy import integrate
warnings.filterwarnings("ignore", category=integrate.IntegrationWarning)   # roundoff near the singular point; accuracy 1e-5 is enough
rng = np.random.default_rng(1)

def N(a, b): return 1/(2*np.pi*np.hypot(a, b))
def G(x, y, X, Y): return N(x-X, y-Y)-N(x+X, y-Y)-N(x-X, y+Y)+N(x+X, y+Y)
def dN(a, b): return -a/(2*np.pi*(a*a+b*b)**1.5)            # derivative in the first variable
def Gx(x, y, X, Y): return dN(x-X, y-Y)-dN(x+X, y-Y)-dN(x-X, y+Y)+dN(x+X, y+Y)
def GX(x, y, X, Y): return -dN(x-X, y-Y)-dN(x+X, y-Y)+dN(x-X, y+Y)+dN(x+X, y+Y)
def Gy(x, y, X, Y): return Gx(y, x, Y, X)

# 1. formula for (d_x+d_x')G, sign, and signs of G_x, G_y for |z'| >= 8|z|
z = rng.random((400000, 4))
x, y, X, Y = z.T
rx = np.hypot(x+X, y-Y); rxy = np.hypot(x+X, y+Y)
K1 = (x+X)/np.pi*(rx**-3-rxy**-3)
err = np.abs(Gx(x, y, X, Y)+GX(x, y, X, Y)-K1)/(1+np.abs(Gx(x, y, X, Y)))
print("max rel. error of the formula for (d_x+d_x')G:", err.max(), " min of it:", K1.min())
r = rng.random(400000)*np.pi/2; s = rng.random(400000)*np.pi/2; f = 8*(1+3*rng.random(400000)**3)
a, b, A, B = np.cos(r), np.sin(r), f*np.cos(s), f*np.sin(s)
print("min G_x, G_y for |z'|>=8|z| :", Gx(a, b, A, B).min(), Gy(a, b, A, B).min())

# 2. J and -U_2 on Q_{R1}, R1 = 1
def J(x, y):            # integral of G over the arc |z'|=1 times cos
    g = lambda t: G(x, y, np.cos(t), np.sin(t))*np.cos(t)
    return integrate.quad(g, 0, np.pi/2, epsabs=1e-13)[0]
def tail(x, y):         # int_{|z'|>1} G_x dz'
    g = lambda t, q: Gx(x, y, np.cos(t)/q, np.sin(t)/q)/q**3
    return integrate.dblquad(g, 1e-9, 1, 0, np.pi/2, epsabs=1e-10)[0]
worstJ = worstT = 0
for _ in range(60):
    rr = 0.125*np.sqrt(rng.random()); t = rng.random()*np.pi/2
    x0, y0 = rr*np.cos(t), rr*np.sin(t)
    j = J(x0, y0); T = tail(x0, y0)
    assert j > 0 and T > 0
    worstJ = max(worstJ, j/(x0*y0)); worstT = max(worstT, T/y0)
print("max J/(xy) (text: 2.3):", worstJ, "  max tail of -U_2 over y (text: 2.3):", worstT)
# full quadrant: int_Q G_x = (2/pi) arsinh(y/x)
for x0, y0 in [(1, 1), (0.3, 1), (2, 0.5)]:
    # polar coordinates about z0 with symmetrisation t -> t+pi removes the singularity
    def inner(q):
        tt = (np.arange(4000)+0.5)*2*np.pi/4000
        X = x0+q*np.cos(tt); Y = y0+q*np.sin(tt)
        w = (X > 0) & (Y > 0)
        return np.sum(np.where(w, Gx(x0, y0, X, Y), 0))*q*2*np.pi/4000
    v = integrate.quad(inner, 1e-6, 1, limit=400)[0]+integrate.quad(lambda p: inner(1/p)/p**2, 1e-5, 1, limit=400)[0]
    print("int_Q G_x at", (x0, y0), "=", v, " (2/pi)arsinh(y/x) =", 2/np.pi*np.arcsinh(y0/x0))
