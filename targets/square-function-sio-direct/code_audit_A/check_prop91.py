# Curated by Paata Ivanisvili
# Proposition 9.1 in the plane (P_n(cos theta) = cos(n theta)).
# (1) Step 1: identity W = iiint Psi (1/t_k) kappa'(q/t_k) on random point sets.  (2) Step 2: sup of |Psi-e-o c| t_j 2^m / (n^6 sin^2 theta).
# (3) sum_j |W_{j,j+m}| / (6 int|R_delta nu|^2 + Lambda^2 |nu|) for several measures, as a function of m.
import numpy as np
rng = np.random.default_rng(7)
def kap(v): 
    y = (2*v-2.5)/1.5; o = np.zeros_like(v); k = np.abs(y) < 1; o[k] = np.exp(1-1/(1-y[k]**2)); return o
def kap2(v): return kap(v)*np.cos(3*v)
def Wdirect(X, w, tj, tk, n):
    D = X[None, :]-X[:, None]; p = np.abs(D); np.fill_diagonal(p, 1e9); e = (D/np.where(p > 1e8, 1, p))**n
    A = (e*kap(p/tj)/tj*w[None, :]).sum(1); B = (e*kap2(p/tk)/tk*w[None, :]).sum(1); return (w*(A*np.conj(B)).real).sum()
def Wpsi(X, w, tj, tk, n):
    N = len(X); tot = 0.
    for ix in range(N):
        for iz in range(N):
            q = abs(X[iz]-X[ix])
            if ix == iz or not .5*tk < q < 2*tk: continue
            y = np.delete(np.arange(N), [ix, iz]) if True else None
            a = X[y]-X[ix]; b = X[iz]-X[ix]; c = X[y]-X[iz]; p, r = np.abs(a), np.abs(c)
            Psi = (kap(p/tj)*np.cos(n*np.angle(a/b))-kap(r/tj)*np.cos(n*np.angle(c/b)))/(2*tj)
            tot += w[ix]*w[iz]*(w[y]*Psi).sum()*kap2(np.array([q/tk]))[0]/tk
    return tot
X = (rng.uniform(-1.5, 1.5, 60)+1j*rng.uniform(-1.5, 1.5, 60)); w = rng.uniform(0, 1, 60)
print('(1)', ['%.2e' % abs(Wdirect(X, w, 1., tk, n)-Wpsi(X, w, 1., tk, n)) for n in (1, 3, 5) for tk in (1/16, 1/8)], ' size', '%.2e' % abs(Wdirect(X, w, 1., 1/8, 1)))
out = []
for n in (1, 3, 5, 9, 15):
    row = []
    for m in (4, 6, 9, 13):
        N = 200000; q = 2.**(-m)*rng.uniform(.5, 2, N); p = rng.uniform(.25, 4, N); th = np.concatenate([rng.uniform(0, np.pi, N//2), 10**rng.uniform(-3, 0, N//4), np.pi-10**rng.uniform(-3, 0, N-N//2-N//4)])
        c = np.cos(th); r = np.sqrt(p*p-2*p*q*c+q*q); th2 = np.arctan2(p*np.sin(th), p*c-q)
        Psi = .5*(kap(p)*np.cos(n*th)-kap(r)*np.cos(n*th2)); e = .25*(kap(p+q)-kap(p-q)); o = .25*(2*kap(p)-kap(p-q)-kap(p+q))
        row.append((np.abs(Psi-e-o*c)/np.sin(th)**2).max()*2**m/n**6)
    out.append((n, row))
print('(2) sup |Psi-e-o c| 2^m/(n^6 sin^2), m = 4,6,9,13:'); [print('    n=%2d: ' % n, ' '.join('%.3f' % v for v in r)) for n, r in out]
def cantor(g, lam):
    X = np.array([0j])
    for i in range(g): X = np.concatenate([X*lam+c*(1-lam) for c in (0, 1, 1j, 1+1j)])
    return X, np.full(len(X), 1./len(X))
def line(N, kind):
    x = (np.arange(N)+.5)/N; f = np.ones(N)
    if kind == 'osc':      # f = 1/2 + bounded sum of oscillations at all scales (clipped)
        for k in range(1, 9): f += .35*np.sign(np.sin(2*np.pi*2**k*x+k))*(-1)**k
        f = np.clip(f, 0, 2)
    if kind == 'martingale':
        f = np.ones(1)
        for k in range(11): f = np.repeat(f, 2)*np.tile([1.5, .5], len(f)); f = np.minimum(f, 4)
        f = np.interp(x, (np.arange(len(f))+.5)/len(f), f)
    return x+0j, f/N
def graph(N, a):
    x = (np.arange(N)+.5)/N; y = sum(a*2.**(-k)*np.sin(2*np.pi*2**k*x+k*k) for k in range(1, 8)); X = x+1j*y
    return X, np.abs(np.gradient(X))
meas = {'segment': line(2048, 'one'), 'segment, density oscillating at all scales': line(2048, 'osc'), 'segment, martingale density': line(2048, 'martingale'),
        '4-corner Cantor, 1/4': cantor(5, .25), '4-corner Cantor, 0.3': cantor(5, .3), 'graph with 7 frequencies': graph(2048, .15)}
print('(3) sum_j |W_{j,j+m}| / (6 int |R|^2 + Lambda^2 |nu|),  m = 0..6 ; n = 1 | n = 3')
for name, (X, w) in meas.items():
    D = X[None, :]-X[:, None]; p = np.abs(D); np.fill_diagonal(p, 1e9)
    spacing = p.min(1).max(); delta = 2*spacing
    R = ((np.conj(D)/p**2)*(p > delta)*w[None, :]).sum(1)*1.; R[~np.isfinite(R)] = 0
    rad = delta*2.**np.arange(0, 12); Lam = max((((p <= rr)*w[None, :]).sum(1)+w).max()/rr for rr in rad)
    den = 6*(w*np.abs(R)**2).sum()+Lam**2*w.sum()
    js = [2.**(-j) for j in range(-1, 12) if 2.**(-j) >= 8*delta]; res = []
    for n in (1, 3):
        e = (D/p)**n
        A = np.array([(e*kap(p/t)/t*w[None, :]).sum(1) for t in js]); B = np.array([(e*kap2(p/t)/t*w[None, :]).sum(1) for t in js])
        res.append(' '.join('%.4f' % (sum(abs((w*(A[j]*np.conj(B[j+m])).real).sum()) for j in range(len(js)-m))/den) if m < len(js) else '  -  ' for m in range(0, 7)))
    print('  %-44s Lambda=%.2f scales=%d  %s | %s' % (name, Lam, len(js), res[0], res[1]))
