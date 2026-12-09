"""Hostile audit C: largest kappa with inf_{eta>0, 0<eps<=e^-1/2} rho0 < 1 (Theorem G / H), bisection. Output: kappa_max.txt"""
from mpmath import mp, mpf, log, findroot, e, sqrt
mp.dps = 30
S = lambda eps: 7 + 2 * log(2) + 12 * log(1 / eps) + 4 * log(1 / eps) ** 2
def best(k):
    # eta -> 0: rho0 -> 4 eps + k S(eps); minimise over eps in (0, e^-1/2]
    g = lambda eps: 4 - k * (12 + 8 * log(1 / eps)) / eps  # increasing in eps
    a, b = mpf('1e-15'), e ** mpf(-0.5)
    if g(b) <= 0:
        eps = b
    else:
        for _ in range(200):
            c = (a + b) / 2
            (a, b) = (c, b) if g(c) < 0 else (a, c)
        eps = (a + b) / 2
    return 4 * eps + k * S(eps), eps
lo, hi = mpf('0.001'), mpf('0.05')
for _ in range(80):
    mid = (lo + hi) / 2
    (lo, hi) = (mid, hi) if best(mid)[0] < 1 else (lo, mid)
r, eps = best(lo)
with open("kappa_max.txt", "w") as f:
    f.write("sup kappa with inf rho0 < 1: %.6f (eps* = %.5f, rho0 = %.6f)\n" % (lo, eps, r))
    f.write("rho0 at (1e-3, 0.0148, 0.0119) rounds to 4 decimals as %.4f\n" % (8 * (2 + sqrt(2)) * mpf('0.0148') + 4 * mpf('0.0119') + mpf('1e-3') * S(mpf('0.0119'))))
print(open("kappa_max.txt").read())
