# Curated by Paata Ivanisvili
# Own test of Lemma 6.2, Proposition 6.3, Theorem 4(b), (c), Corollary 6 and Remark 6.4.
import numpy as np, itertools
def e(p): return np.exp(2j*np.pi*sum(2.**(-i-1) for i in range(20) if p >> i & 1))
sg = lambda p: bin(p).count('1')
E = np.array([e(p) for p in range(256)])
W = lambda p, z: np.prod(z-E[:p]) if p else 1.0
print('Lemma 6.2(a):', max(abs(abs(W(p, E[p]))/2.**sg(p)-1) for p in range(256)))
rng = np.random.default_rng(3); b = c1 = c2 = 9
for _ in range(20000):
    s = rng.integers(1, 8); m = 2**s; q = rng.integers(m); rho = 1+2/m*rng.choice([1, 1+rng.random(), 5]); z = rho*np.exp(2j*np.pi*rng.random()); z1 = rng.choice([1, .5, rho])*np.exp(2j*np.pi*rng.random()); z3 = (3+rng.exponential())*np.exp(2j*np.pi*rng.random())
    b = min(b, np.prod([1+abs(z1)**(2**i) for i in range(s) if q >> i & 1])/abs(W(q, z1)) if W(q, z1) != 0 else 9); c1 = min(c1, abs(W(m, z))/(2.**(1-sg(q))*abs(W(q, z)))); c2 = min(c2, abs(W(m, z3))/(2.**(s-sg(q))*abs(W(q, z3))))
print('Lemma 6.2(b), (c1), (c2): smallest quotient (must be >= 1):', b, c1, c2)
def pts(r, m, alpha):
    I = len(r)-1; y = [0j]; g = [0.]; lab = [(0, 0)]; acc = np.log(r[0])
    for i in range(I):
        for p in range(m): y.append(r[i]*E[p]); g.append(acc+p*np.log(r[i])+sg(p)*np.log(2)); lab.append((i, p))
        acc += m*np.log(r[i])+alpha*np.log(2)
    y.append(r[I]+0j); g.append(acc); return np.array(y), np.array(g)
def test(y, g, gridK):
    n = len(y)-1; D = abs(y[:, None]-y)+np.eye(n+1); L = np.log(D); C = np.cumsum(np.c_[np.zeros(n+1), L], 1)   # C[t,s]=sum_{l<s} log|y_t-y_l|
    slack = min((C[t, t]-C[t, s])-(g[t]-g[s]) for t in range(1, n+1) for s in range(t))
    lw = lambda z: np.c_[np.zeros(len(z)), np.cumsum(np.log(abs(z[:, None]-y[None, :n])+1e-300), 1)]
    A = lw(gridK); Q = (A-g).max(1); viol = max((A[:, t]-Q).max()-g[t] for t in range(n+1)); B = lw(y); Qy = (B-g).max(1); att = max(abs(B[t, t]-Qy[t]-g[t]) for t in range(n+1))
    loss = g[n]-L[0, 1:n].sum(); return n, D[~np.eye(n+1, dtype=bool)].min(), slack, viol, att, Qy[0], loss, y, L
for R in (2, 3, 5, 8):
    m = 4*R; m = 2**int(np.ceil(np.log2(m))); r = (R+np.arange(R+1))/2; y, g = pts(r, m, 1); gr = R*np.sqrt(np.random.default_rng(1).random(4000))*np.exp(2j*np.pi*np.random.default_rng(2).random(4000))
    n, d, sl, v, a, q0, loss, _, _ = test(y, g, gr); print('(b) R=%d m=%d n=%d: 4R^2<n<=9R^2 %s, smallest distance %.4f>=1/4, slack of (6.1) %.2e, max|w_t|e^-Q-e^g %.1e, attained %.1e, Q(y0)=%.1e, loss-log(R/2 2^R) %.1e' % (R, m, n, 4*R*R < n <= 9*R*R, d, sl, v, a, q0, loss-np.log(R/2*2.**R)))
for p in (3, 4, 5, 6):      # p>=8 is only needed for the last inequality
    r = 4.**(-2*p+np.arange(p+1)); y, g = pts(r, 2**p, p); arg = np.angle(y[1:]) % (2*np.pi); lev = np.round(-np.log(abs(y[1:]))/np.log(4)).astype(int); inK = all((a < 1e-9 or 2*np.pi-a < 1e-9) or a >= 4.**(-l) for a, l in zip(arg, lev))
    n, d, sl, v, a, q0, loss, _, _ = test(y*4.**(2*p), g+np.r_[0, np.arange(1, len(g))]*2*p*np.log(4), np.array([1+0j])); print('(c) p=%d n=%d: in K_o %s, smallest distance/(4*2^-5p) %.4f, >=n^-5 %s, slack %.2e, loss/log2 %.4f (p^2-4p=%d, after scaling p^2)' % (p, n, inK, d*4.**(-2*p)/(4*2.**(-5*p)), 4*2.**(-5*p) >= n**-5., sl, loss/np.log(2), p*p-4*p))
# Corollary 6: brute force for I_1 on small examples, against the dynamic programme and Theorem 4(b) with R=2
def I1(y, ell=0):
    q = len(y)-1; L = np.log(abs(y[:, None]-y)+np.eye(q+1)); C = np.cumsum(np.c_[np.zeros(q+1), L], 1); g = np.zeros(q+1)
    for t in range(1, q+1): g[t] = min(g[s]+ell+C[t, t]-C[t, s] for s in range(t))
    return g[q]-L[0, 1:].sum(), g
def brute(y, ell=0):
    q = len(y)-1; best = 9e9
    for k in range(q):
        for ch in itertools.combinations(range(1, q), k):
            c = (0,)+ch+(q,); best = min(best, (len(c)-1)*ell+sum(np.log(abs(y[c[i+1]]-y[c[i]:c[i+1]])).sum() for i in range(len(c)-1)))
    return best-np.log(abs(y[0]-y[1:])).sum()
z = np.random.default_rng(5).normal(size=(9, 2)) @ [1, 1j]; print('I_tau dynamic/brute', I1(z)[0]-brute(z), I1(z, .7)[0]-brute(z, .7), ' bound log(tau^-1 (2/tau)^(q-1)) ok:', I1(z, .7)[0] <= .7+7*(np.log(2)+.7))
for R in (2, 3, 5): y, g = pts((R+np.arange(R+1))/2, 2**int(np.ceil(np.log2(4*R))), 1); print('Cor. 6(b) R=%d: log I_1 = %.4f >= (R-1)log 2 = %.4f' % (R, I1(y)[0], (R-1)*np.log(2)))
