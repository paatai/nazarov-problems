# Curated by Paata Ivanisvili
# Checks for blind_reconstruction_A3.md (SU(3), dimension 8).
# Part 1 (exact, sympy): the polynomial identities behind the boundary formulas.
# Part 2 (numerical): the formulas against a direct computation in R^8 for a non-smooth body: K = {l_min >= -1} (and a truncation), whose
#   sections and projections are integrated by Monte Carlo in R^7, and against the planar formulas for random polygons.
# Part 3: sharpness of the constant 4.
import math, functools
import numpy as np
import sympy as sp
print = functools.partial(print, flush=True)

x1, x2, n1, n2, p, q = sp.symbols('x1 x2 n1 n2 p q', real=True)
N = x1 ** 2 - 3 * x2 ** 2
div = lambda a, b: sp.expand(sp.diff(a, x1) + sp.diff(b, x2))
# p = l1-l2, q = l2-l3, x1 = (p+q)/sqrt2, x2 = (q-p)/sqrt6
sub = {x1: (p + q) / sp.sqrt(2), x2: (q - p) / sp.sqrt(6)}
D = p * q * (p + q)
assert sp.simplify((x1 * N / sp.sqrt(2)).subs(sub) - D) == 0 and sp.simplify((N / 2).subs(sub) - p * q) == 0
assert div(-x2 * N ** 2, x1 * N ** 2) == sp.expand(-16 * x1 * x2 * N)                     # int N^2 (x ^ nu) = -16 int x1 x2 N
assert div(N ** 2, 0 * N) == sp.expand(4 * x1 * N)                                          # int N^2 nu_1 = 4 int x1 N
assert div(N ** 2 * (7 * x1 ** 2 - 3 * x2 ** 2), N ** 2 * 6 * x1 * x2) == sp.expand(48 * x1 * N ** 2)
wedge = x1 * n2 - x2 * n1
assert sp.simplify(x1 ** 2 * (7 * n1 ** 2 + 3 * n2 ** 2) / n1 - 3 * wedge ** 2 / n1 - ((7 * x1 ** 2 - 3 * x2 ** 2) * n1 + 6 * x1 * x2 * n2)) == 0
# alternating sums at q and their second derivatives in eps: y = <q, w nu>, z = <q', w nu>; terms id, (12), (23) with signs +,-,-; the
# other three permutations give the same values (y -> -y and opposite sign)
T = [(1, (p + q) / sp.sqrt(2), (q - p) / sp.sqrt(6)), (-1, q / sp.sqrt(2), (2 * p + q) / sp.sqrt(6)), (-1, p / sp.sqrt(2), -(p + 2 * q) / sp.sqrt(6))]
assert sp.expand(2 * sum(e * y ** 4 for e, y, z in T) - p * q * (2 * p ** 2 + 3 * p * q + 2 * q ** 2)) == 0
assert sp.expand(2 * sum(e * (12 * y ** 2 * z ** 2 - 4 * y ** 4) for e, y, z in T) + 16 * p * q * (p + q) ** 2) == 0
assert sp.expand(sum(e * (z ** 2 - y ** 2) for e, y, z in T) + sp.Rational(2, 3) * (p ** 2 + 4 * p * q + q ** 2)) == 0
Psi = (2 * p ** 2 + 3 * p * q + 2 * q ** 2) / (p + q)
assert sp.simplify(Psi - ((7 * x1 ** 2 + 3 * x2 ** 2) / (2 * sp.sqrt(2) * x1)).subs(sub)) == 0
assert sp.simplify(sp.diff(x1 * N, x1) - (3 * x1 ** 2 - 3 * x2 ** 2)) == 0 and sp.expand((3 * x1 ** 2 - 3 * x2 ** 2).subs(sub) - (p ** 2 + 4 * p * q + q ** 2)) == 0
print('part 1: all polynomial identities hold')

