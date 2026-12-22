# Curated by Paata Ivanisvili
# Functions of check_thms123.py (exact Gram matrices and the dual problem), without the runs.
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

