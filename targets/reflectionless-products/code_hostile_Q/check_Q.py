import numpy as np

rng = np.random.default_rng(7)
beta = 0.37

def k(z):
    z = np.asarray(z, float)
    out = np.zeros_like(z)
    nz = z != 0
    out[nz] = np.sign(z[nz]) * np.abs(z[nz]) ** (-beta)
    return out

def V(z):
    return -np.abs(z) ** (1 - beta) / (1 - beta)

# finite discrete measure with atoms inside and outside the window
P = np.concatenate([rng.uniform(-9, 9, 14), rng.uniform(0.3, 2.7, 7)])
Wt = rng.uniform(0.2, 2.0, P.size)
a, b = 0.0, 3.0
inO = (P > a) & (P <= b)

def tri(x, lo, hi, s):
    return np.clip(np.minimum((x - lo) / s, (hi - x) / s), 0, 1)

# g supported in [0.5, 2.5] subset of (a,b), Lipschitz, then made nu-mean-zero inside the window
def g0(x):
    return tri(x, 0.5, 1.6, 0.4) * (1 + 0.3 * np.sin(3 * x))
def g1(x):
    return tri(x, 1.4, 2.5, 0.3)
lam = np.sum(Wt * g0(P)) / np.sum(Wt * g1(P))
def g(x):
    return g0(x) - lam * g1(x)
assert abs(np.sum(Wt * g(P))) < 1e-12

# ell_nu from the definition of S1.2: B_nu(g,psi) + int k(g nu)(1-psi) dnu, psi = 1 near supp g
def psi(x):
    return tri(x, -0.5, 3.5, 0.7)  # =1 on [0.2,2.8] which contains a nbhd of supp g
T, S = np.meshgrid(P, P, indexing="ij")  # first index t, second tau
WW = np.outer(Wt, Wt)
H = 0.5 * (g(S) * psi(T) - psi(S) * g(T))
B = np.sum(k(T - S) * H * WW)
kgnu = np.array([np.sum(k(t - P) * g(P) * Wt) for t in P])
ell = B + np.sum(kgnu * (1 - psi(P)) * Wt)

# Gamma_Omega from eq:Gamma and eq:WOmega
def kappa(t, tau):
    return k(t - tau) - k(-tau) * (np.abs(tau) > 1)
const = np.sum(k(-P[inO]) * (np.abs(P[inO]) > 1) * Wt[inO])
def WO(t):
    return np.sum(kappa(t, P[~inO]) * Wt[~inO]) - const
PO, WtO = P[inO], Wt[inO]
TO, SO = np.meshgrid(PO, PO, indexing="ij")
def Gamma(gf):
    first = 0.5 * np.sum(k(TO - SO) * (gf(TO) - gf(SO)) * np.outer(WtO, WtO))
    second = np.sum(gf(PO) * np.array([WO(t) for t in PO]) * WtO)
    return first + second
print("Lemma Q.1: ell =", ell, " -Gamma =", -Gamma(g), " diff =", ell + Gamma(g))

# Lemma Q.2: first variation, with a non-mean-zero g supported inside, arbitrary c
c = -0.83
from scipy.integrate import quad
def U(s):
    return c * s - quad(lambda u: WO(u), a, s, limit=200)[0]
def J(eps, gf):
    X = PO + eps * gf(PO)
    pair = 0.5 * np.sum(V(X[:, None] - X[None, :]) * np.outer(WtO, WtO))
    return pair + np.sum(np.array([U(x) for x in X]) * WtO)
h = 1e-5
fd = (J(h, g0) - J(-h, g0)) / (2 * h)
print("Lemma Q.2: FD =", fd, " c*int g - Gamma(g) =", c * np.sum(g0(PO) * WtO) - Gamma(g0))

# endpoint test: g = 1 is not an admissible direction, but report Gamma(1) - c*nu(Omega) for this non-reflectionless nu
print("Gamma(1)/nu(Omega) =", Gamma(lambda x: np.ones_like(np.asarray(x, float))) / WtO.sum())

# Lemma Q.7: far field of a signed measure with M0 = 0, M1 != 0
q = np.array([-0.7, 0.2, 1.1]); m = np.array([1.0, -2.5, 1.5])
M0 = m.sum(); M1 = (m * q).sum()
print("M0 =", M0, "M1 =", M1)
for t in [1e2, 1e3, 1e4, -1e2, -1e3, -1e4]:
    F = np.sum(k(t - q) * m)
    print(t, abs(t) ** (beta + 1) * F, "pred", (beta * M1 if t > 0 else -(-1) ** 1 * beta * M1))