# ---- planar quantities for a polygon {a l1 + b (-l3) <= 1 for all (a,b)} in the chamber, |angle| <= 30 degrees from the x1-axis
G, GW = np.polynomial.legendre.leggauss(6000)
PSI, WT = G * math.pi / 6, GW * math.pi / 6
CC, SS = np.cos(PSI), np.sin(PSI)
L1 = CC / math.sqrt(2) - SS / math.sqrt(6)          # l1, l3 of the unit vector (cos, sin)
L3 = -CC / math.sqrt(2) - SS / math.sqrt(6)
dL1 = -SS / math.sqrt(2) - CC / math.sqrt(6)
dL3 = SS / math.sqrt(2) - CC / math.sqrt(6)
K0 = 1.0                                            # vol_6(orbit) = k0 Delta^2; fixed by the unit ball below


def planar(rho, dr):
    """k0-free values of (P-A)(q), A(q), P(q), a_tt, a_te"""
    X1, X2 = rho * CC, rho * SS
    NN = X1 ** 2 - 3 * X2 ** 2
    wd = -rho * dr                                  # (x ^ nu) dl / dpsi
    nu1 = rho * CC + dr * SS                        # nu_1 dl / dpsi
    nu2 = rho * SS - dr * CC
    w0 = (WT * NN ** 2 * wd ** 2 / nu1).sum() / 32
    P = (WT * X1 ** 2 * NN ** 2 * (7 * nu1 ** 2 + 3 * nu2 ** 2) / nu1).sum() / 96
    A = (WT * CC * (CC ** 2 - 3 * SS ** 2) ** 2 * rho ** 7 / 7).sum() / 2
    att = -2 * (WT * CC * (CC ** 2 - 3 * SS ** 2) * rho ** 5 / 5).sum()
    ate = -4 * (WT * CC * SS * (CC ** 2 - 3 * SS ** 2) * rho ** 6 / 6).sum()
    return w0, A, P, att, ate


kap7 = 16 * math.pi ** 3 / 105
w0, A, P, att, ate = planar(np.ones_like(PSI), np.zeros_like(PSI))
K0 = kap7 / A
print('unit ball: P/kappa_7 = %.12f, a_tt/kappa_7 = %.12f (should be 1, -7)' % (P * K0 / kap7, att * K0 / kap7))


def polygon(forms):
    F = np.array(forms, float)
    v = F[:, 0][:, None] * L1 - F[:, 1][:, None] * L3
    i, g = v.argmax(0), v.max(0)
    return 1 / g, -(F[i, 0] * dL1 - F[i, 1] * dL3) / g ** 2


rng = np.random.default_rng(3)
worst, top = 0, 0
for _ in range(3000):
    k = rng.integers(1, 7)
    t, r = rng.uniform(0, 1, k), np.exp(rng.normal(0, 0.4, k))
    w0, A, P, att, ate = planar(*polygon([(a * b, (1 - a) * b) for a, b in zip(t, r)]))
    worst = max(worst, abs(P - A - w0) / P)
    top = max(top, ate ** 2 / abs(att) / w0)
print('random polygons: max |P - A - boundary formula|/P = %.1e; max of a_te^2/(|a_tt| (P-A)(q)) = %.4f' % (worst, top))

# ---- sharpness of 4: rho = 1 + delta phi, phi' = cos(psi) chi(psi), chi = 0 near the walls
for eta in (0.1, 0.03, 0.01):
    u = np.clip((math.pi / 6 - np.abs(PSI)) / eta, 0, 1)
    chi = u * u * (3 - 2 * u)
    phip = CC * chi
    phi = np.concatenate([[0], np.cumsum((phip[1:] + phip[:-1]) / 2 * np.diff(PSI))])
    dl = 1e-4
    w0, A, P, att, ate = planar(1 + dl * phi, dl * phip)
    print('near the ball, cut-off width %.2f: a_te^2/(|a_tt| (P-A)(q)) = %.5f' % (eta, ate ** 2 / abs(att) / w0))

