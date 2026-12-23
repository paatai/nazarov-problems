# Curated by Paata Ivanisvili
# Blind reconstruction (N121, mean width): tests of every step. Evidence only, except the table in part 3 (used in the proof of (2.5)).
import numpy as np, math
from scipy.integrate import quad
rng = np.random.default_rng(4)
print('Curated by Paata Ivanisvili')
f = lambda b, a: np.maximum(abs(b), abs(a))+abs(a)+np.sign(b)*a*np.log(np.maximum(abs(b)/np.maximum(abs(a), 1e-300), 1))*(a != 0)
# 1. pointwise inequality W(b; a_j) >= sum lambda_j f(b, a_j) for mean-zero data
w = 9e9
for _ in range(20000):
    k = rng.integers(2, 7); lam = rng.dirichlet(np.ones(k)*10**rng.uniform(-1, 1)); a = rng.normal(size=k)*10**rng.uniform(-2, 2, k); a -= lam@a; b = rng.normal()*10**rng.uniform(-2, 2)
    s = max(abs(a).max(), abs(b)); w = min(w, (max(b, a.max())-min(b, a.min())-lam@f(b, a))/s)
print('1. pointwise inequality: min of (left-right)/scale over 20000 samples: %.2e (>= 0 up to rounding)' % w)
# 2. closed form of J
def J(ch):
    s, k = math.sin(ch/2), math.cos(ch/2); return .5*(1+s+k+(k*k*math.atanh(s) if k > 0 else 0)-(s*s*math.atanh(k) if s > 0 else 0))
e = 0
for ch in (.1, .7, 1.3, 1.9, 2.6, 3.1):
    g = lambda t: float(f(np.cos(t-ch), np.cos(t))); P = sorted([ch/2+i*np.pi/2 for i in range(5)]+[np.pi/2, 3*np.pi/2]+[(ch+np.pi/2) % (2*np.pi), (ch+3*np.pi/2) % (2*np.pi)]); P = [p for p in P if 0 < p < 2*np.pi]; P = [0]+P+[2*np.pi]
    e = max(e, abs(sum(quad(g, P[i], P[i+1], limit=200)[0] for i in range(len(P)-1))/8-J(ch)))
print('2. J against numerical integration: max error %.1e' % e)
c = np.linspace(1e-4, np.pi-1e-4, 200001); q = np.array([(J(x)-1)/math.sin(x)**2 for x in c[::20]]); print('   min of (J-1)/sin^2 = %.5f at cos = %.3f (used: 0.17)' % (q.min(), math.cos(c[::20][q.argmin()])))
# 3. table for Phi(k) = I(k)+D(k) >= 0 on (0, 1/sqrt 2], I increasing, D decreasing: Phi >= I(left)+D(right)
I = lambda k: 2*k/3+2*k**3/15-1.36*(1-k*k)
D = lambda k: math.log((1+math.sqrt(1-k*k))/k)-1/(1+math.sqrt(1-k*k))
g = [0, .29, .38, .44, .48, .52, .55, .58, .61, .64, .67, .7072]
print('3. ', '; '.join('[%.2f,%.4f]: %.4f%+.4f = %.4f' % (a, b, I(a), D(b), I(a)+D(b)) for a, b in zip(g, g[1:])))
# 4. mean width of conv(z, p_j) against 1 + 0.17 sum lambda_j (1-<p_j,z>^2) and sum lambda_j J, Gaussian sampling in dimensions 2..8
def contact(d, k):
    while True:
        p = rng.normal(size=(k, d)); 
        if rng.random() < .5: p[:, 0] *= 10**rng.uniform(0, 1)
        p /= np.linalg.norm(p, axis=1)[:, None]; r = rng.dirichlet(np.ones(k-1)); v = -(r@p[:-1]); n = np.linalg.norm(v)
        if n < 1e-3: continue
        p[-1] = v/n; lam = np.append(r, n); return p, lam/lam.sum()
m1 = m2 = 9; me = 0
for _ in range(400):
    d = rng.integers(2, 9); p, lam = contact(d, rng.integers(2, 8)); z = rng.normal(size=d); z = p[0]+.3*z*rng.random() if rng.random() < .3 else (-p[0]+.3*z*rng.random() if rng.random() < .5 else z); z /= np.linalg.norm(z)
    G = rng.normal(size=(40000, d)); a = G@p.T; b = G@z; W = np.maximum(a.max(1), b)-np.minimum(a.min(1), b); F = f(b[:, None], a)@lam; t = p@z; N = math.sqrt(math.pi/2)/2
    JJ = sum(l*J(math.acos(max(-1, min(1, x)))) for l, x in zip(lam, t)); m1 = min(m1, N*(W-F).mean()); me = max(me, abs(N*F.mean()-JJ)/(N*F.std()/200)); m2 = min(m2, JJ-1-.17*lam@(1-t*t))
print('4. 400 random configurations, dimensions 2 to 8: min of the sample mean of W - sum lambda_j f: %.1e (>= 0 up to rounding); max deviation of the sample mean of sum lambda_j f from sum lambda_j J: %.1f standard errors; min of sum lambda_j J - 1 - 0.17 sum lambda_j(1-<p_j,z>^2): %.5f (>= 0)' % (m1, me, m2))
# 5. Lemma 3: sum lambda_j (1-<p_j,z>^2) >= eps - sin^2 beta
m = 9
for _ in range(20000):
    d = rng.integers(2, 6); p, lam = contact(d, rng.integers(2, 7)); v = -p[0]+rng.normal(size=d)*10**rng.uniform(-2, .5); v /= np.linalg.norm(v); z = v+rng.normal(size=d)*10**rng.uniform(-2, .3); z /= np.linalg.norm(z)
    m = min(m, lam@(1-(p@z)**2)-(1+(p@v).min())+1-(z@v)**2)
print('5. Lemma 3, 20000 samples: min of left - right = %.2e' % m)
# 6. d = 2: the example; the double cones of (c)
G = (2*(1+2*math.sqrt(2)))/(3*(math.pi+2*math.sqrt(2))); per = 2+4*math.sin(math.pi/8)+math.pi/2
print('6. d = 2: |g-o| = %.6f > (pi/12) * mean width = %.6f' % (G, per/12))
n = 4000000; x = rng.random((n, 2))*2-1; y = x[:, 1]; X = abs(x[:, 0]); ok = (y >= 0) & (X*X+y*y <= 1) & (y <= math.tan(math.pi*3/8)*(1-X)); print('   Monte Carlo centroid %.4f' % y[ok].mean())
for d in (2, 3, 4, 7):
    r = []
    for eta in (.1, .01, .001):
        s = math.sqrt(1-eta**2); a, b = 1+s, 1-s; g0 = (a*(-1+a*d/(d+1))+b*(1-b*d/(d+1)))/(a+b)      # double cone with the vertices -e, e, base at height s
        r.append(g0*(d+1)/(d-1))
    print('   (c) d = %d: |g-o|(d+1)/(d-1) for eta = 0.1, 0.01, 0.001: %s; mean width -> 2 gamma_d' % (d, ' '.join('%.5f' % t for t in r)))
