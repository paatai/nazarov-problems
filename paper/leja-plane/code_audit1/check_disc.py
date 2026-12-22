# Curated by Paata Ivanisvili
# Paper audit 1 of paper/leja-plane, test 2: Section 5 (the disc), the comparison function, the switching rules, kept nodes.
# Random tests of every inequality of Lemmas 5.3-5.5 (numbering of the draft: (F1)-(F6), "exist", "cost") and of the sum over kept
# nodes for hyperbolically separated points. Evidence only.
import numpy as np, math
from scipy.optimize import brentq
rng = np.random.default_rng(5)
lam = brentq(lambda t: math.exp(math.exp(t))*(math.exp(t)-1)-1, .1, .5)
print('Curated by Paata Ivanisvili')
print('lambda = %.8f ; e^(-lambda) = %.5f < 0.783 ; cos(1.46) = %.4f > 2/21 = %.4f' % (lam, math.exp(-lam), math.cos(1.46), 2/21))
Phi = lambda z, a, b: (b*np.log(abs(z+a)/abs(z))+a*np.log(abs(z-b)/abs(z)))/(a+b)
def ab(n): return 10**rng.uniform(-3, 3, n), 10**rng.uniform(-3, 3, n)
n = 400000; a, b = ab(n); M = np.maximum(a, b); m = np.minimum(a, b); e = math.exp(-lam)
def rep(name, v): print('%s: max %.4f <= 0 (%d samples)' % (name, np.max(v), v.size))
x = rng.choice([-1, 1], n)*np.where(rng.random(n) < .5, e*(1+10**rng.uniform(-9, 3, n)), 1+10**rng.uniform(-9, 3, n)*rng.choice([-1, 1], n)*e)
x = np.where(x > 0, x*b, x*a); ok = (x <= -e*a) | (x >= e*b); ok &= (abs(x+a) > 0) & (abs(x-b) > 0)
rep('(F1)', Phi(x[ok], a[ok], b[ok]))
r = 10**rng.uniform(-4, 4, n); t = rng.uniform(0, math.pi, n); z = r*np.exp(1j*t)
rep('(F2)', Phi(z, a, b)-np.log1p(2*m/r))
k = r >= 8*M; rep('(F3) first part', (Phi(z, a, b)-a*b/r**2)[k]); k &= (t <= .73) | (t >= math.pi-.73); rep('(F3) second part', Phi(z, a, b)[k])
t2 = rng.uniform(0, math.pi/3, n); b2 = 10**rng.uniform(-6, -2, n); a2 = 64*b2*10**rng.uniform(0, 4, n); r2 = 8*b2*(a2/64/b2)**rng.random(n)
rep('(F4)', Phi(r2*np.exp(1j*t2), a2, b2))
w = b*(1+rng.random(n)/5*np.exp(2j*math.pi*rng.random(n))); rep('(F5)', Phi(w, a, b))
x = np.where(rng.random(n) < .5, b*(e+10**rng.uniform(-6, 2, n)), -a*(e+10**rng.uniform(-6, 2, n)))
s = np.minimum(abs(x+a), np.minimum(abs(x), abs(x-b)))*rng.random(n); y = s/2*rng.random(n)
rep('(F6)', Phi(x+1j*y, a, b)-4*y**2/s**2)

def ang(z, u, v): return np.angle((v-z)/(u-z))
def seen(name, t, u, v, lo):
    z = np.exp(1j*t); c = abs(ang(z, u(z), v(z))); print('angle of the target interval, %s: min %.4f > %.2f (needed: > pi/100 = 0.0314)' % (name, c.min(), lo))
t = rng.uniform(1e-9, math.pi/3, n); seen('(S2)', t, lambda z: np.full(n, .125), lambda z: 1.25*z.real, .4); seen('(R)', t, lambda z: np.full(n, .125), lambda z: np.full(n, 1.05), .4)
t = rng.uniform(math.pi/3, 2*math.pi/3, n); seen('(U)', t, lambda z: np.full(n, .125), lambda z: np.full(n, .5), .19)
t = rng.uniform(math.pi/3, math.pi-1e-9, n); seen('(S3), (S4)', t, lambda z: np.full(n, -4.), lambda z: np.full(n, -.125), .6)

# costs of events against log R + log 9, with the new reference at the end of the target where R is smallest (t = 0.999)
f = .999; lo = lambda r, u: r/8+f*(u-r/8)
z = r*np.exp(1j*rng.uniform(1e-6, math.pi-1e-6, n)); X = z.real; T = np.angle(z)
def ev(name, k, cost, R, s3=False):
    c = cost[k]-np.log(R[k])-math.log(9); q = R[k]
    print('%s: %d events, max(cost - log R - log 9) = %.3f <= 0, min R = %.3f%s' % (name, k.sum(), c.max(), q.min(), '' if s3 else ' >= 20/19 = 1.0526'))
c1 = np.log(abs(z-b)/r)
ev('(S2)', (X < b/2) & (T <= math.pi/3), c1, b/lo(r, 1.25*X))
ev('(S3)', (X < b/2) & (T > math.pi/3) & (r >= b/8), c1, np.ones(n), True)
ev('(S4)', (X < b/2) & (T > math.pi/3) & (r < b/8), c1, b/lo(r, 4*r))
P = Phi(z, a, b)
ev('(R)', (T <= math.pi/3) & (r <= .9*b), P, b/lo(r, 1.05*r)); ev('(L)', (T >= 2*math.pi/3) & (r <= .9*a), P, a/lo(r, 1.05*r))
nn = lo(r, r/2); k = (T > math.pi/3) & (T < 2*math.pi/3) & (r <= M)
ev('(U)', k, P, np.where(b >= r, b/nn, 1)*np.where(a >= r, a/nn, 1))

# kept nodes: greedy hyperbolic packing with distances >= 2 (every ball of radius 1 has at most N = 1 point), many scales
def packing(kmax=26):
    pts = []
    for i in range(-kmax, kmax):                       # rows y = 2^i, spacing in x for hyperbolic distance about 2 on the row
        y = 2.0**i*rng.uniform(.8, 1.25); dx = 2*math.sinh(1)*y*1.05; X = np.arange(-3000*y, 3000*y, dx)+rng.uniform(0, dx)
        pts.append(X+1j*y)
    Z = np.concatenate(pts); keep = []
    for w in Z[np.argsort(-Z.imag)]:
        if not keep or np.min(np.arccosh(1+abs(np.array(keep[-400:])-w)**2/(2*np.array(keep[-400:]).imag*w.imag))) >= 2: keep.append(w)
    return np.array(keep)
Z = packing(); worst = worstp = -1e9
for _ in range(300):
    a0, b0 = 10**rng.uniform(-3, 3, 2); r, t = abs(Z), np.angle(Z)
    k = ((t <= math.pi/3) & (r > .9*b0)) | ((t >= 2*math.pi/3) & (r > .9*a0)) | ((t > math.pi/3) & (t < 2*math.pi/3) & (r > max(a0, b0)))
    v = Phi(Z[k], a0, b0); worst = max(worst, v.sum()); worstp = max(worstp, np.maximum(v, 0).sum())
print('kept nodes, %d points with hyperbolic distances about >= 2 over many scales: max over 300 pairs (a,b) of the sum of Phi: %.2f, of the sum of the positive parts: %.2f (the proof bounds both by C_2 N)' % (len(Z), worst, worstp))
