# Curated by Paata Ivanisvili
# R(f) and log P(Z(f)) under Steiner symmetrisation (direction e_3) of the star body C with rho_C^4 = f.   usage: seed ntests mode L
import sys, numpy as np
from sph import Sph, R_functional
from densities import random_density, steiner
seed, T, mode, L = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
S = Sph(L, Nt=int(2.4*L), Np=2*((3*L+5)//2)); rng = np.random.default_rng(seed); bad = np.zeros(2, int)
for _ in range(T):
    fun = random_density(rng, mode); f = fun(S.vec); a, b = R_functional(S, f), R_functional(S, steiner(S, fun))
    dP, dR = np.log(b['P']/a['P']), b['R']-a['R']; bad += [dP > 1e-7, dR > 1e-7]
    print('R %.5f -> %.5f   log P %.6f -> %.6f' % (a['R'], b['R'], np.log(a['P']), np.log(b['P'])), flush=True)
print(mode, 'number of increases [log P, R]:', bad)
