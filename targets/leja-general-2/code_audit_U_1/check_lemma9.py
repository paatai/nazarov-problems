# Curated by Paata Ivanisvili
# Own test of Lemma 9: harmonic measure of the centre for M layers with corridor (small discs, monopole system), cost per layer as a function of p, for fixed P0; and the same for full rings (no corridor).
import numpy as np
def omega0(p, P0, M, sf, corridor=True):
    X = 1+P0/p; b = np.cos(1/np.sqrt(p)) if corridor else 1.0; th = np.pi*(np.arange(p)+.5)/p; t = 2*np.arccos(b*np.cos(th)); d = np.sin(th)/(p*np.sin(t/2)) if corridor else np.full(p, 1/p)
    c = np.concatenate([[0]]+[X**(l-M)*np.exp(1j*t) for l in range(M)]); s = np.concatenate([[0.01*X**(-M)]]+[X**(l-M)*sf*d for l in range(M)])
    n = len(c); A = np.log(np.abs(c[:, None]-c[None, :])+np.eye(n)); A[np.diag_indices(n)] = np.log(s); x = np.linalg.solve(A, np.ones(n)); return x[0]/x.sum(), (x/x.sum()).min()
for P0 in (4, 8):
    for p in (16, 64, 256):
        Ms = (2, 4, 6); r = [omega0(p, P0, M, 0.02) for M in Ms]; q = [omega0(p, P0, M, 0.02, False) for M in Ms]
        print(f'P0={P0} p={p}: log 1/omega(centre) for M=2,4,6: '+' '.join(f'{-np.log(a[0]):.2f}' for a in r)+f' -> cost per layer {(np.log(r[1][0])-np.log(r[2][0]))/2:.3f} (bound (pi/2)P0/sqrt p = {np.pi/2*P0/np.sqrt(p):.3f}); smallest omega at M=6: {-np.log(r[2][1]):.2f}; full rings: cost per layer {(np.log(q[1][0])-np.log(q[2][0]))/2:.3f}')
