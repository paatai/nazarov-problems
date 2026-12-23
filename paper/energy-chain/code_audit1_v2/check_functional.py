# Curated by Paata Ivanisvili
"""Own test of the exact formula (7.7) with all boundary terms, and of the inequality (5.4)-(5.5) for L', on random states.  Evidence only."""
import numpy as np
rng = np.random.default_rng(3)
S = lambda v: np.where(v <= 2, v, 2 + 2*np.log(np.maximum(v, 1e-300)/2))
Sp = lambda v: np.where(v <= 2, 1.0, 2/np.maximum(v, 1e-300))
q = lambda v: np.where(v <= 2, v*v/2, 4*v - 6)
g = lambda v: np.where(v <= 2, 2*v**3/3 - 3*v*v + 7/3, -13/3)

worst = 0
for trial in range(4000):
    kap, Lam, sig = 10**rng.uniform(0, 2), 10**rng.uniform(0, 1.5), 10**rng.uniform(-1, 1)
    n = rng.integers(1, 12)                                      # sites k1..k2 are v[1..n]; v[0] = v_{k1-1}, v[n+1], v[n+2] to the right
    v = 10**rng.uniform(-1.5, 0.9, n + 3)
    xi = np.where(np.arange(n + 3) <= rng.integers(0, n + 3), 1.0, -9.0)
    y = (v*v - xi)/kap                                           # y[k] for k >= 1
    ph = np.empty(n + 2); ph[0] = 10**rng.uniform(-1, 1)
    for k in range(1, n + 2): ph[k] = ph[k - 1]*np.exp(-y[k])
    k = np.arange(1, n + 1)
    dv = v[k - 1]**2 - v[k]*v[k + 1]
    dph = ph[k]*(2*v[k]**2*v[k + 1] - 2 - sig)/kap
    lhs = kap*np.sum(dph*(1 + Lam*(1 - S(v[k]))) - ph[k]*Lam*Sp(v[k])*dv)
    a, b, e = v[k], v[k + 1], np.exp(-y[k + 1])
    F = Lam*((2*a*a*b - 2)*(1 - S(a)) + kap*(Sp(a)*a*b - e*Sp(b)*a*a) + kap*(q(a) - 1.5) - kap*e*(q(b) - 1.5)) + 2*a*a*b - 2 - 3*kap*(1 - e) + g(a) - e*g(b)
    H = lambda t: Lam*kap*(q(t) - 1.5) - 3*kap + g(t)
    J = np.sum(ph[k]*(1 + Lam*(1 - S(v[k]))))
    Bd = -kap*Lam*ph[1]*Sp(v[1])*v[0]**2 + kap*Lam*ph[n + 1]*Sp(v[n + 1])*v[n]**2 - ph[1]*H(v[1]) + ph[n + 1]*H(v[n + 1])
    rhs = np.sum(ph[k]*F) - sig*J + Bd
    scale = np.sum(np.abs(ph[k]*F)) + abs(sig*J) + abs(Bd) + abs(lhs)
    worst = max(worst, abs(lhs - rhs)/scale)
print(f"(7.7): largest relative residual in 4000 random states: {worst:.1e}")

# L' + lambda^3/2 >= -(C/w) lambda^3: the smallest C that works in random states (u bounded sequences, kernel exp(-|x|/w)/(2w))
for w in (20.0, 80.0, 320.0):
    need = 0
    for trial in range(300):
        lam = rng.uniform(.5, 2); m = int(14*w); x = np.arange(-m, m + 1)
        kind = trial % 3
        u = {0: rng.random(2*m + 1)*rng.uniform(0, 4), 1: np.full(2*m + 1, lam*rng.uniform(.5, 1.6)), 2: np.where(rng.random(2*m + 1) < .1, rng.uniform(0, 30), lam)}[kind]
        cdf = lambda t: np.where(t < 0, .5*np.exp(-np.abs(t)/w), 1 - .5*np.exp(-np.abs(t)/w))
        p = cdf(x + 1.0) - cdf(x*1.0); qq = np.exp(-np.abs(x + 1.0)/w)/(2*w); qm = np.exp(-np.abs(x*1.0)/w)/(2*w)
        um, up = np.roll(u, 1), np.roll(u, -1)
        Lp = np.sum(p*um**2*u) - 1.5*lam*np.sum(qq*u*u) - 9*lam**2*np.sum((qq - qm)*u) + 3*lam*np.sum(p*(um**2 - u*up))
        need = max(need, -(Lp + lam**3/2)*w/lam**3)
    print(f"w={w:5.0f}: smallest C with L' >= -lambda^3/2 (1 + C/w) in 300 random states: {need:.3f}")
