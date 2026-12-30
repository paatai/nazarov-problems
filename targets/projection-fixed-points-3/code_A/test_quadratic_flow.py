# Curated by Paata Ivanisvili
# derivative of R and log P along f^{-1/2} -> f^{-1/2} + s Q ; prints eigenvalues of the matrix M (dF/ds = -tr(QM)) relative to Q_c = (E_m f^{1/2} X X^T)^{-1}
import sys, numpy as np
from sph import Sph, R_functional
from densities import random_density
seed, T, mode, L = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
S = Sph(L, Nt=int(2.4*L), Np=2*((3*L+5)//2)); v = S.vec; rng = np.random.default_rng(seed); neg = np.zeros(2, int)
F = lambda f: (lambda r: np.array([r['R'], np.log(r['P'])]))(R_functional(S, f))
for _ in range(T):
    f = random_density(rng, mode)(v); f = f/S.av(f); ph = f**-.5; h = S.val(S.C(S.det(S.C(f)))); m = f*h/S.av(f*h); M = np.zeros((2, 3, 3)); e = 1e-4*np.median(ph)
    for i in range(3):
        for j in range(i, 3):
            d = (F((ph+e*v[i]*v[j])**-2.)-F((ph-e*v[i]*v[j])**-2.))/(2*e); M[:, i, j] = M[:, j, i] = -d
    Qc = np.linalg.inv(np.einsum('iab,jab,ab->ij', v, v, S.w*m*f**.5)); ev = [np.sort(np.linalg.eigvals(Qc @ M[r]).real) for r in range(2)]
    neg += [ev[0].sum() <= 0, ev[1].sum() <= 0]; print('R', np.round(ev[0], 5), ' log P', np.round(ev[1], 5), flush=True)
print(mode, 'number of tests with non-negative derivative in the direction Q_c [R, log P]:', neg)
