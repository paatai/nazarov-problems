# Curated by Paata Ivanisvili
# Hostile audit of n129_C5, Lemma 5.2: phi_Lambda(y) = m! [i lam_1..i lam_n] e^{zy} / y^m; L = 1, S = .44 m; also the saddle point data (a), (b).
import sys, random, math
sys.path.insert(0, '/tmp/pylib')
from flint import arb, acb, ctx
from capa5 import sep
import numpy as np
ctx.prec = 5000
I1 = acb(0, 1)
def phi_all(lam, ys):
    n = len(lam); m = n-1; w = []
    for j in range(n):
        p = acb(1)
        for l in range(n):
            if l != j: p *= I1*(lam[j]-lam[l])
        w.append(1/p)
    f = arb(math.factorial(m)); out = []
    for y in ys:
        v = acb(0)
        for l, a in zip(lam, w): v += a*(I1*l*y).exp()
        out.append(float((abs(v)*f/y**m).log()))
    return out
def saddle(lam, y):
    """alpha, b with sum 1/(alpha+i(b-lam_j)) = y by Newton in the complex plane"""
    n = len(lam); z = complex(n/y, sum(lam)/n)
    for _ in range(200):
        F = sum(1/(z-1j*l) for l in lam)-y; D = -sum(1/(z-1j*l)**2 for l in lam); z -= F/D
    return z.real, z.imag
rnd = random.Random(int(sys.argv[1])); trials = int(sys.argv[2]); s = float(sys.argv[3]); K = 1.36*s*s
up = lo = -9; q1, q2 = 9e9, -9e9; th = 0
ys = [k/12 for k in range(1, 13)]
for t in range(trials):
    m = rnd.choice([1, 2, 3, 4, 6, 9, 14, 20, 30]); n = m+1; S = s*m; kind = rnd.randint(0, 4)
    if kind == 0: l = [rnd.random() for _ in range(n)]
    elif kind == 1: k = rnd.randint(1, n-1); l = [0]*k+[1]*(n-k)
    elif kind == 2: l = [0]*(n-1)+[1]
    elif kind == 3: l = [j/m for j in range(n)]
    else: l = [rnd.betavariate(.3, .3) for _ in range(n)]
    a, b = min(l), max(l)
    if b-a < 1e-6: continue
    l = [S*(u-a)/(b-a) for u in l]; ph = phi_all(sep(l, arb('1e-9')), [arb(y) for y in ys])
    for i in range(12):
        up = max(up, ph[i])                              # against phi(0) = 1
        lo = max(lo, -ph[i]-K*m*ys[i])
        for j in range(i): up = max(up, ph[i]-ph[j]); lo = max(lo, ph[j]-ph[i]-K*m*(ys[i]-ys[j]))
    for i in (0, 5, 11):
        y = ys[i]; al, be = saddle(l, y); th = max(th, S/al)
        F = -n*math.log(y)+al*y-sum(math.log(abs(complex(al, be-u))) for u in l)
        q = ph[i]-F-math.lgamma(m+1)-.5*math.log(n); q1 = min(q1, q); q2 = max(q2, q)
print('s=%.2f: max log|phi(y2)/phi(y1)| (y1<y2) = %.4f;  max log|phi(y1)/phi(y2)|-K m(y2-y1) = %.4f, K = %.4f;  log of |phi|/(m! n^{1/2} F) in [%.3f, %.3f];  max S/alpha = %.4f' % (s, up, lo, K, q1, q2, th))
