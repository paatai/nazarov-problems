# Curated by Paata Ivanisvili
# d = 3, random even f on S^2.  Checks
#   (i)  h(a_1) - h(X_1) = I(X1vX2 ; a_1 | X1) + E log r          (Theorem C(i))
#   (b)  R(f) = 4 I - D(P1||P2), total mass of P2 = 1               (Claim 3(b))
# Left sides: deterministic quadrature.  Right sides: Monte Carlo (points with density f, weight |det|,
# integrand symmetrized over the 6 permutations of the vertices).
import sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
AMP = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
NS = int(sys.argv[3]) if len(sys.argv) > 3 else 200000

# f = exp(even polynomial of degree <= 4)
A2 = rng.normal(size=(3, 3)); A2 = (A2 + A2.T) / 2
V4 = rng.normal(size=(4, 3)); V4 /= np.linalg.norm(V4, axis=1, keepdims=True)
c4 = rng.normal(size=4)


def logf(x):
    q = np.einsum('...i,ij,...j->...', x, A2, x)
    return AMP * (0.5 * q + ((x @ V4.T) ** 4) @ c4)


def f(x):
    return np.exp(logf(x))


def frame(a):
    h = np.where(np.abs(a[..., :1]) < 0.7, np.array([1.0, 0, 0]), np.array([0, 1.0, 0]))
    e = np.cross(a, h); e /= np.linalg.norm(e, axis=-1, keepdims=True)
    return e, np.cross(a, e)


NC = 64
phi = 2 * np.pi * np.arange(NC) / NC
C, S = np.cos(phi), np.sin(phi)


def sigma(a, fun=f):
    e, e2 = frame(a)
    y = C[:, None] * e[..., None, :] + S[:, None] * e2[..., None, :]
    w = fun(y) * 2 * np.pi / NC
    return np.einsum('...p,...pi,...pj->...ij', w, y, y)


def gfun(a):
    s = sigma(a)
    tr = np.trace(s, axis1=-2, axis2=-1)
    tr2 = np.einsum('...ij,...ji->...', s, s)
    return 0.5 * (tr**2 - tr2)          # determinant on the plane a^perp


tn, tw = np.polynomial.legendre.leggauss(20)
tn, tw = (tn + 1) / 2, tw / 2
NP = 40
ph = 2 * np.pi * np.arange(NP) / NP


def cosT(a, fun):
    e, e2 = frame(a)
    st = np.sqrt(1 - tn**2)
    x = (tn[:, None, None] * a[..., None, None, :]
         + (st[:, None] * np.cos(ph))[..., None] * e[..., None, None, :]
         + (st[:, None] * np.sin(ph))[..., None] * e2[..., None, None, :])
    v = fun(x)
    return np.einsum('...tp,t,t->...', v, tw, tn) * 2 * np.pi / NP


# grid on the sphere (all of it, functions are even)
zn, zw = np.polynomial.legendre.leggauss(24)
PH = 2 * np.pi * np.arange(48) / 48
G = np.array([[np.sqrt(1 - z * z) * np.cos(p), np.sqrt(1 - z * z) * np.sin(p), z] for z in zn for p in PH])
W = np.repeat(zw, 48) * 2 * np.pi / 48


def basis(x, L=14):
    # even monomials of degree L restricted to the sphere span all even polynomials of degree <= L
    out = []
    X = [np.ones(x.shape[0])]
    P = [[np.ones(x.shape[0])] for _ in range(3)]
    for i in range(3):
        for _ in range(L):
            P[i].append(P[i][-1] * x[:, i])
    for i in range(L + 1):
        for j in range(L + 1 - i):
            out.append(P[0][i] * P[1][j] * P[2][L - i - j])
    return np.stack(out, 1)


gG = gfun(G)
kG = cosT(G, f)
B = basis(G)
sw = np.sqrt(W)


def fit(v):
    c, *_ = np.linalg.lstsq(B * sw[:, None], np.log(v) * sw, rcond=1e-13)
    err = np.abs(B @ c - np.log(v)).max()
    return c, err


cg, eg = fit(gG)
ck, ek = fit(kG)
gfit = lambda x: np.exp(basis(x.reshape(-1, 3)) @ cg).reshape(x.shape[:-1])
kfit = lambda x: np.exp(basis(x.reshape(-1, 3)) @ ck).reshape(x.shape[:-1])
hG = np.concatenate([cosT(G[i:i + 64], gfit) for i in range(0, len(G), 64)])
ch, eh = fit(hG)
hfit = lambda x: np.exp(basis(x) @ ch)
print("fit errors log g,k,h: %.1e %.1e %.1e" % (eg, ek, eh), " max/min f %.1f" % (f(G).max() / f(G).min()))

