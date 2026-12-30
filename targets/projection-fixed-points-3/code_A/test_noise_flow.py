# Curated by Paata Ivanisvili
# Noise flow df/dt = 1/2 Sigma : D^2 sqrt(f), f homogeneous of degree -4 (it preserves f = |Ax|^{-4}).
# For F = R, S(L), log(|Pi L|/|L|^2), L = Z(f), the matrix M with -dF/dt = tr(Sigma M) is computed by central differences.
# usage: python3 test_noise_flow.py seed number mode(bumps|cube|prism) L [other]
#   "other": sqrt(f) is replaced by another positive function of degree -2 (control experiment)
import sys
import numpy as np
from sph import Sph
from densities import random_density
seed, T, mode, L = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
other = len(sys.argv) > 5
S = Sph(L, Nt=int(2.4*L), Np=2*((3*L+5)//2)); v = S.vec; rng = np.random.default_rng(seed)
lg = lambda x: np.log(np.maximum(x, 1e-300))
st, ct = S.st[:, None], S.ct[:, None]; cp, sp = np.cos(S.ph)[None], np.sin(S.ph)[None]
et = np.stack([ct*cp, ct*sp, -st*np.ones_like(cp)]); ep = np.stack([-sp*np.ones_like(ct), cp*np.ones_like(ct), 0*(ct*cp)])
out = lambda a, b: np.einsum('iab,jab->ijab', a, b)

def D2(w):
    """Hessian in R^3, on the unit sphere, of the extension of w with degree -2"""
    u, ut, up, Qtt, Qtp, Qpp = S.hess(S.ana(w)); a = -2.
    H = a*(a-1)*u*out(v, v)
    for g_, e in ((ut, et), (up, ep)): H = H+(a-1)*g_*(out(v, e)+out(e, v))
    return H+(Qtt+(a-1)*u)*out(et, et)+(Qpp+(a-1)*u)*out(ep, ep)+Qtp*(out(et, ep)+out(ep, et))

def F(f):
    k = S.val(S.C(f)); g = S.det(S.C(f)); h = S.val(S.C(g)); f2 = S.det(S.C(g)); Z = S.av(f*h); Z2 = S.av(h*f2)
    A = S.av(f*h/Z*lg(f*h**4)); B = S.av(g*k/Z*lg(g*k**4))
    return np.array([A-B-np.log(Z2/Z), B-2*np.log(Z), np.log(Z2/Z**2)])

names = ['R', 'S(L)', 'log P(L)']; bad = np.zeros(3, int)
for _ in range(T):
    f = random_density(rng, mode)(v); f = f/S.av(f)
    w = np.sqrt(f)*(np.exp(.7*np.log(random_density(rng, 'bumps')(v)+.3)) if other else 1); H = D2(w); M = np.zeros((3, 3, 3))
    for i in range(3):
        for j in range(i, 3):
            d = .5*H[i, j]; e = 1e-3*np.min(f/np.maximum(np.abs(d), 1e-300)); M[:, i, j] = M[:, j, i] = -(F(f+e*d)-F(f-e*d))/(2*e)
    ev = [np.linalg.eigvalsh(M[r]) for r in range(3)]
    for r in range(3): bad[r] += ev[r][0] < -1e-6*max(1e-3, abs(ev[r][2]))
    print('  '.join('%s %.4f eig %s' % (names[r], F(f)[r], np.round(ev[r], 5)) for r in range(3)), flush=True)
print(mode, 'other' if other else 'sqrt(f)', '- number of matrices with a negative eigenvalue', dict(zip(names, bad.tolist())), 'of', T)
