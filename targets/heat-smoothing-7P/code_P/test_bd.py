# Curated by Paata Ivanisvili
# (CVX-M) for larger structured chains: Ehrenfest (symmetric functions on the cube), cycle, path with drift; minimise normalised M'' over f by random restarts + L-BFGS-free search (coordinate perturbations).
import numpy as np, sys, time
from scipy.special import gammaln
from test_markov import Ch
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); np.set_printoptions(precision=3, suppress=True, linewidth=170)
def make(kind, K, p):
    c = np.zeros((K, K))
    if kind == 'ehrenfest':
        m = K-1; j = np.arange(K); pi = np.exp(gammaln(m+1)-gammaln(j+1)-gammaln(m-j+1)-m*np.log(2))
        for i in range(m): c[i, i+1] = c[i+1, i] = pi[i]*(m-i)/2
    elif kind == 'cycle': pi = np.ones(K)/K; 
    else: r = .6; pi = r**np.arange(K); pi /= pi.sum()
    if kind == 'cycle':
        for i in range(K): c[i, (i+1) % K] = c[(i+1) % K, i] = 1/K
    if kind == 'drift':
        for i in range(K-1): c[i, i+1] = c[i+1, i] = np.sqrt(pi[i]*pi[i+1])
    return Ch(pi, c, p)
for kind, K in (('ehrenfest', 11), ('ehrenfest', 21), ('cycle', 16), ('drift', 12)):
    for p in (2.5, 4):
        ch = make(kind, K, p); best = [9, 9]; t0 = time.time(); c = 0; act = 0
        while time.time()-t0 < 32:
            x = np.arange(K); f = sum(rng.normal()*np.cos(rng.uniform(.3, 2.5)*x+rng.uniform(0, 6)) for _ in range(rng.integers(1, 4)))*np.exp(rng.normal()*.8*(x-K/2)/K*4*rng.random()) if rng.random() < .7 else rng.normal(size=K)
            sig = np.exp(rng.uniform(-3, 1.5))/np.median(ch.ev[1:]); st = [np.abs(rng.normal(size=K))**e for e in (.3, 1, 3)]+[np.exp(-((x-rng.uniform(0, K))/rng.uniform(1, K/2))**2) for _ in range(3)]
            def val(f, starts): v0, y = ch.maxi(f, sig, [np.abs(f)**(p/4)*np.sqrt(ch.q)+1e-3]+starts); return ch.second(f, sig, y), y
            r, y = val(f, st); cur = r[1]
            for it in range(25):      # local descent on M''
                g = f*(1+.3*rng.normal(size=K))+.1*np.abs(f).max()*rng.normal(size=K)*(rng.random(K) < .3); r2, y2 = val(g, [y]+st[:2]); c += 1
                if r2[1] < cur and r2[2] > 1e-6: cur, f, y, r = r2[1], g, y2, r2
            r, y = val(f, [y]+st+[np.abs(rng.normal(size=K))**rng.choice([.3, 1, 3]) for _ in range(6)])
            if r[2] < 1e-6: act += 1; continue
            best[0] = min(best[0], r[0]); best[1] = min(best[1], r[1])
        print(f'{kind} K={K} p={p}: {c} evaluations, min J\'\' {best[0]:+.4f}, min M\'\' {best[1]:+.4f} (runs with active constraint skipped: {act})', flush=True)
