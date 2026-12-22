# Curated by Paata Ivanisvili
"""Which hypotheses are really used?  (evidence only)
Three modifications of the chain u_k' = u_{k-1}^2 - u_k u_{k+1} on a ring of N sites, all with data in [0,1]:
 (a) original chain;  (b) mirror image and time reversal: u_k' = u_{k-1} u_k - u_{k+1}^2 (energy conserved, entropy production of the
 wrong sign, positivity lost);  (c) u_k' = u_{k-1}^2 - a u_k u_{k+1}, a < 1 (renormalized dyadic model with ratio > 1: energy not conserved);
 (d) original chain with data of both signs.  Printed: max |u| up to the time given."""
import numpy as np
rng = np.random.default_rng(2)


def run(F, u, T, dt=0.002, cap=60.0):
    m, t = np.abs(u).max(), 0.0
    while t < T:
        k1 = F(u); k2 = F(u + .5*dt*k1); k3 = F(u + .5*dt*k2); k4 = F(u + dt*k3)
        u = u + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        t += dt
        m = max(m, np.abs(u).max())
        if not np.isfinite(m) or m > cap:
            return m, t
    return m, t


R = np.roll
orig = lambda u: R(u, 1)**2 - u*R(u, -1)
obu = lambda u: R(u, 1)*u - R(u, -1)**2
for N in (50, 200, 800):
    d = rng.random(N)
    print('N=%4d (a) original          max|u|=%8.3f  up to t=%.1f' % ((N,) + run(orig, d.copy(), 60)))
    print('N=%4d (b) reversed chain    max|u|=%8.3f  up to t=%.1f' % ((N,) + run(obu, d.copy(), 60)))
    print('N=%4d (c) a=0.95, data 1    max|u|=%8.3f  up to t=%.1f  (exact blow-up time 1/(1-a) = 20)' % ((N,) + run(lambda u: R(u, 1)**2 - .95*u*R(u, -1), np.ones(N), 60)))
    print('N=%4d (d) data of both signs max|u|=%8.3f  up to t=%.1f' % ((N,) + run(orig, 2*d - 1, 60)), flush=True)
