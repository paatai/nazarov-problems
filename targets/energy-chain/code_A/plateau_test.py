"""Plateau obstruction test for the triple-class region computed by hj_forced.py (file hjf_101.npz).
Builds a configuration  ramp up -> long plateau at level L -> short descent -> zeros,
checks it satisfies u_0 <= G0(u_1) and u_j <= G(u_{j-1},u_{j+1}) (j>=1), then integrates the chain
(f == 1 and f == 0) and reports max_j,t u_j versus max G.
usage: python3 plateau_test.py hjf_101.npz L
"""
import numpy as np, sys
from chain import run

dat = np.load(sys.argv[1]); G = dat['G']; G0 = dat['G0']; h = float(dat['h']); n = G.shape[0]
L = float(sys.argv[2])


def Gi(b, d):
    x, y = b / h, d / h
    if x >= n - 1 or y >= n - 1: return 1.0
    i, k = int(x), int(y); s, r = x - i, y - k
    return (1-s)*(1-r)*G[i, k] + s*(1-r)*G[i+1, k] + (1-s)*r*G[i, k+1] + s*r*G[i+1, k+1]


def G0i(y):
    x = y / h
    if x >= n - 1: return 1.0
    i = int(x); s = x - i
    return (1-s)*G0[i] + s*G0[i+1]


def build(L, slope, plen, desc):
    ramp = list(np.arange(0.5, L, slope))
    u = ramp + [L] * plen + desc
    return np.array(u)


def check(u):
    worst = u[0] - G0i(u[1])
    for j in range(1, len(u) - 1):
        worst = max(worst, u[j] - Gi(u[j-1], u[j+1]))
    return worst


best = None
for slope in [0.3, 0.2, 0.15, 0.1, 0.07, 0.05]:
    for desc in ([0.6, 0.0], [0.8, 0.0], [1.0, 0.0], [1.0, 0.5, 0.0], [0.9, 0.3, 0.0]):
        u = build(L, slope, 120, desc)
        w = check(np.concatenate([u, [0.0, 0.0]]))
        if w <= 0:
            best = (slope, desc, u); break
    if best: break
if best is None:
    print("no admissible configuration found for L=%.2f" % L); sys.exit()
slope, desc, u = best
print("admissible configuration: ramp slope %.2f from 0.5, plateau L=%.2f (120 sites), descent %s; constraint slack %.4f"
      % (slope, L, desc, check(np.concatenate([u, [0.0, 0.0]]))))
print("max G=%.4f  max G0=%.4f" % (G.max(), G0.max()))
T = 60.0; dt = 0.01; ns = int(T / dt); N = len(u) + int(4 * L * T) + 100
u0 = np.zeros(N); u0[:len(u)] = u
for fval in [1.0, 0.0]:
    uu, sitemax, gmax = run(u0, np.full(ns, fval), dt, 10)
    m = sitemax.max(); jm = int(sitemax.argmax())
    print("f=%.0f: max_{j,t} u_j = %.4f at site %d (ratio to L: %.4f)" % (fval, m, jm, m / L))
