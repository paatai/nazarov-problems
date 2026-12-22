# Curated by Paata Ivanisvili
# Hostile audit A, target semi-one-sided-2 (N134).  Exact Gram matrices on the circle (no quadrature):
# F is a union of cells [i/M,(i+1)/M), the Fourier coefficients of 1_F are exact.
# For a head K={k_1<...<k_n} and the space V=span{e(-k_j x), 1, e(mx): 1<=m<=T} we compute
#   sup{|c_0| : f in V, ||f||<=1, int_F|f|^2<=rho^2}
# by Lagrangian duality (minimum over mu>=0, nu>=0 of (mu rho^2+nu)[(mu A_F+nu I)^{-1}]_{00}).  Every value of the dual
# function is an upper bound for the sup over V, and the minimum is the sup; the sup over V is a lower bound for the true sup.
# We compare it with the bounds of Theorems 1, 2, 3.  An alternating maximization (F := sublevel set of the extremal f) looks
# for bad sets F.  Evidence only.
import numpy as np, sys
from math import gcd
from functools import reduce
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(7)

def G(ks):
    return all(ks[j] % reduce(gcd, ks[j+1:]) != 0 for j in range(len(ks)-1))

def fhat_cells(cells, maxfreq):
    """exact Fourier coefficients of the indicator of the union of the cells, frequencies -maxfreq..maxfreq"""
    M = len(cells)
    c = np.fft.fft(cells.astype(float))/M                 # sum over cells of e(-m i/M)/M
    m = np.arange(-maxfreq, maxfreq+1)
    x = m/M
    s = np.where(m == 0, 1.0, np.sin(np.pi*x)/np.where(m == 0, 1.0, np.pi*x))*np.exp(-1j*np.pi*x)
    return c[m % M]*s

def sup_c0(ks, cells, rho, T):
    fr = np.array([0]+[-k for k in ks]+list(range(1, T+1)))
    mf = max(ks)+T
    h = fhat_cells(cells, mf)
    A = h[(fr[:, None]-fr[None, :])+mf]                    # A[k,l]=int_F e(-(k-l)x): c^* A c = int_F |sum c_l e(lx)|^2
    A = (A+A.conj().T)/2
    I = np.eye(len(fr))
    e = np.zeros(len(fr), complex); e[0] = 1
    def val(t, vec=False):
        mu = np.exp(t)/rho**2; nu = 1.0
        x = cho_solve(cho_factor(mu*A+nu*I), e)
        v = np.sqrt((mu*rho**2+nu)*x[0].real)
        return (v, x) if vec else v
    r = minimize_scalar(val, bounds=(-6, 12), method='bounded', options={'xatol': 1e-3})
    v, x = val(r.x, True)
    return v, fr, x

def bounds(ks, beta, rho):
    n = len(ks); out = {}
    if beta < .5 and G(ks): out['T1'] = np.sqrt(2)*(3*n*rho**(1-2*beta))**(1-beta)
    for m in range(2, 12):
        Km = [k for k in ks if k % m == 0]
        if not Km and m*beta < 1:
            out['T2'] = min(out.get('T2', 9e9), np.sqrt(2)*rho**(1-m*beta))
        if Km and m*beta < .5 and G(Km):
            out['T3'] = min(out.get('T3', 9e9), np.sqrt(2)*(3*len(Km)*rho**(1-2*m*beta))**(1-m*beta))
    return out

def rand_set(M, beta, kind):
    B = np.zeros(M, bool); nb = int(round(beta*M))
    if kind == 'arc': B[:nb] = True
    elif kind == 'cells': B[rng.choice(M, nb, replace=False)] = True
    elif kind.startswith('arcs'):
        q = int(kind[4:]); L = max(1, nb//q); idx = rng.choice(M//L, min(q, M//L), replace=False)
        for i in idx: B[i*L:(i+1)*L] = True
    elif kind.startswith('comb'):
        q = int(kind[4:]); p = M//q; w = int(round(beta*p))
        B = (np.arange(M) % p) < w
    return ~B

def alternate(ks, beta, rho, T, M, start, it=6):
    cells = start; best = 0
    for _ in range(it):
        v, fr, x = sup_c0(ks, cells, rho, T)
        best = max(best, v)
        g = np.zeros(M, complex); np.add.at(g, fr % M, x)
        vals = np.abs(np.fft.ifft(g)*M)
        thr = np.sort(vals)[int(round((1-beta)*M))-1]
        new = vals <= thr
        if (new == cells).all(): break
        cells = new
    return best

heads = {
 '2^j,n=3': [2, 4, 8], '2^j,n=6': [2**j for j in range(1, 7)], '2^j,n=8': [2**j for j in range(1, 9)],
 '1,2,4,...,n=7': [2**j for j in range(0, 7)],
 '2-adic 3,10,28,72': [3, 10, 28, 72], '3^j': [3, 9, 27, 81, 243], 'fact': [1, 2, 6, 24, 120],
 '(G) 6,10,15*': [6, 10, 15], '(G) two 5,7': [5, 7], '(G) 1,2': [1, 2],
}
M = 2048
worst = {}
viol = 0
for name, ks in heads.items():
    print('head', name, ks, '(G):', G(ks))
    for beta in (0.02, 0.1, 0.2, 0.25, 0.3, 0.4, 0.48):
        for rho in (1e-2, 1e-4, 1e-6):
            bd = bounds(ks, beta, rho)
            if not bd: continue
            best = 0
            for kind in ('arc', 'cells', 'arcs5', 'arcs40', 'comb2', 'comb4', 'comb16', 'comb64'):
                best = max(best, alternate(ks, beta, rho, 48, M, rand_set(M, beta, kind), it=4))
            for t, b in bd.items():
                r = best/b
                if r > worst.get(t, (0,))[0]: worst[t] = (r, name, beta, rho, best, b)
                if best > b*(1+1e-9): viol += 1; print('VIOLATION', name, beta, rho, t, best, b)
            if rho == 1e-4: print('  beta %.2f rho 1e-4: largest value found %.2e ; bounds %s' % (beta, best, {k: '%.2e' % v for k, v in bd.items()}))
    sys.stdout.flush()
print('largest ratio value/bound:', {k: ('%.3f' % v[0],)+v[1:4] for k, v in worst.items()})
print('violations:', viol)
