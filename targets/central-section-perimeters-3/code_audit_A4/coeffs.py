# Curated by Paata Ivanisvili
# Coefficients z, l of NOTE_A4.md, Section 4, typed from the note (not from the code of the author).
import numpy as np

class Mult:
    """mu, h(y), g_j(y) (j=1..J), F(y,X), e(y,X) with derivatives; polynomials in y and S = X/(1+X)"""
    def __init__(s, mu, h, g, F, e):
        s.mu, s.hc, s.gc, s.Fc, s.ec = mu, np.asarray(h, float), np.asarray(g, float), np.asarray(F, float), np.asarray(e, float)
    @staticmethod
    def p1(c, y):
        i = np.arange(len(c)); return (c * y ** i).sum(), (c[1:] * i[1:] * y ** (i[1:] - 1)).sum()
    def h(s, y): return s.p1(s.hc, y)
    def g(s, y): return [s.p1(s.gc[:, j], y) for j in range(s.gc.shape[1])]
    @staticmethod
    def p2(c, y, X):
        i, j = np.meshgrid(np.arange(c.shape[0]), np.arange(c.shape[1]), indexing='ij'); S = X / (1 + X); dS = 1 / (1 + X) ** 2
        yi = y ** i * 1.0; Sj = S ** j * 1.0
        yi1 = np.where(i > 0, i * np.where(i > 0, y, 1.0) ** np.maximum(i - 1, 0), 0.0); Sj1 = np.where(j > 0, j * S ** np.maximum(j - 1, 0), 0.0)
        return (c * yi * Sj).sum(), (c * yi1 * Sj).sum(), (c * yi * Sj1).sum() * dS
    def F(s, y, X): return s.p2(s.Fc, y, X)
    def e(s, y, X): return s.p2(s.ec, y, X)

class MultW:
    """the same with polynomials in w = rho-1 = e^y-1 and S (certificate_Q.txt); derivatives in y are rho d/dw"""
    def __init__(s, mu, h, g, F, e): s.M = Mult(mu, h, g, F, e); s.mu = mu
    def h(s, y): r = np.exp(y); a, b = s.M.h(r - 1); return a, r * b
    def g(s, y): r = np.exp(y); return [(a, r * b) for a, b in s.M.g(r - 1)]
    def F(s, y, X): r = np.exp(y); a, b, c = s.M.F(r - 1, X); return a, r * b, c
    def e(s, y, X): r = np.exp(y); a, b, c = s.M.e(r - 1, X); return a, r * b, c

def certificate_w(fn):
    L = open(fn).read().split('\n'); dh, gi, gj, pi, pj, ei, ej = [int(t) for t in L[1].split(':')[1].split()]; v = np.array([float(t) for t in L[2:] if t.strip() and t[0] != '#'])
    k = 1; out = []
    for sh in ((dh + 1,), (gi + 1, gj), (pi + 1, pj + 1), (ei + 1, ej + 1)): n = int(np.prod(sh)); out.append(v[k:k + n].reshape(sh)); k += n
    assert k == len(v); return MultW(v[0], *out)

def certificate_y(fn):
    """certificate_56c.txt: header line with the degrees, multipliers are polynomials in y = log rho"""
    L = [l for l in open(fn) if l[0] != '#']; DH, JM, DG, PY, PJ, EY, EJ = map(int, L[0].split()[1:]); v = np.array([float(x) for x in L[1:] if x.strip()]); k = 1; out = []
    for sh in ((DH + 1,), (DG + 1, JM), (PY + 1, PJ + 1), (EY + 1, EJ + 1)): n = int(np.prod(sh)); out.append(v[k:k + n].reshape(sh)); k += n
    assert k == len(v); return Mult(v[0], *out)

def certificate(fn):
    v = np.loadtxt(fn); assert len(v) == 41
    return Mult(v[0], v[1:5], v[5:17].reshape(3, 4), v[17:29].reshape(3, 4), v[29:41].reshape(3, 4))

def randmult(rng, a=1.0):
    return Mult(rng.normal(), a * rng.normal(size=4), a * rng.normal(size=(3, 4)), a * rng.normal(size=(3, 4)), a * rng.normal(size=(3, 4)))

def zl(M, y, X, psi):
    """returns (z0,z11,z22,z12,zd) on the grid psi and (l0,l11,l22,ld); m[.] is the mean over the grid (exact up to spectral error)"""
    c, s = np.cos(psi), np.sin(psi); rho = np.exp(y); w = rho - 1; C2 = 1 + X * c * c; C = np.sqrt(C2); xi2 = X * c * c; mu = M.mu; m = np.mean
    h, h1 = M.h(y); G = M.g(y); F, Fy, FX = M.F(y, X); e, ey, eX = M.e(y, X)
    gam = [c ** 2 * xi2 ** (j - 1) * ((2 * j + 1) / C2 ** j - 2 * j * xi2 / C2 ** (j + 1)) for j in range(1, len(G) + 1)]
    Sg = sum(g[0] * ga for g, ga in zip(G, gam))
    z0nh = -rho * s ** 2 / C + mu * rho * c ** 2 / (1 + C) + sum(g[1] * c ** 2 * xi2 ** j / C2 ** j for j, g in enumerate(G, 1)) + Sg * C2
    z0 = z0nh + .5 * h1 * X * s ** 2 * c ** 2 + 2 * h * X * s ** 2 * c ** 2 - .5 * h * c ** 2 * (1 + X * s ** 2)
    z11 = -1.5 * h * s ** 2 * c ** 2 - Sg * c ** 2
    z22 = -2 * rho * s ** 2 / C ** 3 + h * (2 * s ** 2 * c ** 2 + .5 * c ** 4) - Sg * s ** 2
    z12 = -2 * rho * s * c / C ** 3 + h * (2 * s * c * (c ** 2 - s ** 2) - c ** 3 * s) - 2 * Sg * c * s
    zd = -rho * c ** 2 * (1 + C + C2) / (C ** 3 * (1 + C))
    l0 = w * m(z0nh) + w / 16 * (h1 * X + h * (4 + 3 * X)) + .5 * rho * (2 * rho - 1) + .5 * rho * w + X * Fy + (2 + X) * F + 2 * (1 + X) * (F + X * FX)
    k1 = m(c ** 2 * (C + 2) / (C * (1 + C) ** 2))
    l11 = -.5 * rho * w * k1 - 3 / 16 * w * h - w * m(Sg * c ** 2) + .5 * e - 3 * F - 2 * X * FX
    l22 = (-.5 * rho * w * k1 + .5 * rho * (4 * rho - 3) * m(2 / (C * (1 + C))) - (1 + X) * rho * w * m(c ** 2 * (2 * C + 1) / (C ** 3 * (1 + C) ** 2))
           - 2 * rho * w * m(s ** 2 / C ** 3) - w * h / 16 - w * m(Sg * s ** 2) + .5 * e + .5 * X * (2 * e + ey) + (1 + X) * (e + X * eX) - F)
    ld = -2 * e - X * eX
    return np.array([z0, z11, z22, z12, zd]), np.array([l0, l11, l22, ld])

def hat(Z):
    """Z: (..., N) values at N equidistant points of a period pi; multiplies the mode 2m by m"""
    N = Z.shape[-1]; F = np.fft.rfft(Z, axis=-1); k = np.arange(F.shape[-1]).astype(float)
    if N % 2 == 0: k[-1] = 0
    return np.fft.irfft(F * k, N, axis=-1)
