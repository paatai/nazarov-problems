# Curated by Paata Ivanisvili
# More examples for check3b (worst smooth q1): almost constant functions with a boundary layer, exponentials, double exponentials,
# off-centre high-order zeros, and gradients exp(lacunary series).
import numpy as np, sys, time
import check3b_worst_q as b
def series_exp(g, M):               # Taylor coefficients of exp(g), g given by coefficients
    g = np.r_[g, np.zeros(M)][:M].astype(complex); e = np.zeros(M, complex); e[0] = np.exp(g[0])
    for n in range(1, M): e[n] = sum(k*g[k]*e[n-k] for k in range(1, n+1) if g[k] != 0)/n
    return e
def P_of(name):
    kind, par = name.split(':'); par = [float(v) for v in par.split(',')]
    if kind == 'layer':            # 1 + (z/a)^N : almost constant inside |z|<a
        N, a = int(par[0]), par[1]; c = np.zeros(N+1, complex); c[0] = 1; c[N] = a**(-N)
    elif kind == 'exp':            # c0 + exp(n z)
        c = series_exp([0, par[0]], 60); c[0] += par[1]
    elif kind == 'dexp':           # exp(a exp(b z))
        g = par[0]*series_exp([0, par[1]], 60); c = series_exp(g, 60)
    elif kind == 'offzero':        # (z-a)^N (z+a)^M
        c = np.poly(np.r_[np.full(int(par[0]), .5), np.full(int(par[1]), -.5+.1j)])[::-1].astype(complex)
    elif kind == 'lac':            # P' = exp(c e^{i ph} sum z^{2^j}), j<=J
        J = int(par[2]); g = np.zeros(80, complex)
        for j in range(J+1): g[2**j] = par[0]*np.exp(1j*par[1])
        e = series_exp(g, 80); c = np.r_[par[3], e/np.arange(1, 81)]
    return np.poly1d(c[::-1])
if __name__ == '__main__':
    n = int(sys.argv[1]); K = int(sys.argv[2])
    for name in sys.argv[3:]:
        t0 = time.time()
        try:
            a = b.worst(P_of(name), n, K, iters=3); d = b.worst(P_of(name), n, K, iters=3, withpsi=False)
            print(f'{name}: with psi '+' '.join(f'{v:.4f}' for v in a)+' | psi=0 '+' '.join(f'{v:.4f}' for v in d)+f'  [{time.time()-t0:.0f}s]', flush=True)
        except Exception as ex: print(name, 'solver failure', type(ex).__name__, flush=True)
