# Curated by Paata Ivanisvili
# Check of the key device of Section 7: W even with vanishing moments of order <= 2J-1.
# For a standard Gaussian pair (u,u') with correlation rho, Psi = W(u/theta)/(theta*density(u)):
#   E[Psi Psi'] = theta^{-2} int int W(u/theta) W(u'/theta) p_rho(u,u')/(p(u)p(u')) du du'
# must be O(rho^{2J}) uniformly in theta (also when theta is not small), and E[Psi^2] ~ 1/theta.
import numpy as np
from numpy.polynomial import legendre

def make_W(J, n=4001):
    s = np.linspace(-1, 1, n); ds = s[1] - s[0]
    b = np.zeros(n); m = np.abs(s) < 1; b[m] = np.exp(-1 / (1 - s[m] ** 2))
    # w1 = b(s) * odd polynomial with int_0^1 w1 = 1, int u^i w1 = 0 for odd i <= 2J-1
    k = J + 1
    basis = np.array([b * s ** (2 * i + 1) for i in range(k)])
    A = np.zeros((k, k)); rhs = np.zeros(k)
    A[0] = [np.sum(f[s > 0]) * ds for f in basis]; rhs[0] = 1
    for i in range(J):
        A[i + 1] = [np.sum(f * s ** (2 * i + 1)) * ds for f in basis]
    w1 = np.linalg.solve(A, rhs) @ basis
    W = -np.cumsum(w1) * ds
    W -= W[-1]
    return s, ds, w1, W

for J in (1, 2, 3):
    s, ds, w1, W = make_W(J)
    mom = [np.sum(W * s ** i) * ds for i in range(2 * J + 2)]
    print("J=%d W(0)=%.4f moments of W:" % (J, W[len(W) // 2]), ["%.1e" % x for x in mom])
    ss, WW = s[::20], W[::20]; d = ss[1] - ss[0]
    for theta in (1.0, 0.1):
        row = []
        for rho in (0.8, 0.4, 0.2, 0.1):
            u = theta * ss[:, None]; v = theta * ss[None, :]
            q = 1 - rho ** 2
            ratio = np.exp(-(rho ** 2 * u ** 2 - 2 * rho * u * v + rho ** 2 * v ** 2) / (2 * q)) / np.sqrt(q)
            E = np.sum(WW[:, None] * WW[None, :] * ratio) * d * d
            row.append((rho, "%.1e" % E, "%.1e" % (E / rho ** (2 * J))))
        print("   theta=%.1f  (rho, E[Psi Psi'], ratio to rho^{2J}):" % theta, row)
