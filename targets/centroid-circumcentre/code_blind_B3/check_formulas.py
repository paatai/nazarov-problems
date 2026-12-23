"""Curated by Paata Ivanisvili
Independent check of the algebra behind verify_A.py: the field psi is coded from its definition (Section 4 of blind_reconstruction_B3.md) in 40-digit arithmetic, differentiated numerically in the
Cartesian half plane (y,t), and NN = Sym D psi + (h-t)/4 I, eta = 2 psi + (x.grad) psi are compared with the divided quantities used in verify_A.py. Also: continuity of psi across the interfaces,
and the data on the tight curve. No proof depends on this file.
"""
import json, os, random
import numpy as np
from mpmath import mp, mpf, sin, cos, tan, sqrt, atan2, acos, pi, findroot
import verify_A as V
mp.dps = 40; C = V.C; co = {k: [[mpf(float(q)) for q in r] for r in v] for k, v in C.items() if k != "alpha1"}
h = findroot(lambda h: (acos(h)/2+h*sqrt(1-h*h)/2-h*sqrt(1-h*h))/4-h**3/24, (mpf("0.79"), mpf("0.80")), solver="anderson", tol=mpf(10)**-70); fc = acos(h); m = (1-sin(fc))/h
pol = lambda A, x, z: sum(A[i][j]*x**i*z**j for i in range(len(A)) for j in range(len(A[0])))
b00 = -mpf(1)/8-sum(map(sum, co["be1"]))
Psi1 = lambda f: (f/2+sin(f)*cos(f)/2-h*sin(f))/(4*cos(f)**2); q_ = lambda f: f*tan(f)/4-h/(2*cos(f))+sin(f)**2/8+h*cos(f)/4; C0 = -h*h/24-q_(fc); Psi2 = lambda f: (C0+q_(f))/cos(f)**2
def psiII(y, t):
    s = y+m*t; th = t/(h*s); L = h/8-t/12; return L*(3*s**2-2*s**3)+s*(1-s)**2*pol(co["al1"], s, th), -mpf(1)/8+s/12+(1-s)**2*(b00+s*pol(co["be1"], s, th))
def psiI(y, t):
    r = sqrt(y*y+t*t); f = atan2(y, t); x = f/fc; E = 5*r**2-4*r**3; Q0 = (1-r)**2*(1+2*r)
    aI = x*(pol(co["al1"], r, mpf(1))+h*r/6)+(1-x**2)*x*pol(co["alI"], r, x**2); bI = x**2*(pol(co["be1"], r, mpf(1))-2*b00+mpf(1)/12)+(1-x**2)*pol(co["beI"], r, x**2)
    return Psi1(f)*E+r*(1-r)**2*aI, Psi2(f)*E+(b00-mpf(1)/8)*Q0+r*(1-r)**2*bI
def psiL(y, t):
    p1, p2 = psiII(y, mpf(0)); return p1+t*y*((1-y-t)*pol(co["L1"], y, t)-mpf(1)/12), p2+t*pol(co["L2"], y, t)
def data(psi, y, t):
    e = mpf(10)**-12; d = lambda k, i: ((psi(y+e, t)[k]-psi(y-e, t)[k]) if i == 0 else (psi(y, t+e)[k]-psi(y, t-e)[k]))/(2*e)
    p = psi(y, t); a, b, c, g = d(0, 0), d(0, 1), d(1, 0), d(1, 1); T = (h-t)/4; return a+T, (b+c)/2, g+T, p[0]/y+T, 2*p[0]+y*a+t*b, 2*p[1]+y*c+t*g
random.seed(4); worst = {}
def rec(n, pairs): worst[n] = max([worst.get(n, 0)]+[float(abs(a-b)) for a, b in pairs])
F = V.FLC; arr = lambda *q: [np.array([float(z)]) for z in q]
for _ in range(60):
    s, th = mpf(random.uniform(.05, 1.08)), mpf(random.uniform(.01, .99)); t = s*h*th; y = s-m*t; u, w, v, p, e1, z = data(psiII, y, t); dl, mu = 1-s, 1-th
    for r1, r2, sg in ((dl, mu, mpf(1)), (dl/mu, mpf(1), mu)):
        q = V.secII(F, *arr(dl, mu, r1, r2, sg)); g = lambda k: mpf(float(np.ravel(q[k])[0]))
        rec("II", [(g("X")*dl**2, u-e1), (g("Y"), v-e1), (g("uv2")*dl**2, w*w), (sg*g("c1c")*dl**2, z*z), (sg*g("c1a"), e1), (g("pp"), p-e1), (sg*g("out"), y*y+t*t-1)])
    y, t = mpf(random.uniform(.02, .98)), -mpf(random.uniform(.02, .98)); u, w, v, p, e1, z = data(psiL, y, t); dl, mu = 1-y, -t
    for r1, r2, sg in ((dl, mu, mpf(1)), (dl/mu, mpf(1), mu), (mpf(1), mu/dl, dl)):
        q = V.secL(F, *arr(dl, mu, r1, r2, sg)); g = lambda k: mpf(float(np.ravel(q[k])[0])); rec("L", [(g("X")*sg**2, u-e1), (g("Y"), v-e1), (g("uv2")*sg**2, w*w), (g("c1c")*sg**2, z*z), (g("c1a"), e1), (g("pp"), p-e1)])
    r, f = mpf(random.uniform(.05, .97)), mpf(random.uniform(.03, .999))*fc; y, t = r*sin(f), r*cos(f); u, w, v, p, e1, z = data(psiI, y, t); q = V.secI(F, *arr(r, f)); g = lambda k: mpf(float(np.ravel(q[k])[0])); dl = 1-r
    rec("I", [(g("X")*dl, u), (g("Y"), v), (g("uv2")*dl, w*w), (g("sqr")*dl**2, e1*e1+z*z)]); worst["I perp lower bound - true (must be <= 0)"] = max(worst.get("I perp lower bound - true (must be <= 0)", -9), float(g("pp")*dl-p))
    r = mpf(random.uniform(0.01, 1)); y, t = r*sin(fc), r*cos(fc); rec("continuity on the ray", list(zip(psiI(y, t), psiII(y, t)))); rec("continuity at t=0", list(zip(psiII(r, mpf(0)), psiL(r, mpf(0)))))
    t = h*mpf(random.random()); u, w, v, p, e1, z = data(psiII, 1-m*t, t); rec("slanted line: NNuu = eta1 = (h-t)/4, Z = NNuv = 0, NNvv - eta1 = m/12", [(u, (h-t)/4), (e1, (h-t)/4), (z, 0), (w, 0), (v-e1, m/12)])
    f = mpf(random.uniform(.01, .99))*fc; u, w, v, p, e1, z = data(psiI, sin(f), cos(f)); rec("arc: NNuu = NNuv = eta = 0", [(u, 0), (w, 0), (e1, 0), (z, 0)])
for k, v in worst.items(): print("%-80s %.2e" % (k, v))
