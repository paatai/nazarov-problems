# Curated by Paata Ivanisvili
# constructor_A5.md, Section 3: the identities (3.1), (3.3), (3.4) on random point measures, and the quantization of
# tr H_t on examples (planes, lattices, a Cantor measure).
import numpy as np
rng = np.random.default_rng(0)
m = 9
sig = np.linspace(0, 2, 20001)
def bump(x):
    return np.where(x > 0, np.exp(-1/np.maximum(x, 1e-300)), 0.0)
ph = bump(2 - sig)/(bump(2 - sig) + bump(sig - 1))              # phi = 1 on [0,1], 0 on [2,infty), smooth, non-increasing
cum = np.concatenate([[0], np.cumsum(.5*(ph[1:]*sig[1:]**(m-1) + ph[:-1]*sig[:-1]**(m-1))*np.diff(sig))])
phi = lambda r: np.interp(r, sig, ph, right=0.0)
def w(r):
    r = np.maximum(r, 1e-12)
    return np.where(r < 1, 1/m, np.interp(np.minimum(r, 2), sig, cum)*r**(-m))
mrw = lambda r: m*w(r) - phi(r)                                  # -r w'(r)
def data(Y, M, x, t, s):
    u = Y - x; r = np.linalg.norm(u, axis=1); keep = r > 0; o = u[keep]/r[keep][:, None]
    W = t**-s*np.sum(M*w(r/t))
    X = t**-s*np.einsum('i,ij,ik->jk', M[keep]*mrw(r[keep]/t), o, o)
    b = t**-s*np.sum((M*w(r/t))[:, None]*u/t, axis=0)
    return W, X, b
Y = rng.normal(size=(60, 3)); M = rng.random(60); x = np.array([.3, -.2, .1]); s, t, e = 1.6, .9, 1e-5
W, X, b = data(Y, M, x, t, s)
dW = (data(Y, M, x, t*np.exp(e), s)[0] - data(Y, M, x, t*np.exp(-e), s)[0])/(2*e)
Db = np.array([(data(Y, M, x + e*v, t, s)[2] - data(Y, M, x - e*v, t, s)[2])/(2*e) for v in np.eye(3)]).T
print("(3.3) error", abs(dW - (np.trace(X) - s*W))/W, "  (3.4) error", np.abs(Db + (W*np.eye(3) - X)/t).max()/W)
r = np.linspace(.5, 6, 2000); print("(3.1) 0 <= -r w' <= m w:", mrw(r).min() >= -1e-12, bool(np.all(mrw(r) <= m*w(r) + 1e-12)))

def show(name, Y, M, x, s, ts):
    print(name)
    for t in ts:
        W, X, b = data(Y, M, x, t, s); H = X/W
        print(f"   t={t:8.3g}  |b_t|/W_t={np.linalg.norm(b)/W:7.4f}  eigenvalues of H_t: {np.round(np.sort(np.linalg.eigvalsh(H))[::-1], 3)}")
g = np.arange(-60, 61)
L2 = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2).astype(float)
show("lattice Z x 0.1 Z in the plane (0 -> 1 -> 2 directions)", L2*np.array([1.0, .1]), np.ones(len(L2)), np.zeros(2), 1.5, [.03, .2, .35, .8, 2.0, 2.6])
C = np.array([0.0])
for k in range(10): C = np.concatenate([C, C + 2*3.0**(-k-1)])
CC = np.stack([C, 0*C], 1)
show("Cantor measure (dimension log 2/log 3) in the plane, at the point 0", CC, np.ones(len(CC))/len(CC), np.zeros(2), np.log(2)/np.log(3), [3.0**-j for j in range(0, 7)])
show("the same at a point in the middle generation", CC, np.ones(len(CC))/len(CC), CC[341], np.log(2)/np.log(3), [3.0**-j for j in range(0, 7)])
