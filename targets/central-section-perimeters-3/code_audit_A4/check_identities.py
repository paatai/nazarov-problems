# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, Sections 1-4: numerical test with own code. y = log rho is an arbitrary even polynomial (the identities need no convexity).
import numpy as np, sys
from numpy.polynomial import legendre as Lg
from coeffs import *
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; amp = float(sys.argv[2]) if len(sys.argv) > 2 else .35
rng = np.random.default_rng(seed)
D = np.array([2, 2, 4, 4, 6, 6]); V = rng.normal(size=(6, 3)); V /= np.linalg.norm(V, axis=1)[:, None]; cf = amp * rng.normal(size=6)
f0 = lambda x: ((x @ V.T) ** D @ cf)
def f1(x): t = x @ V.T; return (t ** (D - 1) * D * cf) @ V
def hess(x, a, b):   # second covariant derivative on the sphere
    t = x @ V.T; return ((t ** (D - 2) * D * (D - 1) * cf) * (a @ V.T) * (b @ V.T)).sum(-1) - (f1(x) * x).sum(-1) * (a * b).sum(-1)
def frame(x):
    a = np.where(np.abs(x[..., :1]) < .7, np.array([1., 0, 0]), np.array([0, 1., 0])); b = np.cross(x, a); b /= np.linalg.norm(b, axis=-1)[..., None]; return b, np.cross(x, b)
nz, nf = 56, 112
z, wz = np.polynomial.legendre.leggauss(nz); f = np.arange(nf) * 2 * np.pi / nf
Zg, Fg = np.meshgrid(z, f, indexing='ij'); Wq = np.repeat(wz[:, None], nf, 1).ravel() * 2 * np.pi / nf
sn = np.sqrt(1 - Zg ** 2); S = np.stack([sn * np.cos(Fg), sn * np.sin(Fg), Zg], -1).reshape(-1, 3)
y = f0(S); g = f1(S); v = g - (g * S).sum(1)[:, None] * S; X = (v ** 2).sum(1); e1 = v / np.sqrt(X)[:, None]; e2 = np.cross(S, e1)
Q11 = 1 + X - hess(S, e1, e1); Q22 = 1 - hess(S, e2, e2); Q12 = -hess(S, e1, e2); det = Q11 * Q22 - Q12 ** 2; rho = np.exp(y); w = rho - 1
print('seed', seed, ' rho in [%.3f, %.3f]' % (rho.min(), rho.max()), ' max X = %.3f' % X.max(), ' min Q11 %.2f, min det Q %.2f (no convexity needed)' % (Q11.min(), det.min()))
# k = R^{-1} w by zonal kernels
Lmax = 44
def zonal(x, mult):   # sum over even l of mult(l) * projection of w on degree l, at the points x
    t = np.clip(x @ S.T, -1, 1); P0 = np.ones_like(t); P1 = t.copy(); out = mult(0) * (P0 @ (Wq * w)) / (4 * np.pi)
    for l in range(2, Lmax + 1):
        P0, P1 = P1, ((2 * l - 1) * t * P1 - (l - 1) * P0) / l
        if l % 2 == 0: out = out + mult(l) * (2 * l + 1) / (4 * np.pi) * (P1 @ (Wq * w))
    return out
lamR = lambda l: 2 * np.pi * Lg.legval(0., [0] * l + [1])
kf = np.zeros(len(S)); dk = np.zeros(len(S))
for q in range(0, len(S), 1568):
    kf[q:q + 1568] = zonal(S[q:q + 1568], lambda l: 1 / lamR(l)); dk[q:q + 1568] = zonal(S[q:q + 1568], lambda l: -l * (l + 1) / lamR(l))
