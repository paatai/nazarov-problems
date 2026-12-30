# Curated by Paata Ivanisvili
# Hostile audit: every numerical inequality in the proof of Theorem L, cases A and B, over random and extreme parameters (N,k,d,N_0,R,l,delta).
# W = largest log(left/right); must be <= 0. Case B: |E*| = eps_* between l*delta/m and min(2 pi, l*delta).
import numpy as np, math
rng = np.random.default_rng(0); n = 4 * 10 ** 6; pi = np.pi; e = np.e
N = np.minimum(np.floor(2 + rng.exponential(1, n) * 10 ** (3 * rng.random(n))), 10 ** 6); k = np.maximum(2, np.minimum(N, np.floor(2 + (N - 1) * rng.random(n) ** 3)))
d = np.where(rng.random(n) < .6, N - k, np.floor((N - k + 1) * rng.random(n))); R = N - 1 + np.floor(rng.exponential(1, n) * 10 ** (4 * rng.random(n)) * (rng.random(n) < .7))
N0 = np.where(rng.random(n) < .7, k * R - k * (k - 1), np.floor(k * R * rng.random(n))); N0 = np.maximum(N0, 0); dl = np.where(rng.random(n) < .3, 1., 10 ** (-3 * rng.random(n)))
def rep(nm, a): print("   %-58s max log(left/right) = %.4f" % (nm, a.max()))
eta = 1 / (4 * (d + 1)); print("common:"); rep("2.3 (1-3 eta)^(-d) < 8", np.log(2.3) - d * np.log1p(-3 * eta) - np.log(8)); print("   N>=k: ", (N >= k).all(), " N-k>=d:", (N - k >= d).all())
print("Case A (l <= 5/2):"); l = np.where(rng.random(n) < .4, 2.5, 2.5 * 10 ** (-5 * rng.random(n))); th = eta * dl / 4; Sg = N0 + (d + 1) ** 2 * pi / (eta * dl * l) + 1 / l; ep = 1 / (8 * Sg)
rep("Sigma <= Sigma* : N_0 + d/eta_1", np.log((N0 + d * pi * (d + 1) / (eta * dl * l)) / Sg)); rep("r <= |I|/8", np.log(ep / l * 8))
rep("l/(theta eps) <= 1800 (N+S|I|)^4/delta^2", np.log(l / (th * ep)) - np.log(1800) - 4 * np.log(N + R * l) + 2 * np.log(dl))
lQ = (k - 1) * np.log(pi * k * l / (th * ep)) - np.array([math.lgamma(x) for x in k[:200000]]).repeat(1) if False else None
g = np.vectorize(math.lgamma); m = 400000
rep("Q <= (15(N+S|I|)/delta)^(4(k-1)), per factor k-1", (((k - 1) * np.log(pi * k * l / (th * ep)))[:m] - g(k[:m])) / (k[:m] - 1) - 4 * np.log(15 * (N + R * l) / dl)[:m])
print("Case B (l > 5/2):"); l = 2.5 + np.where(rng.random(n) < .3, 1e-9, rng.exponential(1, n) * 10 ** (3 * rng.random(n))); l = np.where(rng.random(n) < .2, 2 * pi * np.ceil(l / 2 / pi) * (1 + 1e-12), l); mm = np.ceil(l / 2 / pi)
lo = l * dl / mm; hi = np.minimum(2 * pi, l * dl); es = np.where(rng.random(n) < .5, lo, lo + (hi - lo) * rng.random(n)); X0 = l / 4 / mm
print("   X_0 in (pi/6, pi/2]:", X0.min() > pi / 6, X0.max() <= pi / 2 + 1e-9); rep("delta/2 <= sin(eps_*/4)", np.log(dl / 2 / np.sin(np.minimum(es / 4, pi / 2)))); rep("5 delta/2 <= eps_*", np.log(2.5 * dl / es))
th = eta * es / 16; Sg = N0 + pi * (d + 1) ** 2 / (eta * es) + 1; ep = 1 / (8 * Sg)
rep("|E_1*| : 2 theta eps (2 pi/eps+1) <= eta eps_*", np.log(2 * th * ep * (2 * pi / ep + 1) / (eta * es))); rep("1/(theta eps) <= 1300 (N+S|I|)^4/delta^2", -np.log(th * ep) - np.log(1300) - 4 * np.log(N + R * l) + 2 * np.log(dl))
rep("Q <= (15(N+S|I|)/delta)^(4(k-1)), per factor k-1", (((k - 1) * np.log(2 * pi * k / (th * ep)))[:m] - g(k[:m])) / (k[:m] - 1) - 4 * np.log(15 * (N + R * l) / dl)[:m])
rep("B <= (4/delta)/(1-3 eta)", np.log(2 / np.sin((1 - 3 * eta) * np.minimum(es, 2 * pi) / 4)) - np.log(4 / dl / (1 - 3 * eta)))
rep("total |E_1*|+|E_2*|+|E_3*| <= (1-eta) eps_* < eps_*", np.log((2 * th * ep * (2 * pi / ep + 1) + d * eta * es / (d + 1) + (1 - 3 * eta) * es) / ((1 - eta) * es)))
