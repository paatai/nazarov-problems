# Curated by Paata Ivanisvili
# The scaling table of Section 6.3 tested with the own matrix: finite limits and smallest eigenvalues for z -> 0.
import numpy as np
from mat import matrix, geom, SP, L, MM
om = np.linspace(0, np.pi, 61); one = np.ones_like(om)
for s0 in (1.333, 1.3665, 1.4):
    s = one*s0; j0, jd = s0-.86, s0-.65; tab = {'x': (-s0-1, -s0-.2, -s0-2.6, -s0-1.4), '0': (-j0, -j0, -j0-2, -2*jd-2+j0), 'inf': (MM, MM, MM+2, SP+1.2)}
    for reg in ('x', '0', 'inf'):
        res = []
        for z in (1e-2, 1e-6, 1e-12, 1e-24):
            a = one*z if reg != 'inf' else one/z; M = matrix(s, 'x' if reg == 'x' else 'o', a, om)[0]
            if reg != 'x':                      # back from D to W_r, then to the radial direction p/|p|
                r, R, R2, E, Pp, pr, pt, lR = geom('o', a, om); n0 = 1-(SP-s0)/2; S = np.zeros((len(om), 4, 4)); c, si = pr/R, pt/R
                # W_r = c W_1 - si W_2, W_t = si W_1 + c W_2 with e_1 = p/|p|; D = W_r - n0 W/r
                S[:, 0, 0] = c; S[:, 0, 1] = -si; S[:, 1, 0] = si; S[:, 1, 1] = c; S[:, 0, 2] = -n0/r; S[:, 2, 2] = 1; S[:, 3, 3] = 1; M = np.einsum('nji,njk,nkl->nil', S, M, S)
            w = np.array([z**(-b/2) for b in tab[reg]]); X = M*w[None, :, None]*w[None, None, :]; res.append((np.linalg.eigvalsh(X)[:, 0].min(), abs(X).max()))
        print('s=%.4f near %-3s smallest eigenvalue / largest entry of the scaled matrix at z = 1e-2, 1e-6, 1e-12, 1e-24:' % (s0, reg), ['%.2e / %.3g' % v for v in res])
