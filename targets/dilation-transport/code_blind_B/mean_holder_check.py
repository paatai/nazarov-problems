"""Checks used in R4 (n = 2):
(i)  ((1-t)+ta)((1-t)+tb) >= ((1-t) + t sqrt(ab))^2 for a,b > 0 (determinant of a triangular T_t), and the FALSE
     '1-concave' version ((1-t)+ta)((1-t)+tb) >= (1-t) + t ab (fails iff (1-a)(1-b) > 0);
(ii) Hoelder-type mean inequality M_g(a,b;th) * M_{1/2}(1,D;th) >= M_k(a, bD; th), k = g/(1+2g), for g >= -1/2
     (g = kappa/(1-2kappa) is Borell's exponent for the density of a kappa-concave measure on R^2).
"""
import numpy as np

rng = np.random.default_rng(3)

def M(a, b, th, k):
    if k == 0:
        return a ** th * b ** (1 - th)
    return (th * a ** k + (1 - th) * b ** k) ** (1 / k)

n = 200000
a, b = np.exp(rng.normal(0, 2, n)), np.exp(rng.normal(0, 2, n))
t = rng.uniform(0, 1, n)
lhs = ((1 - t) + t * a) * ((1 - t) + t * b)
print("(i) min of det/(M_{1/2})^2 - 1:", (lhs / ((1 - t) + t * np.sqrt(a * b)) ** 2 - 1).min())
print("    fraction of samples violating the false 1-concave version:", np.mean(lhs < (1 - t) + t * a * b - 1e-12))
for g in [-0.49, -0.3, -0.1, 0.0, 0.2, 1.0, 5.0]:
    k = g / (1 + 2 * g)
    A, B, D = np.exp(rng.normal(0, 2, n)), np.exp(rng.normal(0, 2, n)), np.exp(rng.normal(0, 2, n))
    th = rng.uniform(0.01, 0.99, n)
    r = M(A, B, th, g) * M(1.0, D, th, 0.5) / M(A, B * D, th, k)
    print(f"(ii) gamma={g:5}: kappa={k:.4f}  min ratio = {r.min():.6f}")
