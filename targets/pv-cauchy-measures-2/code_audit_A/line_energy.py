# Curated by Paata Ivanisvili
"""Hostile audit A, N054, second target: the two sides of the final inequality of Section 6.5 on the model case of a flat measure (evidence only).

mu = (A/2)*length on [0,1] (so mu(B(x,r)) = A*r inside), Phi(t) a delta-Lipschitz function with small values.  Then
    3*int |T mu|^2 dmu = iiint S dmu^3,
and the lower bound of Lemma 6.1 says: >= c_5*A^2*mu, with c_5 independent of delta and of the size of Phi.
The formula of Tolsa and Verdera for the principal value predicts the limit pi^2/4*A^2*mu when Phi -> 0.
The middle part of the segment shows that the lower bound is not a pointwise statement: T mu is small there.
"""
import numpy as np


def step(t):
    u = np.clip(t - 1.0, 0.0, 1.0)
    a = np.where(u > 0, np.exp(-1.0 / np.maximum(u, 1e-300)), 0.0)
    b = np.where(u < 1, np.exp(-1.0 / np.maximum(1 - u, 1e-300)), 0.0)
    return a / (a + b)


def T_of_mu(x, phi, A, n):
    """int k(x,y) dmu(y); exact logarithms for the part |x-y| > 3 Phi(x), midpoint rule for the rest"""
    out = np.zeros(len(x))
    for i, t in enumerate(x):
        R = 3 * phi(np.array([t]))[0]
        lo, hi = max(0, t - R), min(1, t + R)
        far = np.log(max(t, R) / R) - np.log(max(1 - t, R) / R)
        y = lo + (hi - lo) * (np.arange(n) + .5) / n
        d = t - y
        near = np.sum(step(np.abs(d) / (0.5 * (phi(np.array([t]))[0] + phi(y)))) / d) * (hi - lo) / n
        out[i] = A / 2 * (far + near)
    return out


A = 100.0
for delta in (0.01, 0.001):
    for size in (1e-2, 1e-3, 1e-4):
        for name, phi in (('constant', lambda t, s=size: np.full(len(t), s)),
                          ('zigzag', lambda t, s=size, d=delta: s * (1 + 0.5 * np.abs(((t * d / s) % 2) - 1)))):
            # graded nodes near the two ends
            u = (np.arange(4000) + .5) / 4000
            v = u ** 4 / (u ** 4 + (1 - u) ** 4)
            w = 4 * u ** 3 * (1 - u) ** 3 / (u ** 4 + (1 - u) ** 4) ** 2 / 4000
            Tm = T_of_mu(v, phi, A, 2000)
            E = 3 * np.sum(Tm ** 2 * w) * A / 2
            mid = np.max(np.abs(Tm[np.abs(v - .5) < .05])) / A
            print(f'delta={delta} Phi~{size:g} {name:8s}: iiint S / (A^2 mu) = {E / (A ** 2 * A / 2):.4f}   sup |T mu|/A near the middle = {mid:.4f}', flush=True)
print('pi^2/4 =', np.pi ** 2 / 4)
