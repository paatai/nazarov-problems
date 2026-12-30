# Curated by Paata Ivanisvili
# Scan of condition (14.2): largest kappa in (0,s-1) for which Theta(x0+l/2;sigma,b;eta) < pi/2+arctan(eta/x0)
# for all l and eta (numerical evidence only). Compared with the ranges of Theorem 3 and of the remarks.
import numpy as np
from scipy.special import loggamma
eta = np.concatenate([np.linspace(0.05, 6, 120), np.geomspace(6, 400, 120)])
L = np.arange(0, 13)
def th(y): return np.imag(loggamma(y[:, None] + 1j*eta[None, :]))
def margin(d, s, ka):
    tau = (s-1)/2; b = ka/2; sig = (d+1-s)/2; x0 = (tau-b)/2
    x = x0 + L/2
    T = th(x+sig)+th(x+b)-th(x)-th(x+sig+b)
    return float(np.min(np.pi/2+np.arctan(eta/x0)[None, :]-T)), float(np.min(T))
def kmax(d, s, n=60):
    ks = (s-1)*(1-np.geomspace(1e-4, 1, n)[::-1])   # accumulate at s-1
    ks = np.unique(np.concatenate([ks[1:], np.linspace(0.04, 1, 25)[:-1]*(s-1)]))
    ok = np.array([margin(d, s, k)[0] > 0 for k in ks])
    return ks[ok].max() if ok.any() else 0.0, bool(ok.all()), ks, ok
def line(d):
    S = np.arange(1.25, d-1-1e-9, 0.25)
    fail = []; worst = (9, None); mono = True
    for s in S:
        k, al, ks, ok = kmax(d, s, 24)
        if not al: fail.append((float(s), round(float(k), 2)))
        idx = np.where(ok)[0]
        if len(idx) and not ok[:idx.max()+1].all(): mono = False
        if s > 2 and k-s/2 < worst[0]: worst = (round(float(k-s/2), 3), float(s))
    rng = ('%.2f..%.2f' % (fail[0][0], fail[-1][0])) if fail else 'none'
    km = min([f[1] for f in fail]) if fail else None
    return '%2d : fails for s in %s, smallest kmax there %s; min(kmax-s/2)=%s; admissible kappa form an interval: %s' % (d, rng, km, worst, mono)
if __name__ == '__main__':
    from multiprocessing import Pool
    print(' d : s-values (grid 0.25) where the condition fails for some kappa on the grid;  min over s of kmax-s/2 (s>2)')
    with Pool(7) as p:
        for r in p.imap(line, range(3, 41), chunksize=1): print(r, flush=True)
