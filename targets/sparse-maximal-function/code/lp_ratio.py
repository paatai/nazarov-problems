# Curated by Paata Ivanisvili
# Illustration, NOT used in the proof.  n = 1 on the circle, N points, trigonometric polynomials.  Local maximization of
#   mean(sup_y f_y g_y) / (<f><g> + mean|D[f,g]|)   over f, g >= 0
# by alternating linear programs (f fixed, g optimal for the current levels y; then exchanged).  Usage: python3 lp_ratio.py N seed
import numpy as np, sys, time
from scipy.optimize import linprog
import scipy.sparse as sp
N = int(sys.argv[1]) if len(sys.argv) > 1 else 32
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
t0 = time.time(); rng = np.random.default_rng(seed)
fr = np.fft.fftfreq(N, 1/N); Z = np.arange(-(N//2-1), N//2); x = 2*np.pi*np.arange(N)/N
E = np.exp(2j*np.pi*np.outer(np.arange(N), np.arange(N))/N); Fm = np.conj(E)/N
def sym(xi, z):                                   # symbol of D: -i(zeta+xi)(xi^2+zeta^2)^{-1/2}
    den = np.hypot(xi, z); den = np.where(den == 0, 1, den)
    return np.where((xi == 0) & (z == 0), 0, -1j*(z+xi)/den)
def mat(u, var):                                  # matrix of D acting on the variable function, the other one (u) fixed
    uh = np.fft.fft(u)/N; S = np.zeros((N, N), complex)
    for z in Z:
        o = z-Z; ok = np.abs(o) < N//2
        S[z % N, Z[ok] % N] = (uh[o % N]*(sym(o, z) if var == 'g' else sym(Z, z)))[ok]
    return np.real(E @ S @ Fm)
ys = np.concatenate([[0], 2*np.pi/N*np.exp(np.linspace(0, np.log(N), 36))])
def ext(u): h = np.fft.fft(u); return np.array([np.real(np.fft.ifft(h*np.exp(-np.abs(fr)*y))) for y in ys])
KER = [np.eye(N)]+[np.sinh(y)/(np.cosh(y)-np.cos(x[:, None]-x[None, :]))/N for y in ys[1:]]
def lp(M, q):
    I = sp.identity(N); Ms = sp.csr_matrix(M); A = sp.vstack([sp.hstack([Ms, -I]), sp.hstack([-Ms, -I])]).tocsr()
    r = linprog(-np.concatenate([q/N, np.zeros(N)]), A_ub=A, b_ub=np.zeros(2*N), A_eq=np.ones((1, 2*N))/N, b_eq=[1.0], bounds=(0, None), method='highs')
    return -r.fun, np.maximum(r.x[:N], 0)
def q_of(u, lev):
    uy = ext(u); q = np.zeros(N)
    for i in range(N): q += uy[lev[i], i]*KER[lev[i]][i]
    return q
best = 0
for st in range(4):
    f = np.ones(N)
    for b in (1, 3, 9): f = f*(1+0.95*np.cos(b*x+6.28*rng.random()))
    if st % 2: f = rng.random(N)**3
    f /= f.mean(); g = rng.random(N)**3; h = []
    for it in range(9):
        lev = np.argmax(ext(f)*ext(g), axis=0); c, g = lp(mat(f, 'g'), q_of(f, lev)); g = g/g.mean() if g.mean() > 0 else g
        lev = np.argmax(ext(f)*ext(g), axis=0); c, f = lp(mat(g, 'f'), q_of(g, lev)); f = f/f.mean(); h.append(c)
        if it > 2 and h[-1]-h[-2] < 2e-3: break
    best = max(best, c); print('N', N, 'start', st, 'values', np.round(h, 3), flush=True)
print('N', N, 'seed', seed, 'best %.3f' % best)
