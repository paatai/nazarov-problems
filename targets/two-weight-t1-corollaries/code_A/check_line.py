# Curated by Paata Ivanisvili
# Numerical sanity checks (not a proof), n = 1, atomic measures sigma, w with M atoms each on [0,1]:
#  (P) Proposition 6.1 (unconditional): B_1 <= C (A_2 + T), i.e. affine tests are controlled by A_2 and local indicator tests;
#  (B) Theorem B: norm <= C (A_2 + T + T^t).
# Kernels: 1/(x-y); (1+0.9 sin(6 log|x-y|))/(x-y) (elliptic, not gradient elliptic); an even-odd mixture. Random search for large ratios.
import numpy as np, sys, time
from multiprocessing import Pool
def kern(name):
    if name == 'hilbert': return lambda d: 1/d
    if name == 'osc': return lambda d: (1+0.9*np.sin(6*np.log(np.abs(d))))/d
    return lambda d: (1+0.9*np.sin(6*np.log(np.abs(d))))/np.abs(d)*np.where(d > 0, 1, -0.3)
def quant(x, y, s, w, K):
    n = len(x); pos = np.concatenate([x, y]); S = np.concatenate([0*w, s]); W = np.concatenate([w, 0*s]); o = np.argsort(pos); p = pos[o]; S = S[o]; W = W[o]
    A = As = T = Tt = B = 0.0; Kp = K*1.0
    for a in range(2*n):
        for b in range(a, 2*n):
            l = p[b]-p[a]; c = (p[a]+p[b])/2; so, wo = S[a:b+1].sum(), W[a:b+1].sum(); out = np.ones(2*n, bool); out[a:b+1] = False
            g = 1/(l+np.abs(p[out]-c)+1e-300)**2 if out.any() else np.zeros(0)
            if wo > 0: A = max(A, wo*(S[out]*g).sum())
            if so > 0: As = max(As, so*(W[out]*g).sum())
            ys = (y >= p[a]) & (y <= p[b]) & (s > 0); xs = (x >= p[a]) & (x <= p[b])
            if ys.any():
                F = Kp[:, ys]*s[ys]; v0 = F.sum(1); T = max(T, (w[xs]*v0[xs]**2).sum()/s[ys].sum())
                u = (y[ys]-c)/(l+1e-300)*2 if l > 0 else 0*y[ys]; v1 = F@u
                G = np.array([[(w*v0*v0).sum(), (w*v0*v1).sum()], [0, (w*v1*v1).sum()]]); G[1, 0] = G[0, 1]
                N = np.array([[s[ys].sum(), (s[ys]*u).sum()], [0, (s[ys]*u*u).sum()]]); N[1, 0] = N[0, 1]
                if ys.sum() >= 2 and np.linalg.det(N) > 1e-12*N[0, 0]*N[1, 1] and N[1, 1] > 0:
                    B = max(B, np.linalg.eigvals(np.linalg.solve(N, G)).real.max())
                else: B = max(B, G[0, 0]/N[0, 0])
            if xs.any() and w[xs].sum() > 0:
                v = (Kp[xs]*w[xs][:, None]).sum(0); Tt = max(Tt, (s[ys]*v[ys]**2).sum()/w[xs].sum())
    nm = np.linalg.norm(np.sqrt(w)[:, None]*K*np.sqrt(s)[None, :], 2)
    return nm, np.sqrt(A), np.sqrt(As), np.sqrt(T), np.sqrt(Tt), np.sqrt(B)
def run(arg):
    name, n, seed, Tm, mode = arg; rng = np.random.default_rng(seed); k = kern(name)
    def val(z):
        x = z[:n]; y = z[n:2*n]
        d = x[:, None]-y[None, :]
        if np.abs(d).min() < 1e-9: return -1, None
        r = quant(x, y, np.exp(z[2*n:3*n]), np.exp(z[3*n:]), k(d))
        return (r[5]/(r[1]+r[2]+r[3]) if mode == 'P' else r[0]/(r[1]+r[2]+r[3]+r[4])), r
    z = np.concatenate([rng.random(2*n), rng.normal(size=2*n)*2]); best, R = val(z); t0 = time.time()
    while time.time()-t0 < Tm:
        q = z.copy(); j = rng.integers(0, 4*n, size=int(rng.choice([1, 2, 4]))); step = np.where(j < 2*n, 10.0**rng.uniform(-5, -.5), rng.choice([.1, .6, 2]))
        q[j] += step*rng.normal(size=len(j)); v, r = val(q)
        if v > best: best, R, z = v, r, q
    return name, n, mode, best
if __name__ == '__main__':
    Tm = float(sys.argv[1]); jobs = [(nm, n, s, Tm, mo) for mo in 'PB' for nm in ('hilbert', 'osc', 'mix') for n in (3, 5, 8) for s in (0, 1)]
    with Pool(2) as P: res = P.map(run, jobs, chunksize=1)
    for mo in 'PB':
        for nm in ('hilbert', 'osc', 'mix'):
            print({'P': 'B_1/(A_2+T)        ', 'B': 'norm/(A_2+T+T^t)   '}[mo], nm.ljust(8), [(n, round(max(r[3] for r in res if r[:3] == (nm, n, mo)), 3)) for n in (3, 5, 8)])