print('truncation error of w at 200 points: %.1e' % np.abs(zonal(S[:200], lambda l: 1.) - w[:200]).max())
# A_theta(phi)
N = 64; ps = np.arange(N) * np.pi / N; c, s = np.cos(ps), np.sin(ps)
xr, wr = np.polynomial.legendre.leggauss(48); r = (xr + 1) * np.pi / 4; wr = wr * np.pi / 4
def Afun(x, w0, dirs, fun):
    return sum((((fun(np.cos(r)[:, None] * x + sg * np.sin(r)[:, None] * d) - w0) / np.sin(r)) * wr).sum() for sg in (1, -1) for d in [dirs])
def Aall(x, a, b, fun):
    out = np.zeros((len(x), N)); w0 = fun(x)
    for j in range(N):
        d = c[j] * a + s[j] * b
        for sg in (1, -1):
            pts = np.cos(r)[None, :, None] * x[:, None, :] + sg * np.sin(r)[None, :, None] * d[:, None, :]; out[:, j] += (((fun(pts) - w0[:, None]) / np.sin(r)) * wr).sum(1)
    return out
wfun = lambda x: np.exp(f0(x)) - 1
A = np.concatenate([Aall(S[q:q + 392], e1[q:q + 392], e2[q:q + 392], wfun) for q in range(0, len(S), 392)])
# Lemma 1, pointwise in theta: int over the circle theta^perp of Z k = 2 pi-mean etc.
err = 0; big = 0
for t in rng.integers(0, len(S), 6):
    a, b = e1[t], e2[t]; al = np.arange(128) * 2 * np.pi / 128; u = np.cos(al)[:, None] * a + np.sin(al)[:, None] * b; ku = zonal(u, lambda l: 1 / lamR(l))
    co = rng.normal(size=(6, 2)); Zf = lambda p: sum(co[m, 0] * np.cos(2 * m * p) + co[m, 1] * np.sin(2 * m * p) for m in range(6))
    lhs = (Zf(al - np.pi / 2) * ku).sum() * 2 * np.pi / 128      # tau is at the angle al -+ pi/2 from e1 (Z has period pi)
    Zv = Zf(ps); rhs = Zv.mean() * w[t] + (A[t] * hat(Zv)).sum() / N
    err = max(err, abs(lhs - rhs)); big = max(big, abs(lhs))
print('Lemma 1 (pointwise, random Z with modes 0..10): max error %.1e, size %.2f' % (err, big))
# (1.2) pointwise: Laplacian of per_K by differences
def per(u):
    a, b = frame(u); tt = np.arange(160) * 2 * np.pi / 160; P = np.cos(tt)[:, None] * a + np.sin(tt)[:, None] * b; T = -np.sin(tt)[:, None] * a + np.cos(tt)[:, None] * b
    return (np.exp(f0(P)) * np.sqrt(1 + (f1(P) * T).sum(1) ** 2)).sum() * 2 * np.pi / 160
def lap(u, h=.02):
    a, b = frame(u); st = {-3: 1 / 90, -2: -3 / 20, -1: 1.5, 0: -49 / 18, 1: 1.5, 2: -3 / 20, 3: 1 / 90}
    return sum(cc * per(np.cos(j * h) * u + np.sin(j * h) * d) for j, cc in st.items() for d in (a, b)) / h ** 2
def local(P, T, u):
    yy = f0(P); gg = f1(P); vv = gg - (gg * P).sum(1)[:, None] * P; XX = (vv ** 2).sum(1); vt = (vv * T).sum(1); vn = (vv * u).sum(1); C = np.sqrt(1 + vt ** 2)
    Qab = lambda a, b: (a * b).sum(-1) + (vv * a).sum(-1) * (vv * b).sum(-1) - hess(P, a, b); un = np.broadcast_to(u, P.shape)
    Qtt, Qnn, Qtn = Qab(T, T), Qab(un, un), Qab(T, un); E1 = vv / np.sqrt(XX)[:, None]; E2 = np.cross(P, E1); s2 = (T * E2).sum(1)
    Qt2 = Qab(T, E2); return np.exp(yy) * (XX * s2 ** 2 / C + C ** -3 * (Qtt + 2 * XX * s2 * Qt2 - (Qtt * Qnn - Qtn ** 2)))
