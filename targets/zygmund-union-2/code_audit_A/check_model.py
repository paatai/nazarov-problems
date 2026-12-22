# Audit A, Proposition 3: the example is the image of spectral subspaces of the group T x Z/J.
# x in [0,1) <-> (y,p) = (Jx mod 1, floor(Jx)) is a measure isomorphism; sigma_j(x) = w^{jp}; g(x) = G(Jx) for g with spectrum J*Gamma'.
import numpy as np
from fractions import Fraction as Fr
Gam = [4**k for k in range(6)]                       # Gamma' (R = 1), Gamma = J*Gamma'
def piece_integral(d, a, b):                         # integral over [a,b] of e(d x), d integer, a,b rational: exact zero test
    if d == 0: return complex(b-a)
    if (Fr(d)*(b-a)).denominator == 1 : return 0j    # full periods
    return (np.exp(2j*np.pi*float(d*b))-np.exp(2j*np.pi*float(d*a)))/(2j*np.pi*d)
for J in range(2, 7):
    w = np.exp(2j*np.pi/J); idx = [(j, g) for j in range(1, J+1) for g in Gam]
    A = np.array([[sum(w**((j-l)*p)*piece_integral(J*(g-h), Fr(p, J), Fr(p+1, J)) for p in range(J)) for (l, h) in idx] for (j, g) in idx])
    gram = abs(A-np.eye(len(idx))).max()
    # control: with a spectrum that is not in JZ the spaces are not orthogonal
    bad = [1, 5, 22]; idb = [(j, g) for j in range(1, J+1) for g in bad]
    B = np.array([[sum(w**((j-l)*p)*piece_integral(g-h, Fr(p, J), Fr(p+1, J)) for p in range(J)) for (l, h) in idb] for (j, g) in idb])
    ctrl = abs(B-np.eye(len(idb))).max()
    # sum of the pieces: J * 1_{[0,1/J)} g
    rng = np.random.default_rng(J); c = rng.normal(size=6)+1j*rng.normal(size=6); x = rng.random(4000)
    g = np.exp(2j*np.pi*np.outer(x, J*np.array(Gam)))@c; p = np.floor(J*x)
    F = sum(w**(j*p) for j in range(1, J+1))*g; e1 = abs(F-np.where(p == 0, J*g, 0)).max()
    # group model: a general element sum_j sigma_j g_j of the sum space is the function sum_j w^{jp} G_j(y) on T x Z/J
    C = rng.normal(size=(J, 6))+1j*rng.normal(size=(J, 6)); y = (J*x) % 1
    U = sum(np.exp(2j*np.pi*j*np.floor(J*x)/J)*(np.exp(2j*np.pi*np.outer(x, J*np.array(Gam)))@C[j-1]) for j in range(1, J+1))
    Ug = sum(w**(j*p)*(np.exp(2j*np.pi*np.outer(y, Gam))@C[j-1]) for j in range(1, J+1)); e2 = abs(U-Ug).max()
    # H_1 is not invariant under translations of T: norm of the projection of sigma_1(.+s) e_g(.+s) onto H_1
    s = 1/(4*J); def_phi = lambda k: (1-J*s+J*s*w) if k == 0 else (w-1)*J*(np.exp(-2j*np.pi*J*k/J)-np.exp(-2j*np.pi*J*k*(1/J-s)))/(-2j*np.pi*J*k)
    pr = sum(abs(def_phi(h-Gam[2]))**2 for h in Gam)
    print('J=%d  |Gram-I|=%.1e  control (spectrum not in JZ)=%.2f  sum formula %.1e  group model %.1e  |P_{H_1} tau_s u|^2/|u|^2=%.3f' % (J, gram, ctrl, e1, e2, pr))
    assert gram < 1e-12 and ctrl > .01 and e1 < 1e-9 and e2 < 1e-8 and pr < .999
print('all checks passed')
