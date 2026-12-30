# Curated by Paata Ivanisvili
# Test of the TRUE linearised statement of N082 (constructor C, Theorem 1 to first order in eps):
#   F0 = Re P harmonic, q1 = real polynomial in (z, zbar), |q1| <= 1 on the disc.  Find psi, V=(V1,V2) and a harmonic H with
#       psi*F0 - grad F0 . V = W,   W = W_part + H,   Lap W_part = q1*F0  (exact, polynomial),
#   minimising t:  |psi| <= t,  |D V| <= t (all four partial derivatives, difference quotients on the grid).
# If Theorem 1 is true, t stays bounded for all P (in particular when N -> infinity).  psi = 0 gives the problem without freedom of phi.
import numpy as np, sys, time
from scipy.optimize import linprog
import scipy.sparse as sps
def poly_P(kind, N, phase=1.0):
    if kind == 'ringgap':
        a = np.exp(2j*np.pi*np.arange(1, N)/N)*0.5; P = np.poly1d(np.poly(a)).integ(); P = P-P(0.5)   # z*=0.5 is the gap; F0(z*)=0
    elif kind == 'cheb':      # Im T_N(z/0.6): N-1 critical zeros on the real axis
        T = np.polynomial.chebyshev.Chebyshev.basis(N).convert(kind=np.polynomial.Polynomial)
        P = np.poly1d((-1j*T.coef*(1/0.6)**np.arange(N+1))[::-1])
    elif kind == 'double':
        rng = np.random.default_rng(100+N); a = 0.7*np.sqrt(rng.random(N))*np.exp(2j*np.pi*rng.random(N)); P = np.poly1d(np.poly(np.repeat(a, 2)))
    elif kind == 'random':
        rng = np.random.default_rng(N); a = 0.8*np.sqrt(rng.random(N))*np.exp(2j*np.pi*rng.random(N)); P = np.poly1d(np.poly(a)).integ()
    elif kind == 'power': P = np.poly1d([1]+[0]*N)
    return P*phase
def solve(P, qc, n=41, deg=None, withpsi=True, W0=None):
    """qc: dict (a,b)->c, q1 = Re sum c z^a zb^b ; normalised by its sup on the grid."""
    P = np.poly1d(P); N = P.order; dP = P.deriv(); g = np.linspace(-1, 1, n); h = g[1]-g[0]
    X, Y = np.meshgrid(g, g, indexing='ij'); Z = X+1j*Y; ins = np.abs(Z) <= 1+1e-12; z = Z[ins]; m = z.size; zb = z.conj()
    idx = -np.ones((n+1, n+1), int); idx[:n, :n][ins] = np.arange(m)
    nq = np.abs(sum(np.real(c*z**a*zb**b) for (a, b), c in qc.items())).max() if qc else 1.0
    # q1 F0 = (1/4) sum (c z^a zb^b + cc)(P + Pbar):   Lap^{-1} z^a zb^b = z^{a+1} zb^{b+1}/(4(a+1)(b+1))
    W = np.zeros(m); pc = P.c[::-1]
    for (a, b), c in qc.items():
        for k, p in enumerate(pc):
            if p != 0:
                W += np.real(c*p*z**(a+k+1)*zb**(b+1)/(4*(a+k+1)*(b+1)))/2 + np.real(c*np.conj(p)*z**(a+1)*zb**(b+k+1)/(4*(a+1)*(b+k+1)))/2
    W /= nq
    if W0 is not None: W = W0
    F = np.real(P(z)); fz = dP(z); Gx = fz.real; Gy = -fz.imag
    deg = deg or N+12
    B = np.vander(z, deg+1, increasing=True); H = np.hstack([B.real, B[:, 1:].imag])
    # row scaling by local size of F0 (does not change the LP, improves conditioning)
    s = np.max(np.abs(np.real(P(z[:, None]+h*np.exp(2j*np.pi*np.arange(16)/16)[None, :]))), axis=1)
    Hs = H/s[:, None]; Hs /= np.abs(Hs).max(0)
    D = lambda v: sps.diags(v/s)
    nH = Hs.shape[1]; nv = 3*m+nH+1
    Aeq = sps.hstack([D(F) if withpsi else D(0*F), D(-Gx), D(-Gy), sps.csr_matrix(-Hs), sps.csr_matrix((m, 1))]).tocsr(); beq = W/s
    ii, jj = np.where(ins); rows = []; 
    e = []
    for di, dj in ((1, 0), (0, 1)):
        k = idx[ii+di, jj+dj]; ok = k >= 0; e.append(np.stack([np.arange(m)[ok], k[ok]], 1))
    e = np.concatenate(e); ne = len(e)
    E = sps.csr_matrix((np.r_[-np.ones(ne), np.ones(ne)]/h, (np.r_[np.arange(ne), np.arange(ne)], np.r_[e[:, 0], e[:, 1]])), shape=(ne, m))
    O = sps.csr_matrix((ne, m)); OH = sps.csr_matrix((ne, nH)); one = sps.csr_matrix(np.ones((ne, 1)))
    I = sps.eye(m); Om = sps.csr_matrix((m, m)); OmH = sps.csr_matrix((m, nH)); onem = sps.csr_matrix(np.ones((m, 1)))
    Aub = sps.vstack([sps.hstack([O, E, O, OH, -one]), sps.hstack([O, -E, O, OH, -one]), sps.hstack([O, O, E, OH, -one]), sps.hstack([O, O, -E, OH, -one]),
                      sps.hstack([I, Om, Om, OmH, -onem]), sps.hstack([-I, Om, Om, OmH, -onem])]).tocsr()
    c = np.zeros(nv); c[-1] = 1
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(Aub.shape[0]), A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*(nv-1)+[(0, None)], method='highs-ipm', options={'time_limit': 300})
    if r.x is None or r.eqlin.marginals is None:      # numerical trouble of the interior point code: dual simplex
        r = linprog(c, A_ub=Aub, b_ub=np.zeros(Aub.shape[0]), A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*(nv-1)+[(0, None)], method='highs-ds', options={'time_limit': 900})
    return (r.x[-1] if r.x is not None else float('nan')), r
qs = {'1': {(0, 0): 1}, 'x': {(1, 0): 1}, 'y': {(1, 0): -1j}, 'y T3-type(x) y': {(1, 0): -1j, (2, 1): 1j*0.7, (3, 0): 0.6j},
      'xy': {(2, 0): -1j}, 'z^4 zb^2': {(4, 2): 1}, 'zb^3': {(3, 0): np.exp(0.4j), (1, 2): 0.8}}
if __name__ == '__main__':
    n = int(sys.argv[1]); fam = sys.argv[2]; Ns = [int(a) for a in sys.argv[3].split(',')]; ph = complex(sys.argv[4]) if len(sys.argv) > 4 else 1
    for N in Ns:
        P = poly_P(fam, N, ph); out = []
        for name, qc in qs.items():
            t0 = time.time(); t, r = solve(P, qc, n); t2, r2 = solve(P, qc, n, withpsi=False)
            out.append(f'{name}: {t:.4f} (psi=0: {t2:.4f})')
        print(f'{fam} N={N} n={n} phase={ph}: '+' | '.join(out), flush=True)
