# Curated by Paata Ivanisvili
"""Lemma 9.1 end to end on random states (evidence only).  For random v >= 0 (light and heavy tails, plateaus, isolated huge values), random
windows and slopes xi = (1,...,1,-9,...,-9) we compute kappa J' from the definition of J and the equations, and compare it with
   91 Lam m kappa phi_{k1} + (1/2) sigma Lam kappa phi_{k1-1} + BB          (last line of Step 3; BB = boundary terms of (9.7)),
and J with Phi - (1/2) Lam kappa phi_{k1-1}  (9.6).  Weights are normalized by their maximum.  Printed: largest value of (left - right)/scale."""
import numpy as np
rng = np.random.default_rng(8)
S = lambda v: np.where(v <= 2, v, 2 + 2*np.log(np.maximum(v, 2)/2))
Sp = lambda v: np.where(v <= 2, 1.0, 2/np.maximum(v, 2))
q = lambda v: np.where(v <= 2, .5*v*v, 4*v - 6)
g = lambda v: np.where(v <= 2, 2/3*v**3 - 3*v*v + 7/3, -13/3)


def state(n, kap):
    kind = rng.integers(0, 6)
    if kind == 0:
        v = 1 + rng.normal(size=n)*10**rng.uniform(-3, 0)
    elif kind == 1:
        v = np.exp(rng.normal(size=n)*rng.uniform(.1, 3))
    elif kind == 2:
        v = np.full(n, 10**rng.uniform(-2, .6*np.log10(kap)))*(1 + 1e-3*rng.normal(size=n))
    elif kind == 3:
        v = rng.random(n)
        v[rng.random(n) < .1] = 10**rng.uniform(0, .6*np.log10(kap))
    elif kind == 4:
        v = np.exp(np.cumsum(rng.normal(size=n)*.3))
    else:
        v = np.where(rng.random(n) < .5, 0.0, 10**rng.uniform(-1, .55*np.log10(kap), n))
    return np.abs(v)


C6 = 200.0


def one(v, xi, kap, Lam, n):
    B = kap**.45
    nu = -1 if (xi[1:n+2] == 1).all() else 1
    y = (v**2 - xi)/kap
    lp = -np.concatenate([[0], np.cumsum(y[1:n+2])])
    phi = np.exp(lp - lp.max())
    m = v[1:n+2].max()
    big = m >= B
    sig = C6*Lam**nu + (182*Lam*m if big else 0)
    k = np.arange(1, n + 1)
    Pi = v[k]**2*v[k+1]
    dv = v[k-1]**2 - v[k]*v[k+1]
    br = 1 + Lam*(1 - S(v[k]))
    dJ = (phi[k]*(2*Pi - 2 - sig)*br).sum() - kap*Lam*(phi[k]*Sp(v[k])*dv).sum()
    H = lambda s: Lam*kap*(q(s) - 1.5) - 3*kap + g(s)
    BB = -kap*Lam*phi[1]*Sp(v[1])*v[0]**2 + kap*Lam*phi[n+1]*Sp(v[n+1])*v[n]**2 - phi[1]*H(v[1]) + phi[n+1]*H(v[n+1])
    J, Phi = (phi[k]*br).sum(), phi[k].sum()
    scale = (phi[k]*(2*Pi + 2 + sig)*np.abs(br)).sum() + kap*Lam*(phi[k]*Sp(v[k])*(v[k-1]**2 + v[k]*v[k+1])).sum()
    if not (scale > 0 and (phi[k]*np.abs(br)).sum() + Phi > 0):       # all v_k = 0 or underflow
        return -1e99, -1e99, -1e99, phi[0]
    r1 = (dJ - BB + sig*J - sig*Phi - (91*Lam*m*kap*phi[1] if big else 0))/scale        # Step 2:  sum phi F <= sigma Phi + ...
    r2 = (Phi - .5*Lam*kap*phi[0] - J)/((phi[k]*np.abs(br)).sum() + Phi)                 # (9.6)
    r3 = (dJ - ((91*Lam*m*kap*phi[1] if big else 0) + .5*sig*Lam*kap*phi[0] + BB))/scale  # Step 3
    return r1, r2, r3, phi[0]


print('Largest values of (left - right)/scale; all must be <= 0 (up to rounding). Step 2 / (9.6) / Step 3; smallest phi_{k1-1}/max phi')
for kap, Lam in ((1e4, 30.0), (1e6, 100.0), (1e6, 1000.0), (1e8, 2048.0), (1e10, 2048.0)):
    w = np.full(3, -1e99)
    for _ in range(30000):
        n = int(rng.integers(1, 60))
        Y = int(rng.integers(0, n + 2)) if rng.random() < .5 else n + 5
        xi = np.where(np.arange(n + 3) <= Y, 1.0, -9.0)
        w = np.maximum(w, one(state(n + 3, kap), xi, kap, Lam, n)[:3])
    print('short windows, kappa=%.0e Lambda=%6g: %.2e  %.2e  %.2e' % (kap, Lam, *w), flush=True)
for kap, Lam in ((1e4, 30.0), (1e4, 100.0), (3e4, 100.0)):          # windows much longer than kappa: the weights really vary
    w, p0 = np.full(3, -1e99), 1.0
    for _ in range(500):
        n = int(kap*rng.uniform(2, 12))
        base = rng.choice([0.0, .3, .7, .9, 1.0, 1.05, 1.3])
        v = base + np.abs(rng.normal(size=n + 3))*rng.choice([0, 1e-3, .1, .5])
        t = rng.integers(0, 4)
        if t:
            pos = rng.integers(0, n + 3, int(rng.choice([1, 5, 50])))
            v[pos] = 10**rng.uniform(0, .6*np.log10(kap), pos.size)
        Y = int(rng.integers(0, n + 2)) if rng.random() < .5 else n + 5
        xi = np.where(np.arange(n + 3) <= Y, 1.0, -9.0)
        r = one(v, xi, kap, Lam, n)
        w, p0 = np.maximum(w, r[:3]), min(p0, r[3])
    print('long windows,  kappa=%.0e Lambda=%6g: %.2e  %.2e  %.2e   smallest weight at the left end %.1e' % (kap, Lam, *w, p0), flush=True)
