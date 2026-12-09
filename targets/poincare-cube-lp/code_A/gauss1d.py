"""1D Gaussian problem: inf over phi of  int|phi'|^p dgamma / (int|phi|^p dgamma - |int phi dgamma|^p).
phi piecewise linear on a graded grid in [-L, L], constant outside.  Evidence only (discretization error).
By the CLT this is an upper bound for kappa_p^p on the cube (kappa_p <= kappa_p^G)."""
import numpy as np
from scipy.optimize import minimize
from scipy.special import ndtr
from numpy.polynomial.legendre import leggauss


class Gauss1D:
    def __init__(self, M=600, L=7.0, a=0.15, nq=6):
        u = np.linspace(-1, 1, M + 1)
        z = L * np.sinh(u * np.arcsinh(L / a)) / np.sinh(np.arcsinh(L / a)) if a else L * u
        self.z = z
        self.h = np.diff(z)
        self.w = ndtr(z[1:]) - ndtr(z[:-1])                     # gamma(cell)
        xq, wq = leggauss(nq)
        t = (xq + 1) / 2
        self.t = t
        zq = z[:-1, None] + self.h[:, None] * t[None, :]
        self.W = (wq[None, :] / 2) * self.h[:, None] * np.exp(-zq ** 2 / 2) / np.sqrt(2 * np.pi)
        self.tail = ndtr(-L)

    def value_grad(self, phi, p, want_grad=True):
        s = np.diff(phi) / self.h
        N = np.sum(self.w * np.abs(s) ** p)
        t = self.t
        phq = phi[:-1, None] * (1 - t)[None, :] + phi[1:, None] * t[None, :]
        D1 = np.sum(self.W * np.abs(phq) ** p) + self.tail * (abs(phi[0]) ** p + abs(phi[-1]) ** p)
        m = np.sum(self.W * phq) + self.tail * (phi[0] + phi[-1])
        D = D1 - abs(m) ** p
        R = N / D
        if not want_grad:
            return R
        gs = self.w * p * np.abs(s) ** (p - 1) * np.sign(s) / self.h
        dN = np.zeros_like(phi); dN[1:] += gs; dN[:-1] -= gs
        A = self.W * p * np.abs(phq) ** (p - 1) * np.sign(phq) - p * abs(m) ** (p - 1) * np.sign(m) * self.W
        dD = np.zeros_like(phi)
        dD[:-1] += np.sum(A * (1 - t)[None, :], axis=1)
        dD[1:] += np.sum(A * t[None, :], axis=1)
        dD[0] += self.tail * (p * abs(phi[0]) ** (p - 1) * np.sign(phi[0]) - p * abs(m) ** (p - 1) * np.sign(m))
        dD[-1] += self.tail * (p * abs(phi[-1]) ** (p - 1) * np.sign(phi[-1]) - p * abs(m) ** (p - 1) * np.sign(m))
        return R, (dN - R * dD) / D


def solve(G, p, starts):
    best = (np.inf, None)
    for f0 in starts:
        def fun(x):
            R, g = G.value_grad(x, p)
            nr = x @ x / len(x)
            return R + 1e-3 * (nr - 1) ** 2, g + 4e-3 * (nr - 1) * x / len(x)
        res = minimize(fun, f0 / np.sqrt(f0 @ f0 / len(f0)), jac=True, method='L-BFGS-B',
                       options={'maxiter': 20000, 'gtol': 1e-13, 'ftol': 1e-16, 'maxcor': 30})
        R = G.value_grad(res.x, p, False)
        if R < best[0]:
            best = (R, res.x)
    return best


if __name__ == '__main__':
    import sys, json
    G = Gauss1D(M=int(sys.argv[1]) if len(sys.argv) > 1 else 600)
    z = G.z
    ps = [float(a) for a in sys.argv[2].split(',')] if len(sys.argv) > 2 else \
        [1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.15, 1.2, 1.3, 1.5, 1.7, 1.9, 1.95, 1.99]
    cube = []
    try:   # transplanted asymmetric cube optimizers (symmetric f on n=2000, as functions of (n-2k)/sqrt(n))
        for key, d in json.load(open('testfun_asym_n2000.json')).items():
            F = np.array(d['F']); n = len(F) - 1; zc = (n - 2 * np.arange(n + 1)) / np.sqrt(n)
            cube.append(np.interp(z, zc[::-1], F[::-1]))
    except Exception:
        pass
    for p in ps:
        starts = [np.clip(z / e, -1, 1) for e in (0.03, 0.1, 0.3)] + [z.copy(), np.tanh(z / 0.2), np.sign(z) * np.abs(z) ** 0.6] \
            + [np.clip((z - s) / e, -1, 1) for e in (0.1, 0.3) for s in (0.1, 0.3)] + cube[:3]
        R, phi = solve(G, p, starts)
        # value of the linear function for comparison: 1/E|G|^p
        from scipy.special import gamma
        lin = 1 / (2 ** (p / 2) * gamma((p + 1) / 2) / np.sqrt(np.pi))
        print(f'p={p}: Gaussian min R ~ {R:.6f}  kappa^G ~ {R**(1/p):.6f}   linear f: R={lin:.6f}', flush=True)
