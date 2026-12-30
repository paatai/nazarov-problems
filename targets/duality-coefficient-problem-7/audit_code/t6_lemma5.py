# Curated by Paata Ivanisvili
# Lemma 5 on a finite set Omega of n points. A general lattice norm with 2-concavity constant 1:
#   ||z||_Y^2 = min{ sum z_i^2/mu_i : mu>=0, sum_i w_i^2 mu_i <= 1 for all w in a finite set W }   (mu = 1/lambda', lambda' in the set L)
#   N(z)^2   = min{ sum z_i^2 lambda_i^theta mu_i^{-(1-theta)} : same constraints },  lambda in L fixed.
# Tested: ||z||_Y <= N(z) <= ||z||_Y^{1-theta} (sum z^2 lambda)^{theta/2}; p-convexity; triangle inequality; the convexity (v) with p-1, 1/p = 1-theta/2.
import sys, warnings
import numpy as np, cvxpy as cp
warnings.filterwarnings('ignore')
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def value(z, W, lam, th):
    c = z ** 2 * lam ** th; s = c.max()
    if s == 0: return 0.
    mu = cp.Variable(len(z), pos=True)
    p = cp.Problem(cp.Minimize(cp.sum(cp.multiply(c / s, cp.power(mu, -(1 - th))))), [W ** 2 @ mu <= 1]); p.solve(solver=cp.CLARABEL)
    return p.value * s
low = up = tri = pc = conv = 9; cnt = 0
for it in range(60):
    n = int(rng.integers(3, 6)); q = int(rng.integers(2, 5)); W = np.abs(rng.normal(size=(q, n))) * (rng.random((q, n)) < .8) + 1e-3
    th = float(rng.choice([.25, .5, .75])); p = 1 / (1 - th / 2)
    mu0 = rng.exponential(size=n) + 1e-2; mu0 /= (W ** 2 @ mu0).max(); lam = 1 / mu0          # lambda in L
    for rep in range(4):
        z = rng.normal(size=n) * np.exp(rng.normal(size=n)); w = rng.normal(size=n) * np.exp(rng.normal(size=n)) * rng.choice([.1, 1.])
        Y = lambda x: np.sqrt(value(x, W, np.ones(n), 0.)); N = lambda x: np.sqrt(value(x, W, lam, th))
        nz, nw, a, b = N(z), N(w), N(z + w), N(z - w); yz = Y(z)
        low = min(low, nz / yz - 1); up = min(up, yz ** (1 - th) * (z ** 2 @ lam) ** (th / 2) / nz - 1); tri = min(tri, (nz + nw) / a - 1)
        pc = min(pc, (nz ** p + nw ** p) ** (1 / p) / N((np.abs(z) ** p + np.abs(w) ** p) ** (1 / p)) - 1)
        conv = min(conv, ((a * a + b * b) / 2 - nz ** 2 - (p - 1) * nw ** 2) / (nz ** 2 + nw ** 2)); cnt += 1
print('cases', cnt, ' smallest relative margins (all should be >= 0 up to the accuracy of the solver):')
print('N/||.||_Y - 1:', low, '| upper bound/N - 1:', up, '| triangle:', tri, '| p-convexity:', pc, '| (v) with p-1:', conv)
