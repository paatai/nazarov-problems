# Curated by Paata Ivanisvili
# (a) rigorous: R_n >= 0.0004 (9/10)^n for 1<=n<=25 (the margin stated by the constructor);
# (b) cross-check of the C++ evaluation of W, W_y, W_q: here [rho^n]F_j is computed by a Cauchy integral (FFT) in rho.
from flint import arb, ctx
import subprocess, numpy as np, random
import audit_c13 as A
ctx.prec = 200
b, c, lam = A.b, A.c, A.lam
def coeffs(n):
    cc = [None]+[arb(c(n, j)) for j in range(1, 5)]; cp = [None]+[(arb(c(n-1, j)) if n > 1 else arb(0)) for j in range(1, 5)]
    return cc, cp
def RdR(n, v, cc, cp):
    s = n*(b[n-1]-b[n]); d = arb(0)
    for j in range(1, 5):
        l = arb(lam[j]); e = (-l*v).exp(); C = cc[j]; D = cp[j]-cc[j]
        s += -4*v*C*l*l*e+(2-v)*C*l*e+n*D*(1-e)
        d += e*(-4*C*l*l+4*v*C*l**3-C*l-(2-v)*C*l*l+n*D*l)
    return s, d
glob = 1e9
for n in range(1, 26):
    g = (arb(9)/10)**n*arb("0.0004"); cc, cp = coeffs(n)
    st = [(float(k), float(k+1)) for k in range(200)]
    while st:
        lo, hi = st.pop(); m = (lo+hi)/2; h = (hi-lo)/2
        val = RdR(n, arb(m), cc, cp)[0]; d = RdR(n, arb(m, h), cc, cp)[1]
        glob = min(glob, float((val/g*arb("0.0004")).mid()))
        if val+d*arb(0, h)-g > 0: continue
        assert h > 1e-10, (n, lo, hi, val/g)
        st += [(lo, m), (m, hi)]
print("(a) R_n >= 0.0004 (9/10)^n proved on [0,200], n<=25; smallest value seen at a centre: %.6f" % glob)
# (b)
bb = np.array([float(b[n].mid()) for n in range(241)])
C = np.zeros((5, 241))
for j in range(1, 5): C[j, 1:] = [float(arb(c(n, j)).mid()) for n in range(1, 241)]
a = np.zeros((5, 241)); a[0] = bb+C[1:].sum(0); a[1:] = -C[1:]
L = [1, 2, 5, 13, 37]; Nf = 4096; r = 0.97; z = r*np.exp(2j*np.pi*np.arange(Nf)/Nf)
def W(y, q):
    s = 0
    for j in range(5):
        F = (1-z**2)*L[j]*((1-q)*(1-z*y)+q*L[j]*(1-z**2))**-1.5
        co = (np.fft.fft(F)/Nf).real[:241]/r**np.arange(241); s += (a[j]*co).sum()
    return s
random.seed(1); mx = 0
for _ in range(12):
    y = random.uniform(-.98, .98); q = 10**random.uniform(-3, -0.05); h = 1e-5
    out = subprocess.run(["/tmp/audit_c2", repr(y), repr(q)], capture_output=True, text=True).stdout.splitlines()[-1]
    v = [float(t) for t in out.replace("[", " ").replace("]", " ").replace(",", " ").split() if t[0] in "-0123456789"]
    w0, wy, wq = v[0], v[2], v[4]; hq = q*1e-5
    e = [abs(W(y, q)-w0), abs((W(y+h, q)-W(y-h, q))/(2*h)-wy)/(1+abs(wy)), abs((W(y, q+hq)-W(y, q-hq))/(2*hq)-wq)/(1+abs(wq))]
    mx = max(mx, *e)
print("(b) largest deviation of W, W_y, W_q (12 random points): %.2e" % mx)
ys = np.linspace(-1, 1, 4001)
from math import sqrt
def W0(y):  # q=0: F_j = L_j(1-rho^2)(1-rho y)^{-3/2}
    n = np.arange(241); t = np.cumprod(np.concatenate([[1], (n[1:]+.5)/n[1:]])); co = t*y**n; co2 = np.concatenate([[0, 0], co[:-2]])
    d = co-co2; return sum(L[j]*(a[j]*d).sum() for j in range(5))
v = [W0(y) for y in ys]; k = int(np.argmin(v)); print("min of W(y,0) on a grid: %.6f at y = %.4f" % (v[k], ys[k]))
