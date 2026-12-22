# Curated by Paata Ivanisvili
"""Test of Lemma 6.1 (own code, from the definition (6.2) in the numerically stable form I, II).  Evidence only.
For several kappa, Lambda: the largest value of F_1*Lambda for b < B, of F_{-9}/Lambda for b < B, and of F_xi/(Lambda K b) for b >= B."""
import numpy as np
rng = np.random.default_rng(7)

S = lambda v: np.where(v <= 2, v, 2 + 2*np.log(np.maximum(v, 1e-300)/2))
Sp = lambda v: np.where(v <= 2, 1.0, 2/np.maximum(v, 1e-300))
q = lambda v: np.where(v <= 2, v*v/2, 4*v - 6)
g = lambda v: np.where(v <= 2, 2*v**3/3 - 3*v*v + 7/3, -13/3)


def D(a, b):  # the exact formulas of Section 6.2, re-derived; no cancellation
    r = np.where((a <= 2) & (b <= 2), -(a - b)**2/2, 0.0)
    r = np.where((a > 2) & (b > 2), -2*(a - b)**2/np.maximum(b, 1e-300), r)
    r = np.where((a > 2) & (b <= 2), -(a - 2)**2 - (2 - b)**2/2, r)
    x, z = 2 - a, b - 2
    return np.where((a <= 2) & (b > 2), (x*z*(x - 4) - 2*z*z)/(z + 2) - x*z - x*x/2, r)


def F(a, b, xi, kap, Lam):
    yy = (b*b - xi)/kap
    e, K = np.exp(-yy), -kap*np.expm1(-yy)
    E = Sp(a)*a*b + q(a) - 1.5
    I = (2*a*a*b - 2)*(1 - S(a)) + K*E + kap*e*D(a, b)
    II = 2*a*a*b - 2 - 3*K + g(a) - e*g(b)
    return Lam*I + II, K


n = 1_000_000
for kap in (1e14, 1e20, 1e30):
    B = kap**0.45
    for Lam in (2048.0, kap**0.25, kap**0.5):
        hi = 1.2*np.log10(kap)
        sets = [(4*rng.random(n), 4*rng.random(n)),
                (10**rng.uniform(-3, hi, n), 10**rng.uniform(-3, hi, n))]
        a = 1 + np.sign(rng.random(n) - .5)*10**rng.uniform(-8, 0, n)               # near the diagonal and near 1
        sets.append((a, np.abs(a + np.sign(rng.random(n) - .5)*10**rng.uniform(-14, 0, n)*kap**0)))
        a = 10**rng.uniform(0.2, np.log10(2*B), n)                                     # near the diagonal, large
        sets.append((a, a*(1 + np.sign(rng.random(n) - .5)*10**rng.uniform(-12, 0, n)*.5)))
        a = np.concatenate([4*rng.random(n), 1 + np.sign(rng.random(n) - .5)*10**rng.uniform(-9, 0, n), 10**rng.uniform(0.2, np.log10(B), n)])
        sets.append((a, a))                                                            # the diagonal itself
        b = B*10**rng.uniform(0, 3, n)                                                 # right neighbour large
        sets.append((b*10**rng.uniform(-6, 6, n), b))
        w1 = w9 = wC = -np.inf
        for a, b in sets:
            for xi in (1, -9):
                f, K = F(a, b, xi, kap, Lam)
                s = b < B
                if s.any():
                    if xi == 1: w1 = max(w1, (f[s]*Lam).max())
                    else: w9 = max(w9, (f[s]/Lam).max())
                if (~s).any(): wC = max(wC, (f[~s]/(Lam*K[~s]*b[~s])).max())
        print(f"kappa=1e{np.log10(kap):.0f} Lambda={Lam:9.3g}: sup Lambda*F_1 (b<B) = {w1:8.3f} (<= 200)   sup F_-9/Lambda (b<B) = {w9:8.2f}   sup F/(Lambda K b) (b>=B) = {wC:6.3f} (<= 91)")
