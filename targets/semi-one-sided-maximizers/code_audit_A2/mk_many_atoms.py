# Curated by Paata Ivanisvili
# (m_k) at measures with about k atoms: one atom of mass s at 1, the other atoms at the solutions t of k t + a cot(t/2) = 2 pi j (+pi if odd) with masses proportional to 1/max(k-a/(2 sin^2(t/2)), k/5) (wt = 1) or equal (wt = 0);
# the family that refutes (Z') in targets/semi-one-sided-5 (audit A2).  Prints min, value at the heavy atom, average and max of |p_k|^2/G over the atoms.   Double precision.
import numpy as np, time
def fam(k, s, a, odd, wt):
    lo = 2*np.arcsin(min(1, np.sqrt(a/(2*k)))); hi = 2*np.pi-lo; g = lambda t: k*t+a/np.tan(t/2); sh = np.pi if odd else 0
    y = 2*np.pi*np.arange(int(np.ceil((g(lo)-sh)/(2*np.pi)+1e-9)), int(np.floor((g(hi)-sh)/(2*np.pi)-1e-9))+1)+sh; l = np.full(len(y), lo); h = np.full(len(y), hi)
    for _ in range(60): c = (l+h)/2; b = g(c) < y; l = np.where(b, c, l); h = np.where(b, h, c)
    t = (l+h)/2; w = 1/np.maximum(k-a/2/np.sin(t/2)**2, .2*k) if wt else np.ones(len(t)); return np.concatenate([[0], t]), np.concatenate([[s], (1-s)*w/w.sum()])
def ratio(th, m, k, M):
    q = np.arange(k); c = np.concatenate([np.exp(-1j*np.outer(q[r:r+200], th))@m for r in range(0, k, 200)]); d = np.zeros(k, complex); d[0] = 1; a = -2*M*q*c
    for i in range(1, k): d[i] = np.dot(a[1:i+1], d[i-1::-1] if i > 1 else d[:1])/i
    p = np.concatenate([np.exp(1j*np.outer(th[r:r+200], q))@d for r in range(0, len(th), 200)]); w = abs(p)**2/(abs(d)**2).sum(); return w.min(), w[0], (w*m).sum(), w.max()
for k, M, s, a, odd in ((600, 4, .1, .35, 0), (300, 3.7, .0676, .199, 0), (300, 2, .0676, .199, 0)): print('k = %d, M = %g:' % (k, M), 'min %.4f heavy atom %.3f average %.4f max %.3f' % ratio(*fam(k, s, a, odd, 1), k, M))
rng = np.random.default_rng(1); t0 = time.time(); best = []
while time.time()-t0 < 40:
    k = int(rng.choice([20, 40, 80, 150, 300])); M = float(np.exp(rng.uniform(np.log(.2), np.log(20)))); s = float(np.exp(rng.uniform(np.log(.01), np.log(.7)))); a = M*s*rng.uniform(.2, 3); odd = int(rng.integers(0, 2)); wt = int(rng.integers(0, 2))
    with np.errstate(all='ignore'): th, m = fam(k, s, a, odd, wt)
    if len(th) < 3 or not np.all(np.isfinite(th)): continue
    best.append((round(float(ratio(th, m, k, M)[0]), 5), k, round(M, 3), round(s, 3), odd, wt))
best.sort(reverse=True); print(len(best), 'members of the family, largest min quotient:', best[:3])
