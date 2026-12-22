# Curated by Paata Ivanisvili
# The slow-mode energy for A = (2-x)^4 and a numerical test of its coercivity (evidence only).
# Symbols (from slow_symbols.py, restricted to theta_1+...+theta_d = 0, theta_d eliminated):
#   d!c_3 = 18 t1^6+54 t1^5 t2+114 t1^4 t2^2+138 t1^3 t2^3+114 t1^2 t2^4+54 t1 t2^5+18 t2^6
#   d!c_4 = 126 t1^4+252 t1^3 t2+... (degree 4 in t1,t2,t3)
#   d!c_5 = 630 * sum_{i<=j<=4} t_i t_j ;  d!c_6 = 1890 ;  slow^2 x pi: 3!c = 32 t1 t2.
# Energy per unit length of the index j (sum over sites n = half the integral):
#   E(u) = 1/2 int [ u''''^2 + c3(d)u^3 + c4(d)u^4 + c5(d)u^5 + c6 u^6 ] dt
#   F(u) = E(u) - (1/8) int u'^4 dt      (the pi-mode w = -u'^2/32 eliminated)
import sys
import numpy as np
from math import factorial
from scipy.optimize import minimize

C3 = {(6, 0): 18, (5, 1): 54, (4, 2): 114, (3, 3): 138, (2, 4): 114, (1, 5): 54, (0, 6): 18}
C4 = {(4, 0, 0): 126, (3, 1, 0): 252, (3, 0, 1): 252, (2, 2, 0): 378, (2, 1, 1): 456, (2, 0, 2): 378,
      (1, 3, 0): 252, (1, 2, 1): 456, (1, 1, 2): 456, (1, 0, 3): 252, (0, 4, 0): 126, (0, 3, 1): 252,
      (0, 2, 2): 378, (0, 1, 3): 252, (0, 0, 4): 126}

def derivs(u, L, kmax=6):
    n = u.size
    k = 2 * np.pi * np.fft.fftfreq(n, L / n)
    U = np.fft.fft(u)
    return [np.fft.ifft((1j * k) ** m * U).real for m in range(kmax + 1)]

def parts(u, L):
    D = derivs(u, L)
    dt = L / u.size
    I = lambda f: f.sum() * dt
    quad = I(D[4] ** 2)
    cub = sum(c * I(D[a] * D[b] * D[0]) for (a, b), c in C3.items()) / factorial(3)
    qua = sum(c * I(D[a] * D[b] * D[cc] * D[0]) for (a, b, cc), c in C4.items()) / factorial(4)
    # 5!c_5 = 630 sum_{i<=j<=4} t_i t_j: in terms of u: 630*(4 u''u^4 [i=j] + 6 u'^2 u^3 [i<j])
    qui = 630 * (4 * I(D[2] * D[0] ** 4) + 6 * I(D[1] ** 2 * D[0] ** 3)) / factorial(5)
    sex = 1890 * I(D[0] ** 6) / factorial(6)
    E = 0.5 * (quad + cub + qua + qui + sex)
    F = E - I(D[1] ** 4) / 8
    N = quad + I(D[0] ** 6)
    return E, F, N, dict(quad=quad, cub=cub, qua=qua, qui=qui, sex=sex, u14=I(D[1] ** 4))

if __name__ == "__main__":
    L, n = 80.0, 1024
    t = np.linspace(0, L, n, endpoint=False) - L / 2
    # sanity: constant-like bump; soliton-like shapes; scaling invariance check
    for A, s in [(1, 1), (-1, 1), (2, 1), (1, 2), (-3, 0.7)]:
        u = A * np.exp(-(t / s) ** 2 / 2)
        E, F, N, P = parts(u, L)
        u2 = 4 * A * np.exp(-(2 * t / s) ** 2 / 2)
        E2, F2, N2, _ = parts(u2, L)
        print(f"A={A:5.2f} s={s:4.2f}: E/N={E/N:.4f} F/N={F/N:.4f} (scaled copy F/N={F2/N2:.4f})")
    rng = np.random.default_rng(3)
    best = 1e9
    K = 24
    basis = np.array([np.exp(-((t - c) / w) ** 2 / 2) for c, w in zip(rng.uniform(-10, 10, K), rng.uniform(0.6, 3, K))])
    def ratio(a):
        u = a @ basis
        E, F, N, _ = parts(u, L)
        return F / N
    for trial in range(int(sys.argv[1]) if len(sys.argv) > 1 else 20):
        a0 = rng.normal(size=K) * rng.uniform(0.2, 3)
        res = minimize(ratio, a0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-6, fatol=1e-9))
        res = minimize(ratio, res.x, method="BFGS")
        best = min(best, res.fun)
        print(f"trial {trial}: min F/N = {res.fun:.5f}   (best {best:.5f})")
        sys.stdout.flush()
