"""Explicit constants for Theorem B1 (case (1): P_{n-1} + span{e_D}, n >= 2).
Below regime (support length Lb, Lam = D Lb/2 <= theta (n+1), theta = sigma Lb/2 at the split D = sigma (n+1)):
  sup_I|g| <= bL * (1/(1-r) + r/((n+1)(1-r)^2)),  r = (1 - sqrt(1-theta^2))/theta,  worst case n = 2.
Above regime (L = 3, D >= sigma (n+1)): v = (n+1)/Lam <= 1/(1.5 sigma),
  sup_I|S_n| <= a(delta) + 2 b3 (2/(pi Lam))^(1/2) (1-v^2)^(-1/4),  kappa = 1 - (4/pi)(asin v - v sqrt(1-v^2)),
  sup_I|g| <= (1 + sup|S_n|)/sqrt(kappa), needs 1.5 sigma sin(phi0 - delta) >= 1 (phi0 = arccos(1/3)).
C = max over regimes of max{(1-L^-2)^(-1/4), B (2/sqrt(pi L)) (1-L^-2)^(1/8)}  (Lemma rescale with W_L)."""
import os
import numpy as np
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "case1_constants.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n")
def a(delta):
    return (2/np.pi)*(np.log(1/np.tan(delta/4)) + delta + np.sqrt(2*delta/np.sin(delta/2)))
def C_of(L, B):
    b = (1 - L**-2)**-0.5
    return max(b**0.5, max(B, b) * (2/np.sqrt(np.pi*L)) * (1 - L**-2)**0.125)
phi0 = np.arccos(1/3); b3 = (1 - 1/9)**-0.5
best = None
for sigma in np.arange(0.70, 2.01, 0.01):
    # above regime, worst case: smallest Lam = 1.5 sigma (n+1) with n = 2
    deltas = np.linspace(0.01, phi0 - 0.01, 400)
    ok = deltas[1.5*sigma*np.sin(phi0 - deltas) >= 1]
    if len(ok) == 0: continue
    v = 1/(1.5*sigma)
    if v >= 1: continue
    kap = 1 - (4/np.pi)*(np.arcsin(v) - v*np.sqrt(1 - v*v))
    if kap <= 0: continue
    Lam = 1.5*sigma*3
    A = min(a(d) for d in ok) + 2*b3*np.sqrt(2/(np.pi*Lam))*(1 - v*v)**-0.25
    Babove = (1 + A)/np.sqrt(kap)
    Cabove = C_of(3.0, Babove)
    for Lb in np.arange(1.10, 3.001, 0.01):
        theta = sigma*Lb/2
        if theta >= 0.96: continue
        r = (1 - np.sqrt(1 - theta**2))/theta
        bL = (1 - Lb**-2)**-0.5
        Bbelow = bL*(1/(1 - r) + r/(3*(1 - r)**2))
        C = max(Cabove, C_of(Lb, Bbelow))
        if best is None or C < best[0]:
            best = (C, sigma, Lb, Babove, Cabove, Bbelow, C_of(Lb, Bbelow), kap, A)
C, sigma, Lb, Ba, Ca, Bb, Cb, kap, A = best
say(f"best split: D = sigma (n+1) with sigma = {sigma:.2f}; below regime support length Lb = {Lb:.2f}")
say(f"  above (L = 3): sup_I|S_n| <= {A:.4f}, kappa >= {kap:.4f}, sup_I|g| <= {Ba:.4f}, C = {Ca:.4f}")
say(f"  below (L = {Lb:.2f}): sup_I|g| <= {Bb:.4f}, C = {Cb:.4f}")
say(f"  => Theorem B1 constant C = {C:.4f} (n >= 2; n = 1 is Theorem A)")
out.close()
