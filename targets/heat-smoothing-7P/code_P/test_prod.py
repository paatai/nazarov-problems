# Curated by Paata Ivanisvili
# (CVX-M) on X x {+-1}, N = N_X + kappa N_2, X = 2- or 3-state chain: minimise J''/|y|^2 and M''/|y|^2 (many restarts).
import numpy as np, sys, time
from scipy.optimize import minimize
from test_markov import Ch
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); np.set_printoptions(precision=4, suppress=True, linewidth=200)
def build(z, KX, p):
    pi = np.exp(np.clip(z[:KX]-z[:KX].max(), -8, 0)); pi /= pi.sum(); iu = np.triu_indices(KX, 1); m = len(iu[0]); c = np.zeros((KX, KX)); c[iu] = np.exp(np.clip(z[KX:KX+m], -7, 3)); c = c+c.T
    k = np.exp(np.clip(z[KX+m], -7, 5)); f = z[KX+m+1:KX+m+1+2*KX]; sig = np.exp(np.clip(z[-1], -6, 2))
    P2 = np.concatenate([pi, pi])/2; K = 2*KX; cc = np.zeros((K, K)); cc[:KX, :KX] = c/2; cc[KX:, KX:] = c/2
    for i in range(KX): cc[i, KX+i] = cc[KX+i, i] = k*pi[i]/2
    ch = Ch(P2, cc, p); return ch, f/np.abs(f).max(), sig/np.median(ch.ev[1:])
t0 = time.time(); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 270; best = {}
while time.time()-t0 < lim:
    KX = int(rng.choice([2, 3])); p = float(rng.choice([2.3, 3, 4, 8])); w = int(rng.integers(2)); st = [np.abs(rng.normal(size=2*KX))**e for e in (.3, 1, 3)]
    def fun(z):
        try: ch, f, sig = build(z, KX, p); v0, y = ch.maxi(f, sig, [np.abs(f)**(p/4)*np.sqrt(ch.q)+1e-3]+st); r = ch.second(f, sig, y); return r[w] if r[2] > 1e-5 else 9
        except Exception: return 9
    n = KX+KX*(KX-1)//2+1+2*KX+1; z0 = rng.normal(size=n)*1.3; z0[-1] = rng.uniform(-3, .5); o = minimize(fun, z0, method='Nelder-Mead', options=dict(maxiter=250, maxfev=350)); key = (w, KX)
    if key not in best or o.fun < best[key][0]: best[key] = (o.fun, p, o.x)
for key in sorted(best): 
    b = best[key]; ch, f, sig = build(b[2], key[1], b[1]); v0, y = ch.maxi(f, sig, [np.abs(rng.normal(size=2*key[1]))**rng.choice([.3, 1, 3]) for _ in range(30)]); r = ch.second(f, sig, y); print(['J', 'M'][key[0]], 'KX', key[1], 'p', b[1], 'min', round(b[0], 5), 'recheck (J,M,min u)', np.round(r, 5), 'f', f, 'pi', ch.pi, 'sig*ev', sig*ch.ev, flush=True)