e12 = 0
for _ in range(5):
    u = rng.normal(size=3); u /= np.linalg.norm(u); a, b = frame(u); tt = np.arange(400) * 2 * np.pi / 400; P = np.cos(tt)[:, None] * a + np.sin(tt)[:, None] * b; T = -np.sin(tt)[:, None] * a + np.cos(tt)[:, None] * b
    L1, L2 = lap(u), local(P, T, u).sum() * 2 * np.pi / 400; e12 = max(e12, abs(L1 - L2) / (1 + abs(L1)))
print('(1.2) pointwise at 5 directions u: max relative error %.1e (finite differences)' % e12)
I = lambda q: (Wq * q).sum(); H = hat
def pair(Zc): return I(Zc.mean(1) * w) + I((A * H(Zc)).sum(1) / N)
Xc, Yc = X[:, None], y[:, None]; q11, q22, q12 = Q11[:, None], Q22[:, None], Q12[:, None]
for nm, hh, h1 in (('h=1', 1 + 0 * Yc, 0 * Yc), ('h=sin(2y)', np.sin(2 * Yc), 2 * np.cos(2 * Yc))):
    Zh = .5 * h1 * Xc ** 2 * s ** 2 * c ** 2 + 2 * hh * Xc * ((Xc + q22 - q11) * s ** 2 * c ** 2 + q12 * s * c * (c ** 2 - s ** 2)) - .5 * hh * Xc * c ** 2 * (1 + Xc * s ** 2 - s ** 2 * q11 - c ** 2 * q22 + 2 * s * c * q12)
    loc = w / 16 * (h1[:, 0] * X ** 2 + hh[:, 0] * X * (4 + 3 * X - 3 * Q11 - Q22)); non = (A * H(Zh)).sum(1) / N
    print('Lemma 2,', nm, ': %.2e' % (I(loc) + I(non)), ' (local part %.4f)' % I(loc))
P_, Py, PX = np.sin(y) / (1 + X), np.cos(y) / (1 + X), -np.sin(y) / (1 + X) ** 2
print('(3.1): %.2e  (size %.3f)' % (I(Py * X + P_ * (2 + X - Q11 - Q22) + 2 * PX * X * (1 + X - Q11)), I(abs(P_ * (2 + X - Q11 - Q22)))))
gg, gy, gX = np.cos(y) / (1 + X), -np.sin(y) / (1 + X), -np.cos(y) / (1 + X) ** 2
print('(3.2): %.12f = %.12f' % (I((gg + X * gX) * det), I(.5 * gg * (Q11 + Q22) + .5 * X * Q22 * (2 * gg + gy + 2 * (1 + X) * gX))))
pk = np.array([per(u) for u in S])
import os
cert = certificate(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../code_A4/certificate.txt'))
cq = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../code_A4/certificate_Q.txt')
for nm, M in [('certificate', cert), ('random 1', randmult(rng)), ('random 2', randmult(rng))] + ([('certificate_Q', certificate_w(cq))] if os.path.exists(cq) else []) + [('certificate_56c', certificate_y(os.path.join(os.path.dirname(cq), '../code_Q2/certificate_56c.txt')))]:
    lhs = 0
    for t in range(len(S)):
        zz, ll = zl(M, y[t], X[t], ps); E = (A[t] * H(zz)).sum(1) / N
        lhs += Wq[t] * ((1 + M.mu) * w[t] ** 2 + X[t] * (ll[0] + E[0] + (ll[1] + E[1]) * Q11[t] + (ll[2] + E[2]) * Q22[t] + E[3] * Q12[t] + (ll[3] + E[4]) * det[t]))
    rhs = I(pk * (kf - dk + M.mu * kf)) - (1 + M.mu) * I(w)
    print('Proposition 3,', nm, ': left %.10f right %.10f  difference %.1e' % (lhs, rhs, lhs - rhs))
