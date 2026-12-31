# Curated by Paata Ivanisvili
"""Tests (not proofs) of the elementary constants and lemmas of the paper."""
import numpy as np, math, random
from martin import Martin
rng = np.random.default_rng(3); random.seed(3)

# 1. Lemma "position of the mass": last inequality for N >= 200
N = np.exp(np.linspace(math.log(200), 60, 200001))
v = N*(0.42/(2*np.log(N)+4.84)-1/(10*np.log(N)))
print('1. min over N>=200 of N(.42/(2L+4.84)-1/(10L)) =', v.min(), '(must be >= 1)')
# and the lemma itself for random sets
worst = 9e9
for tr in range(1000):
    n = rng.integers(2, 6)
    le = np.exp(rng.uniform(-6, 0, n)); le[rng.integers(0, n)] = 1.5
    ga = np.exp(rng.uniform(-16, -3, n-1))
    s = le.sum(); le /= s; x = 0; c = []
    for i in range(n):
        c.append((x, x+le[i])); x += le[i]+(ga[i] if i < n-1 else 0)
    try: M = Martin(c)
    except Exception: continue
    h = M.heights(); i0 = int(np.argmax(h)); d = 1-2*max(h)
    if d > .1 or d < 1e-10: continue
    for side in (1, -1):
        j = i0; g = 0
        while 0 <= j+side < n:
            g += ga[j] if side == 1 else ga[j-1]
            j += side
            q = le[j:].sum() if side == 1 else le[:j+1].sum()
            G = min(g, q/200)
            worst = min(worst, d*10*math.log(q/G)/q)
print('   smallest d(S)*10 log(q/G)/q over random sets =', worst, '(must be >= 1)')

# 2. Lemma on sequences: smallest masses for random values and weights
worst = 0
for tr in range(4000):
    n = random.randint(1, 60); vals = sorted([random.random()**random.choice([1, 3, 8]) for _ in range(n)], reverse=True)
    if random.random() < .3: vals = [2.0**(-random.choice([1, .1, .03])*k) for k in range(n)]
    wt = [10**random.uniform(-3, 3) for _ in range(n)]; P = 10**random.uniform(-3, 3)
    ws = sorted(set(vals+[0.0]))
    mu = []
    for i in range(n):
        best = 0
        for w in ws:
            Nw = sum(wt[j] for j in range(n) if vals[j] > w)
            if vals[i] > w: best = max(best, (vals[i]-w)/(P+Nw)*wt[i])
        mu.append(best)
    # smallest w with N(w) <= 2P
    for w in ws:
        if sum(wt[j] for j in range(n) if vals[j] > w) <= 2*P: break
    worst = max(worst, w/max(sum(mu), 1e-300))
print('2. largest quotient (threshold)/(sum of masses) =', worst, '(the lemma says <= 10)')

# 3. cost of a far cluster
lam = 1+np.exp(np.linspace(-20, 10, 200001))
print('3. max of (1/pi) lam arcsin(1/lam) =', (lam*np.arcsin(1/lam)/np.pi).max(), '<= 1/2')
x = .5+np.exp(np.linspace(-20, 8, 1000)); l = x/np.sqrt((x-.5)*(x+.5)); p = x-.5
print('   lambda^2 = 1+1/(4p(1+p)): error', np.abs(l**2-1-1/(4*p*(1+p))).max()/1e8, '; lambda <= 1+1/(2 sqrt p):', bool((l <= 1+.5/np.sqrt(p)+1e-9).all()))

# 4. the content of a short cluster if T = K: max of u_S on Q against lambda |Q|/2
for p in (.05, .3, 2., 20.):
    q = 1e-3; M = Martin([(-.5, .5), (.5+p, .5+p+q)]); xq = .5+p+q/2
    print('4. p = %g: max_Q u_S / (lambda |Q|/2) = %.7f' % (p, M.heights()[1]/(xq/math.sqrt(xq*xq-.25)*q/2)))

# 5. Lemma "edge": e_- + e_+ <= (1+2r) M, integral of n(s) s^{-1/2}, expansion (c)
w1 = w2 = w3 = 0
for tr in range(1500):
    r = 10**rng.uniform(-4, -2); comps = [(-.5, .5)]; k = rng.integers(1, 6)
    cuts = np.sort(rng.uniform(0, 1, 2*k))**rng.choice([1, 2, 4])*r
    N = [(.5+cuts[2*i], .5+cuts[2*i+1]) for i in range(k) if cuts[2*i+1]-cuts[2*i] > 1e-6*r]
    if len(N) < 1 or cuts[0] < 1e-7: continue
    if any(N[i+1][0]-N[i][1] < 1e-5*r for i in range(len(N)-1)): continue
    M = Martin(comps+N); meas = sum(b-a for a, b in N); ep = 0; pieces = []
    for i in range(len(N)):
        xx, u = M.on_comp(i+1); f = u/np.sqrt(xx*xx-.25)
        ep += 2/np.pi*np.sum(.5*(f[1:]+f[:-1])*np.diff(xx)); pieces.append((N[i][1]-.5, u.max()))
    w1 = max(w1, ep/((1+2*r)*meas))
    I = 0; last = 0; far = sorted(pieces)
    for j, (sfar, _) in enumerate(far):
        I += max(h for (t, h) in far if t >= sfar)*2*(math.sqrt(sfar)-math.sqrt(last)); last = sfar
    w2 = max(w2, I/meas)
    La = 6.; b = La*math.sqrt(r)*np.exp(1j*rng.uniform(-1.4, 1.4)); v = 0
    for i in range(len(N)):      # v = H_K[u_E] with the Poisson kernel of the strip, both sides of the slit
        xx, u = M.on_comp(i+1); bb = np.arccosh(2*xx)
        ker = ((1/np.tan((b-1j*bb)/2)).real+(1/np.tan((b+1j*bb)/2)).real)/(2*np.pi)
        f = u*ker/np.sqrt(xx*xx-.25); v += np.sum(.5*(f[1:]+f[:-1])*np.diff(xx))
    w3 = max(w3, abs(v-ep*(1/b).real)/((La**-2+abs(b)**2)*meas*(1/b).real))
print('5. e(E)/((1+2r)M) <= %.4f (must be <= 1); (b): constant %.3f; (c): constant %.3f' % (w1, w2, w3))

# 6. Lemma "outer components": measure of the components at a distance >= rho against 2 d(E)
w = 0
for tr in range(2000):
    rho = .2; n = rng.integers(1, 5); eta = 10**rng.uniform(-5, -3)
    pos = np.sort(rng.uniform(.02, 1.0, n)); le = eta*rng.dirichlet(np.ones(n)); 
    N = [(.5+pos[i], .5+pos[i]+le[i]) for i in range(n)]
    if any(N[i+1][0]-N[i][1] < 1e-9 for i in range(n-1)): continue
    M = Martin([(-.5, .5)]+N); far = sum(b-a for a, b in N if a-.5 >= rho); d = M.measure()-2*max(M.heights())
    if far > 1e-6: w = max(w, far/(2*d))
print('6. (outer measure)/(2 d(E)) <= %.4f (must be <= 1)' % w)
