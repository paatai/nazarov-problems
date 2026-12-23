# Curated by Paata Ivanisvili
"""Tests for the optional section (optional.diff): the identity for Psi_{i,j}', the contraction identity, and the bounds along solutions.  Evidence only."""
from sympy import symbols, expand, Rational as R
import numpy as np
x, a, b, z, w, p, q = symbols('x a b z w p q')
# window i..j with j = i (a = b), and with j = i + 1 (a, b), and with one interior site p
en = lambda l, r, first, last: 2*l**2*first - 2*last**2*r
mu = lambda s, t: s**2/2 + s*t
rhs = lambda A, B, prod: x**2*(2*A - 1) - A**2/2 + z*(B - 2*B**2 + w/2) - prod/2
one = en(x, z, a, a) - (mu(x, a) - mu(a, z) + (x - a)**2/2) - (a**2 - z*w)/2
two = en(x, z, a, b) - (mu(x, a) - mu(b, z) + ((x - a)**2 + (a - b)**2)/2) - (b**2 - z*w)/2
thr = en(x, z, a, b) - (mu(x, a) - mu(b, z) + ((x - a)**2 + (a - p)**2 + (p - b)**2)/2) - (b**2 - z*w)/2
print("Psi' identity (1, 2, 3 sites):", expand(one - rhs(a, a, 0)), expand(two - rhs(a, b, (a - b)**2)), expand(thr - rhs(a, b, (a - p)**2 + (p - b)**2)))

rng = np.random.default_rng(5)
def F(u, f):
    d = np.empty_like(u); d[1:] = u[:-1]**2; d[0] = f; d[:-1] -= u[:-1]*u[1:]; d[-1] -= u[-1]**2
    return d
def step(u, f, dt):
    k1 = F(u, f); k2 = F(u + dt/2*k1, f); k3 = F(u + dt/2*k2, f); k4 = F(u + dt*k3, f)
    return u + dt/6*(k1 + 2*k2 + 2*k3 + k4)
# contraction identity on random finite states (sites beyond the end are 0 for both)
worst = 0
for _ in range(2000):
    n = 12; u, v = rng.random(n)*2, rng.random(n)*2; u[-1] = v[-1] = 0; f, g = rng.random(2)
    du, dv = np.zeros(n), np.zeros(n)
    for s, d, ff in ((u, du, f), (v, dv, g)):
        d[1:] = s[:-1]**2; d[0] = ff; d[:-1] -= s[:-1]*s[1:]
    k = np.arange(n - 1); wt = 2.0**-k                          # the last equation is dropped: Z_{n-2} = 0 there
    lhs = np.sum(wt*2*(u - v)[k]*(du - dv)[k]); r = 2*(f - g)*(u[0] - v[0]) - np.sum(wt*(u + v)[k + 1]*(u - v)[k]**2)
    worst = max(worst, abs(lhs - r))
print(f"contraction identity: largest residual {worst:.1e}")
dt, n = 0.01, 400
for name, data, forc in (("f=1, zero data", np.zeros(n), lambda t: 1.0), ("random switching, random 0/1 data", (rng.random(n) < .5)*1.0, lambda t: float(np.sin(3*t) + np.sin(5.1*t) > 0))):
    u, v, mx, D, ok, mono = data.copy(), rng.random(n), 0.0, [], True, True
    wt = 2.0**-np.arange(n)
    for i in range(int(120/dt)):
        t = i*dt; phi = u*u - u
        c = np.concatenate([[0], np.cumsum(phi)]); Psi = np.max(c[1:-1] - np.minimum.accumulate(c[:-2]) - u[1:]/2)
        mx = max(mx, Psi - 2*t); ok &= u.max() <= .75 + np.sqrt(9/16 + 2*t) + 1e-12
        D.append(np.sum(wt*(u - v)**2)); u, v = step(u, forc(t), dt), step(v, forc(t), dt)
    print(f"{name}: max(Psi(t) - 2t) = {mx:.3f} (<= 0), bound of Proposition 11.2 holds: {ok}, weighted distance nonincreasing: {bool(np.all(np.diff(D) <= 1e-13))}")
u, c = rng.random(n), 0.6; m = 0
for i in range(int(60/dt)):
    t = i*dt; k = np.arange(60); m = max(m, np.max(np.abs(u[:60] - c)/(2.0**((k + 1)/2)*np.exp(-c*t/2)))); u = step(u, c*c, dt)
print(f"constant forcing c = 0.6: largest |u_k - c| / (2^((k+1)/2) e^(-ct/2)) for k < 60, t < 60: {m:.3f} (<= 1)")
