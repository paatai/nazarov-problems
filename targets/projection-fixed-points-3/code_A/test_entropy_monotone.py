# Curated by Paata Ivanisvili
# S(L) >= S(Pi L) >= S(Pi^2 L) for L = Z(f), and R(f) >= 0.   usage: python3 test_entropy_monotone.py seed ntests mode L
import sys, numpy as np
from sph import Sph, R_functional
from densities import random_density
seed, T, mode, L = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
S = Sph(L, Nt=int(2.4*L), Np=2*((3*L+5)//2)); rng = np.random.default_rng(seed); lg = lambda x: np.log(np.maximum(x, 1e-300))
def ent(h, f):
    V = S.av(f*h); return S.av(f*h*lg(f*h**4))/V-2*np.log(V)
bad = np.zeros(2, int)
for _ in range(T):
    f = random_density(rng, mode)(S.vec); f = f/S.av(f)
    k, g = S.val(S.C(f)), S.det(S.C(f)); h, f2 = S.val(S.C(g)), S.det(S.C(g)); k2, g2 = S.val(S.C(f2)), S.det(S.C(f2))
    s = [ent(k, g), ent(h, f2), ent(k2, g2)]; R = R_functional(S, f)['R']
    bad += [s[1] > s[0]+1e-9 or s[2] > s[1]+1e-9, R < -1e-9]
    print('S: %.5f %.5f %.5f   R %.5f   min curvatures %.1e %.1e' % (*s, R, g.min(), f2.min()), flush=True)
print(mode, 'violations [S monotone, R>=0]:', bad)
