# Curated by Paata Ivanisvili
# Zonotopes L = sum [-z_i,z_i] in R^3, exact finite sums: s(L), w(L), P(L)
import numpy as np
P0 = 3*np.pi**2/4
def minE(v, w):
    """min over ellipsoids E, |E| = |B|, of sum w_i h_E(v_i); returns the value and S with h_E(v)^2 = v.S.v, det S = 1"""
    S = np.eye(3)
    for _ in range(400):
        h = np.sqrt(np.einsum('ij,jk,ik->i', v, S, v)); M = np.einsum('i,ij,ik->jk', w/h, v, v); S2 = np.linalg.inv(M); S2 /= np.linalg.det(S2)**(1/3)
        done = np.abs(S2-S).max() < 1e-13*np.abs(S2).max(); S = S2
        if done: break
    return (w*np.sqrt(np.einsum('ij,jk,ik->i', v, S, v))).sum(), S
def gen(z):
    iu = np.triu_indices(len(z), 1); v = np.cross(z[iu[0]], z[iu[1]]); return v[np.linalg.norm(v, axis=1) > 1e-14]
def stats(z):
    """s(L), w(L), P(L)"""
    n = gen(z); vol = 8/3*np.abs(n @ z.T).sum(); e, _ = minE(n, np.ones(len(n))); s = 8/3*e/vol**(2/3)/(4*np.pi/3)**(1/3)
    m, _ = minE(z, np.ones(len(z))); w = (4*np.pi/3)*(m/2)/(vol**(1/3)*(4*np.pi/3)**(2/3)); N = 4*n; nn = gen(N)
    return s, w, 8/3*np.abs(nn @ N.T).sum()/vol**2
