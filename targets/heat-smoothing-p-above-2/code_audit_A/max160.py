"""Maximum of D_s(R)/E RNR in the family R^2 = 1-eta+eta prod(1+beta x_i), n = 160, by Nelder-Mead with 120 digits; the best point is recomputed with 200 digits."""
import sys
from scipy.optimize import minimize
from high_precision import ratio_hp, fam
s = float(sys.argv[1]); n = 160; f = lambda p: -ratio_hp(fam(n, p), n, s, 120)[0]
r = minimize(f, [-96, 5.8], method='Nelder-Mead', options=dict(initial_simplex=[[-96, 5.8], [-93, 5.8], [-96, 6.6]], maxfev=36, xatol=.05, fatol=2e-5))
v = ratio_hp(fam(n, r.x), n, s, 200); print(f's={s} n={n}: maximum {-r.fun:.5f} at log eta={r.x[0]:.2f}, logit beta={r.x[1]:.2f}; with 200 digits {v[0]:.5f} (completeness of the two expansions: {v[1]:.12f}, {v[2]:.12f})')
