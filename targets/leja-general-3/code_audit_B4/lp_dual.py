# Curated by Paata Ivanisvili
# Certificates that (N_e) fails: a probability nu on A (constant density on cells) with p_nu(w) > p_nu(z) for all w in A (A = union of the cells), p_nu(w) = int |w-X|^e dnu(X).
# nu is optimized over 33 Chebyshev points w per cell and then tested on a much finer set; integrals over cells containing or touching w are exact.
from lp_static import *
E = lambda deg: np.exp(1j*np.radians(deg)); star = lambda degs: [(0j, E(g)) for g in degs]
L = poly([0j, 2+0j, 2+1j, 1+1j, 1+2j, 2j]); g20, w20 = np.polynomial.legendre.leggauss(20); g20 = g20/2; w20 = w20/2
ed = np.r_[0, 2.0**-np.arange(30, 0, -1)]; hs = np.diff(ed); gs = (ed[:-1, None]+hs[:, None]*(g20[None, :]+.5)).ravel(); ws = (hs[:, None]*w20[None, :]).ravel(); gs, ws = np.r_[gs-.5, .5-gs], np.r_[ws, ws]
def mean_cells(W, C, e):                                              # matrix of (1/|cell|) int_cell |w-X|^e |dX|
    a, b = C[:, 0], C[:, 1]; c = (a+b)/2; h = b-a; l = abs(h); M = np.empty((len(W), len(C)))
    for i in range(0, len(W), 300):
        w = W[i:i+300]; M[i:i+300] = (abs(w[:, None, None]-(c[:, None]+h[:, None]*g20[None, :])[None])**e*w20).sum(-1)
        t = (np.conj(h)[None, :]*(w[:, None]-c[None, :]))/l[None, :]**2; on = (abs(t.imag) < 1e-9) & (abs(t.real) < 1.5)      # w on the line of the cell, near it: exact
        p, q = .5-t.real, .5+t.real; ex = l[None, :]**e*(np.sign(p)*abs(p)**(1+e)+np.sign(q)*abs(q)**(1+e))/(1+e); M[i:i+300][on] = ex[on]
        near = ~on & (abs(w[:, None]-c[None, :]) < 2*l[None, :])                                        # close, not on the line: graded quadrature
        for r_, k_ in zip(*np.nonzero(near)): M[i+r_, k_] = (abs(w[r_]-(c[k_]+h[k_]*gs))**e*ws).sum()
    return M
for name, S, z, rho, e in (('T, stem, d=1/64', star([0, 180, 270]), -1j/64, 1/256, .2), ('L-shape, d=1/64', L, 1+1/64+1j, 1/256, .2), ('L-shape, z=corner', L, 1+1j, 1/16, .1), ('5-star, d=1/16', star([0, 72, 144, 216, 288]), 1/16+0j, 1/64, .1), ('L-shape, z=corner', L, 1+1j, 1/64, .02)):
    C = cells(S, z, rho, 14); a, b = C[:, 0], C[:, 1]; W = np.concatenate([a+(b-a)*t for t in (1-np.cos(np.pi*np.arange(33)/32))/2]); pz = mean_cells(np.array([z]), C, e)[0]; R = abs((a+b)/2-z)
    sc = R**(1-e)/rho; M = (mean_cells(W, C, e)-pz)*sc[None, :]; n = len(C); wt = np.ones(len(W))      # nu_j = sc_j * variable_j, uniform margin
    r = linprog(np.r_[np.zeros(n), -1.0], A_ub=np.c_[-M, wt], b_ub=np.zeros(len(W)), A_eq=np.r_[np.ones(n), 0][None, :], b_eq=[1.0], bounds=[(0, None)]*n+[(None, None)], method='highs')
    nu = r.x[:-1]; V = np.concatenate([a+(b-a)*t for t in np.linspace(0, 1, 82)]); D = ((mean_cells(V, C, e)-pz)*sc[None, :]) @ nu
    print(f'{name:18s} e={e}: optimum = {-r.fun:.2e}; on {len(V)} points w: min of (p_nu(w)-p_nu(z)) = {D.min():.2e}', flush=True)
