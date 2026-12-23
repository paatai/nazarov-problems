# Curated by Paata Ivanisvili
# Independent test of Theorem S on a finite glued model, everything computed from the definitions
# (kernel kappa from beta, gamma, delta; X = kappa/(zeta-zeta'); averages from the geometric sums), high precision.
import sys, itertools, random
import numpy as np
from mpmath import mp, mpf, mpc, expjpi, pi, sqrt, floor, exp, matrix
mp.dps = int(sys.argv[3]) if len(sys.argv) > 3 else 260
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
sizes = [int(s) for s in sys.argv[1].split(',')]
rng = np.random.default_rng(seed)

def sample(n):
    # density (2/pi) b^2/(1+b^2)^2: rejection from the Cauchy law (ratio 2 b^2/(1+b^2) <= 2)
    out = []
    while len(out) < n:
        c = np.tan(np.pi * (rng.random() - 0.5))
        if rng.random() < c * c / (1 + c * c):
            out.append(c)
    return np.array(out)

def quant(n):
    from scipy.optimize import brentq
    cdf = lambda b: 0.5 + (np.arctan(b) - b / (1 + b * b)) / np.pi
    return np.array([brentq(lambda b: cdf(b) - (k + 0.5) / n, -1e6, 1e6, xtol=1e-14) for k in range(n)])

mode = sys.argv[4] if len(sys.argv) > 4 else 'random'
D = []
for n in sizes:
    pts = quant(n) if (mode == 'quant' or n <= 4) else sample(n)
    D.append([mpf(float(x)) for x in pts])

J = len(D)
I = mpc(0, 1)
vbar = lambda b: ((b - I) / (b + I)) ** 2
Bf = [[a * vbar(a) for a in d] for d in D]
Gf = [[1 / a for a in d] for d in D]
c = 40
L = []
for j, d in enumerate(D):
    m = max(max(abs(a) for a in d), max(1 / abs(a) for a in d), 1 / min(abs(a - b) for a, b in itertools.combinations(d, 2)), mpf(1))
    L.append(max(m, L[-1]) if L else m)
w = [mpf(1)]
for d in D[:-1]:
    w.append(w[-1] / len(d))
N = [mpf(1)]
for j in range(J):
    need = c ** 2 * mpf(4) ** (j + 1) * L[j] ** 4 * N[-1] ** 2 / w[j]
    N.append(floor(need) + 1)
ell = [1 / x for x in N[1:]]
eta = [sqrt(ell[j] / w[j]) for j in range(J)]
print('sizes', sizes, 'mode', mode, 'log10 N_j', [float(mp.log10(x)) for x in N[1:]])

pts = list(itertools.product(*[range(len(d)) for d in D]))
P = len(pts)
theta = [sum(ell[k] * D[k][o[k]] for k in range(J)) for o in pts]
beta = [sum(eta[k] * Bf[k][o[k]] for k in range(J)) for o in pts]
gamma = [sum(eta[k] * Gf[k][o[k]] for k in range(J)) for o in pts]
delta = []
for o in pts:
    s = mpc(0); bk = mpc(0)
    for k in range(J):
        s -= eta[k] * bk * Gf[k][o[k]]
        bk += eta[k] * Bf[k][o[k]]
    delta.append(s)
zeta = [mp.expj(t) for t in theta]

Kmax = {}
X = np.zeros((P, P), complex)      # X[i', i] / P acts on L^2 of the uniform measure
KK = [[None] * P for _ in range(P)]
for i in range(P):
    for ip in range(P):
        if i == ip:
            KK[i][ip] = mpc(0); continue
        kap = beta[i] * (gamma[ip] - gamma[i]) + delta[ip] - delta[i]
        KK[i][ip] = kap / (zeta[i] - zeta[ip])
        X[ip, i] = complex(KK[i][ip]) / P
print('norm of X', np.linalg.norm(X, 2))
# comparison with sum of X_j (block operators)
def comm_rank():
    # exact rank of kappa from the factorisation: Gram determinants of (1,beta,beta gamma+delta) and (1,gamma,delta), normalised
    import mpmath
    def gram(fs):
        # orthogonalise with high precision
        basis = []
        res = []
        for f in fs:
            g = list(f)
            for b in basis:
                cc = sum(x * mp.conj(y) for x, y in zip(g, b)) / P
                g = [x - cc * y for x, y in zip(g, b)]
            nn = sqrt(sum(abs(x) ** 2 for x in g) / P)
            res.append(nn)
            basis.append([x / nn for x in g])
        return res
    one = [mpf(1)] * P
    r1 = gram([one, beta, [beta[i] * gamma[i] + delta[i] for i in range(P)]])
    r2 = gram([one, gamma, delta])
    return [mp.nstr(x, 4) for x in r1], [mp.nstr(x, 4) for x in r2]
print('independence of (1,beta,beta*gamma+delta) and (1,gamma,delta): distances', comm_rank())

def avg(Nval, sign):
    # (A_N^{sign}(X) f, g) for several f,g; returns matrix as complex array acting on L^2
    A = np.zeros((P, P), complex)
    for i in range(P):
        for ip in range(P):
            if i == ip: continue
            y = sign * (theta[i] - theta[ip])
            q = mp.expj(y)
            geo = (mp.expj(y * Nval) - 1) / (q - 1) / Nval
            A[ip, i] = complex(KK[i][ip] * geo) / P
    return A

z = np.array([complex(x) for x in zeta])
Uinv = np.diag(1 / z)
first = np.array([o[0] for o in pts])
tests = []
for t in range(4):
    if t == 0:
        f = np.ones(P, complex); g = np.ones(P, complex)
    else:
        a = rng.normal(size=len(D[0])) + 1j * rng.normal(size=len(D[0])); f = a[first]
        b = rng.normal(size=len(D[0])) + 1j * rng.normal(size=len(D[0])); g = b[first]
        f /= np.sqrt(np.mean(abs(f) ** 2)); g /= np.sqrt(np.mean(abs(g) ** 2))
    tests.append((f, g))
form = lambda A, f, g: np.vdot(g, A @ f) / P
j = J  # the last scale
print('limits: past -e^{-2} = %.6f at N_j, 0 at 4 N_j ; future 0' % (-np.exp(-2)))
for rho in [0.25, 0.5, 1, 2, 4, 8, 30]:
    Nv = floor(mpf(rho) * N[j])
    Ap = avg(Nv, +1); Am = avg(Nv, -1)
    pred = -(rho ** 2 * (4 - rho) * np.exp(-2 * rho)) / 3
    out = []
    for f, g in tests:
        base = form(Uinv, f, g)
        out.append((form(Ap, f, g) / base if abs(base) > .05 else np.nan, form(Am, f, g) / base if abs(base) > .05 else np.nan))
    print('rho=%5.2f' % rho, 'future ratios', ['%.4f%+.4fi' % (u[0].real, u[0].imag) for u in out], '| past ratios', ['%.4f%+.4fi' % (u[1].real, u[1].imag) for u in out], '| predicted past %.4f' % pred)
