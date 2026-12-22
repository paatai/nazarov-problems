"""Numerical test of the identity behind Theorem D, n = 3, for smooth bodies that do NOT satisfy (1).

For every K=-K, N=||.||_K, psi0 in {h_{Pi K}, N}, M positive definite (section 1 of the report):
  int_{S^2} psi0 N^-4 [3 <M DN,DN> - N Delta_M N] dw  =  int w(v) <Mv,v> dS_K(v),
  w = A_K for psi0 = h_{Pi K},   w = 1/h_K for psi0 = N.
Hence int Phi(N)(h_{PiK} - C N) d mu_M = 2 int Phi dr/r * int (A_K - C/h_K)<Mv,v> dS_K, which vanishes under (1).
N(x) = ( sum_i c_i <x,a_i>^4 )^(1/4).
"""
import numpy as np
rng = np.random.default_rng(3)


def grid(nz, nf):
    z, w = np.polynomial.legendre.leggauss(nz); f = 2*np.pi*(np.arange(nf)+.5)/nf
    Z, F = np.meshgrid(z, f, indexing='ij'); s = np.sqrt(1-Z**2)
    return np.stack([s*np.cos(F), s*np.sin(F), Z], -1).reshape(-1, 3), np.repeat(w[:, None]*2*np.pi/nf, nf, 1).ravel()


def norm_data(x, a):
    y = x@a.T; S = (y**4).sum(-1); N = S**.25
    g = (y**3@a)/N[..., None]**3                                        # gradient
    H = 3*np.einsum('...i,ij,ik->...jk', y**2, a, a)/N[..., None, None]**3 - 3*g[..., :, None]*g[..., None, :]/N[..., None, None]
    return N, g, H


def section_area(v, a, m=512):
    r = np.where(np.abs(v[:, :1]) > .7, [[0, 1., 0]], [[1., 0, 0]])
    e = r-(r*v).sum(1, keepdims=True)*v; e /= np.linalg.norm(e, axis=1, keepdims=True); f = np.cross(v, e)
    A = np.zeros(len(v)); p = 2*np.pi*np.arange(m)/m
    for c, s in zip(np.cos(p), np.sin(p)):
        A += (((c*e+s*f)@a.T)**4).sum(1)**-.5
    return A*np.pi/m


def run(a, M, nz=60, nf=120, NZ=300, NF=600):
    w, W = grid(nz, nf); N, g, H = norm_data(w, a)
    x, X = grid(NZ, NF); Nx, gx, _ = norm_data(x, a); src = gx*(X*Nx**-3)[:, None]    # v dS_K
    hPi = np.array([.5*np.abs(src@o).sum() for o in w])
    MM = np.einsum('ij,jk,ik->i', g, M, g); D = np.einsum('ijk,jk->i', H, M); gn = np.linalg.norm(g, axis=1)
    dens = N**-4*(3*MM-N*D)
    A = section_area(g/gn[:, None], a)
    L1, R1 = (W*hPi*dens).sum(), (W*A*MM/gn*N**-3).sum()
    L2, R2 = (W*N*dens).sum(), (W*MM*N**-3).sum()
    return L1, R1, L2, R2


print("%12s %12s %10s   %12s %12s %10s" % ("L(h_PiK)", "R(A_K)", "rel.diff", "L(N)", "R(1/h_K)", "rel.diff"))
for t in range(5):
    if t == 0: a = np.vstack([np.eye(3), .8*np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]])/np.sqrt(3)])
    else:
        a = rng.normal(size=(8, 3))
    B = rng.normal(size=(3, 3)); M = B@B.T+.2*np.eye(3)
    L1, R1, L2, R2 = run(a, M)
    print("%12.6f %12.6f %10.1e   %12.6f %12.6f %10.1e" % (L1, R1, L1/R1-1, L2, R2, L2/R2-1), flush=True)
