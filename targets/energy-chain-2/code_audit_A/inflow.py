# Curated by Paata Ivanisvili
"""Lemma I of audit_hostile_A.md (energy inflow): with
      B(u) = (1/2) sum_{k>=0} (-1/2)^k u_k + sum_{k>=0} 2^{-k} (u_k - 1)^2
every solution with u >= 0, 0 <= f <= 1 satisfies  dB/dt <= 1 - f u_0.
(1) exact: the decomposition L = R + (1-f)(3/2 - 3u_0), L := f u_0 - 1 + dB/dt, for data equal to 1 from some site on;
(2) random states: largest value of L;  (3) along solutions with bad forcings: B + int (f u_0 - 1) must not increase."""
import numpy as np
import sympy as sp

# (1)
n = 6
f = sp.symbols('f')
u = list(sp.symbols('u0:%d' % n)) + [sp.Integer(1)]*3
rho = -sp.Rational(1, 2)
rhs = [(f if k == 0 else u[k-1]**2) - u[k]*u[k+1] for k in range(n + 1)]      # u_k' for k <= n; u_k' = 0 for k > n
B1 = sp.Rational(1, 2)*sum(rho**k*rhs[k] for k in range(n + 1))
B2 = sum(sp.Rational(1, 2)**k*2*(u[k] - 1)*rhs[k] for k in range(n + 1))
L = f*u[0] - 1 + B1 + B2
w = [x - 1 for x in u]
R = sp.Rational(1, 2)*sum(rho**k*(rho*w[k]**2 - w[k]*w[k+1]) for k in range(n + 1)) - sum(sp.Rational(1, 2)**k*(1 + u[k+1])*w[k]**2 for k in range(n + 1))
print('(1) L - [R + (1-f)(3/2-3u_0)] =', sp.expand(L - (R + (1 - f)*(sp.Rational(3, 2) - 3*u[0]))))

# (2)
rng = np.random.default_rng(1)
m = 40
k = np.arange(m)
worst = -9.0
for _ in range(200):
    v = np.abs(rng.choice([0, .3, 1, 1, 1, 2])*np.ones((20000, m)) + rng.normal(size=(20000, m))*10**rng.uniform(-4, 1, (20000, 1)))
    v[:, -1] = 1
    v[:, -2] = 1
    ff = rng.choice([0, 1, .5, rng.random()], 20000)
    d = np.concatenate([ff[:, None], v[:, :-1]**2], 1) - v*np.concatenate([v[:, 1:], np.ones((20000, 1))], 1)
    LL = ff*v[:, 0] - 1 + .5*((-.5)**k*d).sum(1) + (.5**k*2*(v - 1)*d).sum(1)
    worst = max(worst, LL.max())
print('(2) largest L on 4*10^6 random states: %.2e' % worst)

# (3)
N, dt = 500, .01
sw = rng.random(100000) < .6
rules = {'f=1': lambda t, u: 1.0, 'square 1': lambda t, u: float(t % 1 < .5), 'square 5': lambda t, u: float(t % 5 < 4), 'random': lambda t, u: float(sw[int(t/.7)]),
         'u0<u1': lambda t, u: float(u[0] < u[1]), 'u1<1': lambda t, u: float(u[1] < 1), 'u0>u1': lambda t, u: float(u[0] > u[1])}
F = lambda u, f: np.concatenate([[f - u[0]*u[1]], u[:-2]**2 - u[1:-1]*u[2:], [u[-2]**2 - u[-1]**2]])
kk = np.arange(60)
for name, rule in rules.items():
    u = rng.random(N)*(rng.random(N) < .7)
    Bf = lambda u: .5*((-.5)**kk*u[:60]).sum() + (.5**kk*(u[:60] - 1)**2).sum()
    acc, inc, best, B0 = 0.0, -9.0, 0.0, Bf(u)
    prev, lowest = B0, 0.0
    for s in range(int(100/dt)):
        ff = rule(s*dt + 1e-9, u)
        k1 = F(u, ff); k2 = F(u + .5*dt*k1, ff); k3 = F(u + .5*dt*k2, ff); k4 = F(u + dt*k3, ff)
        un = u + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        acc += dt*(ff*(u[0] + un[0])/2 - 1)
        cur = Bf(un) + acc
        inc = max(inc, (cur - prev)/dt)
        best = max(best, acc - lowest)
        lowest = min(lowest, acc)
        prev, u = cur, un
    print('(3) %-9s max rate of B + int(f u_0 - 1): %.2e,  largest int_s^t (f u_0 - 1): %.3f' % (name, inc, best))
