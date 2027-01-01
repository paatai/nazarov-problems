# Curated by Paata Ivanisvili
# What the sheet N131 gives for a set Sigma with N components, in comparison with the table in Section 3 of LAYERS_audited.md.
# See ../../AUDIT.md, part L, note on Sections 2 and 3 of LAYERS_audited.md.
#
# |Sigma| = 1. Fill all gaps of Sigma that are shorter than g. The new set Sigma' has gaps of at least g.
#   At most two components left:  kappa(E,Sigma') <= pi|E||Sigma'|, |Sigma'| <= 1+(N-1)g   (theorem on two intervals).
#   At least three components:    kappa(E,Sigma') <= pi|E| B(h1,h2,g), h1 >= h2 the two longest components, h1+h2 <= 1+(N-3)g,
#       B(h1,h2,g) = h1-h2 + (2/pi) sqrt((g+h1)(g+h2)) log cot(pi g/(4(g+h2)))             (theorem on the gaps, (ii)).
# So kappa(E,Sigma) <= c pi|E||Sigma| for all finite unions E, with c = the larger one of the two bounds, for every g.
# The maximum of B is taken on a grid; it is attained for h1+h2 as large as possible.
import numpy as np

TABLE = {3: 1.331, 4: 1.434, 5: 1.457, 6: 1.491, 7: 1.500, 8: 1.475}


def B(h1, h2, g):
    return h1-h2+2/np.pi*np.sqrt((g+h1)*(g+h2))*np.log(1/np.tan(np.pi*g/(4*(g+h2))))


def largest_B(m, g, n=400):
    h2 = np.linspace(1e-6, m/2, n)[:, None]
    r = np.linspace(0, 1, n)[None, :]
    return B(h2+r*(m-2*h2), h2, g).max()


if __name__ == '__main__':
    for N in range(3, 9):
        best = min((max(1+(N-1)*g, largest_B(1+(N-3)*g, g)), g) for g in np.linspace(.02, .1, 401))
        print('N = %d: c = %.4f (g = %.4f); table in LAYERS_audited.md: %.3f' % (N, best[0], best[1], TABLE[N]))
