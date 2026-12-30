# Curated by Paata Ivanisvili
from flint import arb, acb, acb_mat

def cexp_i(x):
    return (acb(0, 1) * acb(x)).exp()

def coeffs(lam, zeros):
    # coefficients of the sum with frequencies lam that vanishes at the given n-1 points, first coefficient 1
    n = len(lam)
    A = acb_mat(n - 1, n - 1, [cexp_i(lam[j] * zeros[k]) for k in range(n - 1) for j in range(1, n)])
    b = acb_mat(n - 1, 1, [-cexp_i(lam[0] * zeros[k]) for k in range(n - 1)])
    x = A.solve(b)
    return [acb(1)] + [x[j, 0] for j in range(n - 1)]