# ---- direct Monte Carlo in R^8 for K = {l_min >= -1, l_max <= c}
def basis():
    B = [np.diag([1, 0, -1]) / math.sqrt(2) + 0j, np.diag([-1, 2, -1]) / math.sqrt(6) + 0j]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for z in (1, 1j):
            M = np.zeros((3, 3), complex)
            M[i, j], M[j, i] = z, np.conj(z)
            B.append(M / math.sqrt(2))
    return np.array(B)


BB = basis()


def eig(X):
    """eigenvalues of the traceless Hermitian matrices with coordinates X (columns)"""
    d1, d2, d3 = X[0] / math.sqrt(2) - X[1] / math.sqrt(6), 2 * X[1] / math.sqrt(6), -X[0] / math.sqrt(2) - X[1] / math.sqrt(6)
    a = (X[2] + 1j * X[3]) / math.sqrt(2); b = (X[4] + 1j * X[5]) / math.sqrt(2); c = (X[6] + 1j * X[7]) / math.sqrt(2)
    n = (X ** 2).sum(0)
    det = d1 * d2 * d3 + 2 * (a * c * b.conj()).real - d1 * abs(c) ** 2 - d2 * abs(b) ** 2 - d3 * abs(a) ** 2
    r = np.sqrt(n / 6) + 1e-30
    ph = np.arccos(np.clip(det / 2 / r ** 3, -1, 1)) / 3
    return 2 * r * np.cos(ph), 2 * r * np.cos(ph + 2 * math.pi / 3)


def radial(c, eps, t, W):
    """section by u_eps^perp + t u_eps: radii from the point t u_eps in the directions W (7 coordinates)"""
    u = np.zeros(8); u[0], u[1] = math.cos(eps), math.sin(eps)
    up = np.zeros(8); up[0], up[1] = -math.sin(eps), math.cos(eps)
    V = up[:, None] * W[0] + np.concatenate([np.zeros((2, W.shape[1])), W[1:]])
    lo, hi = np.zeros(W.shape[1]), np.full(W.shape[1], 4.0)
    for _ in range(34):
        m = (lo + hi) / 2
        l1, l3 = eig(t * u[:, None] + m * V)
        ins = (l3 > -1) & (l1 < c)
        lo, hi = np.where(ins, m, lo), np.where(ins, hi, m)
    return (lo + hi) / 2


M = 60000
W = rng.normal(size=(7, M // 2)); W /= np.sqrt((W ** 2).sum(0))
# add the images under the exchange of the 1st and 3rd coordinate axis (x12, x13, x23) -> (conj x23, conj x13, conj x12), which maps
# q to -q: then the odd terms in t cancel for eps = 0, and the noise in a_te is small
W = np.concatenate([W, np.array([W[0], W[5], -W[6], W[3], -W[4], W[1], -W[2]])], axis=1)
for c in (2.0, 1.5):
    forms = [(0, 1), (1 / c, 0)]
    w0, A, P, att, ate = [K0 * v for v in planar(*polygon(forms))]
    r0 = radial(c, 0, 0, W)
    sec = lambda e, t: kap7 * (radial(c, e, t, W) ** 7).mean()
    h = 0.04
    A_mc = sec(0, 0)
    tt = (sec(0, h) + sec(0, -h) - 2 * A_mc) / h ** 2
    te = (sec(h, h) - sec(h, -h)) / (2 * h * h)
    print('K = {l_min >= -1, l_max <= %.1f}: A(q) formula %.4f, Monte Carlo %.4f; a_tt formula %.3f, MC %.3f; a_te formula %.3f, MC %.3f; ratio %.4f'
          % (c, A, A_mc, att, tt, ate, te, ate ** 2 / abs(att) / w0))
    # projection along q: maximal radius over the height t for each direction
    best = r0.copy()
    for t in np.linspace(-0.9, 0.9, 37):
        l1, l3 = eig(t * np.eye(8)[0][:, None] + 0 * W[:1])
        if l3.min() > -1 and l1.max() < c:
            best = np.maximum(best, radial(c, 0, t, W[:, :]))
    print('     P(q) formula %.4f, Monte Carlo (grid in t, slightly too small) %.4f' % (P, kap7 * (best ** 7).mean()))

