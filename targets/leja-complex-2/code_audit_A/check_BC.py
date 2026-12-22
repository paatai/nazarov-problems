# Curated by Paata Ivanisvili
# Hostile audit of constructor_A.md (target leja-complex-2): Theorems B and C on K = [-2,2] (capacity 1, b = 1/2) and on two circles; M_m = log(||w_m||/c^m), block inequality (Lemma 3).  Evidence only.
# usage: python3 check_BC.py      (one process, about one minute)
import numpy as np
rng = np.random.default_rng(5)
def run(P, n, tau, mode, c):
    l0 = np.log(1/tau); X = [int(rng.integers(len(P)))]; L = np.log(np.abs(P-P[X[0]])+1e-300); M = [0.0]
    for m in range(1, n):
        top = L.max(); M.append(top-m*np.log(c)); adm = np.flatnonzero(L >= top-l0*.999)
        if mode == 'low': j = adm[np.argmin(L[adm])]
        elif mode == 'near':
            D = np.abs(P[adm][:, None]-P[X[-40:]][None, :]).min(1); j = adm[np.argmin(D)]
        else: j = adm[rng.integers(len(adm))]
        X.append(int(j)); L = L+np.log(np.abs(P-P[j])+1e-300)
    M.append(L.max()-n*np.log(c)); x = P[X]; D = np.abs(x[:, None]-x[None, :])+np.eye(n); wp = np.log(D).sum(1); Leb = L.max()-wp.min()
    return np.array(M), Leb
Nk = 40001; I = 2*np.cos(np.pi*np.arange(Nk)/(Nk-1))+0j
th = 2*np.pi*np.arange(20000)/20000; two = np.concatenate([np.exp(1j*th), 3+np.exp(1j*th)])
# capacity of the two circles |z| = 1, |z-3| = 1: spectral collocation for the equilibrium density (constant potential log c)
def cap_two(N=128):
    t = 2*np.pi*np.arange(N)/N; k = np.fft.fftfreq(N, 1/N); m = np.where(k == 0, 0, -1/(2*np.maximum(np.abs(k), 1)))
    own = np.real(np.fft.ifft(np.fft.fft(np.eye(N), axis=0)*m[:, None], axis=0)); a = np.exp(1j*t); b = 3+np.exp(1j*t)
    off = np.log(np.abs(a[:, None]-b[None, :]))/N; M = np.block([[own, off, -np.ones((N, 1))], [off.T, own, -np.ones((N, 1))], [np.ones((1, 2*N))/N, np.zeros((1, 1))]])
    return np.exp(np.linalg.solve(M, np.concatenate([np.zeros(2*N), [1.0]]))[-1])
c2 = cap_two(); print('capacity of the two circles:', c2, cap_two(64))
for name, P, c, n in (("[-2,2]", I, 1.0, 1200), ("two circles", two, c2, 1200)):
    for tau in (1.0, .5, .1):
        for mode in ('low', 'near', 'rand'):
            M, Leb = run(P, n, tau, mode, c); m = np.arange(2, n+1); k = [100, 300, 1200]
            # Lemma 3 with b = 1/2, A generous: excess of the block means
            C = np.concatenate([[0], np.cumsum(M[:n])]); ex = max((C[q+s]-C[s])/q-M[s]-np.log(1/tau)-np.log(q) for s in range(0, n-1, 7) for q in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512) if s+q <= n)
            print("%-11s tau %.1f %-4s: M_m at m = 100, 300, 1200: %s ; max M_m = %.2f, max M_m/log^2 m = %.3f ; log(||w_n||/min_k |w_n'(x_k)|) at n = %d: %.1f ; max (block mean - M_s - l0 - log q) = %.2f" % (name, tau, mode, np.round(M[k], 2), M.max(), (M[2:]/np.log(m)**2).max(), n, Leb, ex), flush=True)
