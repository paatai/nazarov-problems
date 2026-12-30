# Curated by Paata Ivanisvili
# Same LP as check3, but q1 is made bad by alternating maximisation over real polynomials of degree <= K with |q1| <= 1 on the grid.
import numpy as np, sys, time
from scipy.optimize import linprog
import check3_true_linear_LP as c3
def worst(P, n, K=8, iters=4, withpsi=True, seed=0):
    g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g, indexing='ij'); Z = X+1j*Y; z = Z[np.abs(Z) <= 1+1e-12]; zb = z.conj()
    P = np.poly1d(P); dP = P.deriv(); h = g[1]-g[0]; F = np.real(P(z)); s = np.max(np.abs(np.real(P(z[:, None]+h*np.exp(2j*np.pi*np.arange(16)/16)[None, :]))), axis=1)
    basis = [((a, b), c) for a in range(K+1) for b in range(a+1) if a+b <= K for c in ((1, -1j) if a != b else (1,))]
    Q = np.stack([np.real(c*z**a*zb**b) for (a, b), c in basis], 1)
    pc = P.c[::-1]; Wb = []
    for (a, b), c in basis:
        W = np.zeros(z.size)
        for k, p in enumerate(pc):
            if p != 0:
                W += np.real(c*p*z**(a+k+1)*zb**(b+1)/(4*(a+k+1)*(b+1)))/2+np.real(c*np.conj(p)*z**(a+1)*zb**(b+k+1)/(4*(a+1)*(b+k+1)))/2
        Wb.append(W)
    Wb = np.stack(Wb, 1); rng = np.random.default_rng(seed); co = rng.normal(size=len(basis)); hist = []
    for it in range(iters):
        co = co/np.abs(Q @ co).max()
        t, r = c3.solve(P, {}, n, withpsi=withpsi, W0=Wb @ co); hist.append(t)
        y = r.eqlin.marginals/s; L = Wb.T @ y
        rr = linprog(-L, A_ub=np.vstack([Q, -Q]), b_ub=np.ones(2*len(z)), bounds=[(None, None)]*len(L), method='highs'); co = rr.x
    return hist
if __name__ == '__main__':
    n = int(sys.argv[1]); fam = sys.argv[2]; Ns = [int(a) for a in sys.argv[3].split(',')]; ph = complex(sys.argv[4]) if len(sys.argv) > 4 else 1; K = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    for N in Ns:
        t0 = time.time(); P = c3.poly_P(fam, N, ph)
        a = worst(P, n, K); b = worst(P, n, K, withpsi=False)
        print(f'{fam} N={N} n={n} K={K} phase={ph}: with psi '+' '.join(f'{v:.4f}' for v in a)+'  | psi=0 '+' '.join(f'{v:.4f}' for v in b)+f'   [{time.time()-t0:.0f}s]', flush=True)