fG = f(G)
L3 = (W * fG * hG).sum()
L3b = (W * gG * kG).sum()
print("int f h_{PiL} = %.6f, int g k = %.6f" % (L3, L3b))
m = fG * hG / L3
mp = gG * kG / L3b
A = -(W * mp * np.log(mp)).sum() + (W * m * np.log(m)).sum()


def gfun2(v):     # f_{Pi L} from g
    s = sigma(v, gfit)
    tr = np.trace(s, axis1=-2, axis2=-1)
    return 0.5 * (tr**2 - np.einsum('...ij,...ji->...', s, s))


PL = (W * hG * gfun2(G)).sum() / 3
R = (W * m * np.log(fG * hG**4)).sum() - (W * mp * np.log(gG * kG**4)).sum() - np.log(PL / (L3 / 3))

# --- Monte Carlo: points with density f (rejection), weight |det|, integrand averaged over the 6 permutations ---
fmax = f(G).max() * 1.05


def draw(n):
    out, m0 = [], 0
    while m0 < n:
        v = rng.normal(size=(200000, 3))
        v /= np.linalg.norm(v, axis=1, keepdims=True)
        fv = f(v)
        assert fv.max() <= fmax
        v = v[rng.random(len(v)) * fmax < fv]
        out.append(v)
        m0 += len(v)
    return np.concatenate(out)[:n]


if len(sys.argv) > 4:
    rng = np.random.default_rng(int(sys.argv[4]))      # separate seed for the Monte Carlo part
pts = draw(3 * NS).reshape(3, NS, 3)
mass = (W * fG).sum()
V = [pts[0], pts[1], pts[2]]
logfV = [logf(v) for v in V]
loghV = [basis(v) @ ch for v in V]
line, nr, Sg, lg, lk = {}, {}, {}, {}, {}
for i, j in ((0, 1), (1, 2), (0, 2)):
    u = np.cross(V[i], V[j])
    q = np.linalg.norm(u, axis=1)
    u = u / q[:, None]
    line[i, j] = line[j, i] = u
    nr[i, j] = nr[j, i] = q
    Sg[i, j] = Sg[j, i] = np.concatenate([sigma(u[r:r + 20000]) for r in range(0, NS, 20000)])
    B_ = basis(u)
    lg[i, j] = lg[j, i] = B_ @ cg
    lk[i, j] = lk[j, i] = B_ @ ck
det = np.abs(np.einsum('ij,ij->i', np.cross(V[0], V[1]), V[2]))


def lgam(i, j):                 # log gamma(line ij ; vertex i)
    u = np.cross(line[i, j], V[i])
    return np.log(np.einsum('ni,nij,nj->n', u, Sg[i, j], u))


from itertools import permutations
Is = np.zeros(NS)
for a_, b_, c_ in permutations(range(3)):   # X, Y, Z
    Xa = det / nr[b_, c_]                    # |X . a|
    lp1 = logfV[b_] + lgam(b_, c_) + 2 * np.log(nr[a_, b_]) - np.log(2) - lg[b_, c_] - np.log(Xa)
    lp2 = lk[a_, b_] + lgam(a_, b_) - np.log(2) - loghV[a_]
    Is += (lp1 - lp2) / 6
w = det
N1 = det.mean() * mass**3
lr = np.log(det) - np.log(nr[0, 1] * nr[1, 2] * nr[0, 2])
mean = lambda v: (w * v).sum() / w.sum()
err = lambda v: np.sqrt((w**2 * (v - mean(v)) ** 2).sum()) / w.sum()
I = mean(Is)
ldabc = 2 * np.log(det) - np.log(nr[0, 1] * nr[1, 2] * nr[0, 2])
lP1 = np.log(det) + sum(logfV) - np.log(2 * L3)     # N1 = 6|L| = 2 L3 (compared with the sample value below)
lP2 = 4 * ldabc + lg[0, 1] + lg[1, 2] + lg[0, 2] - np.log(6 * PL) - 3 * np.log(det)
D = mean(lP1 - lP2)
print("N1/(6|L|) = %.4f (+- %.4f)" % (N1 / (2 * L3), det.std() / det.mean() / np.sqrt(NS)))
print("Theorem C(i): h(a)-h(X) = %.5f ; I + E log r = %.5f (+- %.5f) ; I = %.5f, E log r = %.5f"
      % (A, I + mean(lr), err(Is + lr), I, mean(lr)))
print("Claim 3(b):  R = %.5f ; 4I - D = %.5f (+- %.5f) ; D = %.5f ; mass of P2 = %.4f"
      % (R, 4 * I - D, err(4 * Is - lP1 + lP2), D, mean(np.exp(lP2 - lP1))))
