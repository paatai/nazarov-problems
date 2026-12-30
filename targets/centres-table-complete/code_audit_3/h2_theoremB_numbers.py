# Curated by Paata Ivanisvili
# N121, audit 3: numbers in Sections 1 and 2 of HIGHER_2.md (Theorem B, d>=12). Intervals (mpmath iv) where a proof is needed.
import numpy as np, math
from scipy.integrate import quad
from mpmath import iv, mp, mpf
iv.prec = 80; mp.prec = 80
J = lambda c: .5*(1+math.sin(c/2)+math.cos(c/2)+math.cos(c/2)**2*math.atanh(math.sin(c/2))-math.sin(c/2)**2*math.atanh(math.cos(c/2)))
def f(b, a): return max(abs(b), abs(a))+abs(a)+(np.sign(b)*a*max(math.log(abs(b)/abs(a)), 0) if a*b != 0 else 0)
err = 0
for c in np.linspace(.03, math.pi-.03, 60):
    pts = sorted(x % (2*math.pi) for x in [c/2+math.pi/2, c/2+3*math.pi/2, c/2, c/2+math.pi, math.pi/2, 3*math.pi/2, c+math.pi/2, c-math.pi/2, 0])
    pts = [0]+[p for p in pts if p > 1e-9]+[2*math.pi]; v = sum(quad(lambda t: f(math.cos(t-c), math.cos(t)), p, q, limit=200)[0] for p, q in zip(pts, pts[1:]) if q-p > 1e-12)/8
    err = max(err, abs(v-J(c)))
print("Lemma 1.4: max |J - quadrature| = %.1e ; Lemma 1.5: min (J-1)/sin^2 = %.4f (needed .17)" % (err, min((J(c)-1)/math.sin(c)**2 for c in np.linspace(1e-3, math.pi-1e-3, 4000))))
# Lemma 1.3: random test
rng = np.random.default_rng(1); worst = 9
for _ in range(200000):
    n = rng.integers(2, 6); a = rng.normal(size=n)*10**rng.uniform(-1.5, 1.5, n); l = rng.exponential(size=n); 
    if a.max() <= 0 or a.min() >= 0: continue
    s = (l*a)[a > 0].sum(), -(l*a)[a < 0].sum(); l = np.where(a > 0, l/s[0], l/s[1]); l /= l.sum(); b = rng.normal()*10**rng.uniform(-1.5, 1.5); L = max(b, a.max())-min(b, a.min()); worst = min(worst, (L-sum(x*f(b, y) for x, y in zip(l, a)))/L)
print("Lemma 1.3: smallest relative slack %.2e" % worst)
# table of Lemma 1.5, intervals
I = lambda x: iv.mpf(x); cuts = ["0", ".29", ".38", ".44", ".48", ".52", ".55", ".58", ".61", ".64", ".67", ".7072"]; mn = 9
for l, r in zip(cuts, cuts[1:]):
    l, r = I(l), I(r); Il = l*2/3+l**3*2/15-I("1.36")*(1-l*l); s = iv.sqrt(1-r*r); D = iv.log((1+s)/r)-1/(1+s); mn = min(mn, (Il+D).a)
print("Lemma 1.5, table: smallest I(l)+D(r) =", mp.nstr(mpf(mn), 5), " 1/sqrt2<.7072:", bool(I(".7072")**2*2 > 1)); assert mn > 0
# Section 2.7
def data(d):
    n = d-1; k = iv.sqrt(iv.pi)/2*(iv.gamma(I(n+1)/2)/iv.gamma(I(n)/2)); Ad = 1-(2+1/I("0.17"))/d; e0 = (1+1/I("0.34"))/(n*Ad); th = 2*(k-e0); x0, x1 = e0/k, (e0+I("0.5"))/k
    A = 1+I("1.7463")*e0/th; Int = 2*k/n*(x1**n-x0**n); Y = n*(A+2*x1/(th-1))*Int/(1-th**(-n)); return k, Ad, e0, th, x0, x1, A, Int, Y, n-Y*(1+(n-1)/th)
assert ((1+1/I("0.17"))/(1+1/I("0.34"))).b < 1.7463
for d in [11, 12, 13, 14, 20, 50]:
    v = data(d); print("d=%d: k %.5f A_d %.5f e0 %.5f theta %.5f xi0 %.5f xi1 %.5f A %.4f int %.5f Y %.4f bracket %.4f  d/n %.4f" % ((d,)+tuple(float(x.b) for x in v)+(d/(d-1),)))
v = data(12); assert v[3].a > 1 and v[9].a > 12/11
bad = [d for d in range(13, 400) if not (data(d)[3].a > 1 and data(d)[9].a > d/(d-1))]; print("d=13..399: exceptions", bad)
