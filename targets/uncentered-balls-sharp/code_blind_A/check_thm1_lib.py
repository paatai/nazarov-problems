"""Two functions used by check_thm1.py and check_extra.py."""
import numpy as np


def leave(z, i, w):
    """distance at which z_i + r w leaves the Voronoi cell of z_i"""
    v = np.delete(z, i, 0) - z[i]; c = w @ v.T; q = (v ** 2).sum(1)[None] / 2
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(c > 0, q / c, np.inf).min(1)


def bounded_cell(z, y):
    """Omega_y bounded iff y is in the interior of conv F"""
    from scipy.optimize import linprog
    n = z.shape[1]; A = (z - y); s = linprog(np.zeros(len(z)), A_eq=np.vstack([A.T, np.ones(len(z))]), b_eq=np.r_[np.zeros(n), 1], bounds=[(1e-6, None)] * len(z))
    return s.status == 0
