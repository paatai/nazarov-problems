# Curated by Paata Ivanisvili
# N165 audit, own test of Lemma 5.1 (scaled Jacobian of the backward flow) for an explicit steady flow with the symmetries used in the proof:
# psi = A(x1) A(x2), A = arsinh (odd, increasing, A' > 0 decreasing); phi_* = A(x2), U_0 = A(x1).  sigma = 1.  h, rho, Xi as in the text.
import numpy as np
from scipy.integrate import solve_ivp
A = np.arcsinh; A1 = lambda s: 1 / np.sqrt(1 + s * s); A2 = lambda s: -s / (1 + s * s) ** 1.5
u = lambda x, y: (-A(x) * A1(y), A1(x) * A(y))
def Du(x, y): return np.array([[-A1(x) * A1(y), -A(x) * A2(y)], [A2(x) * A(y), A1(x) * A1(y)]])
def hh(x2, t, r):                                                    # width: r phi(X2(0))/phi(x2), X2 on the axis x1 = 0
    if x2 == 0: return r * np.exp(-t)
    s = solve_ivp(lambda tau, y: -A(y), (0, t), [x2], rtol=1e-11, atol=1e-60).y[0, -1] if t > 0 else x2
    return r * A(s) / A(x2)
rng = np.random.default_rng(4)
def test(kappa, eps, s1, L, n):
    r = kappa ** eps; T = np.log(r / kappa ** (1 - eps)); mx = np.zeros((2, 2)); mn = 9e9; lo, up = 9e9, 0; f2 = 0; d1x = 0
    for _ in range(n):
        x2 = L * 10 ** rng.uniform(-8, 0) * rng.choice([0, 1, 1, 1]); h = hh(x2, T, r)
        x1 = min(h * 10 ** rng.uniform(-2, 6), L, np.sinh(min(2 * s1 / max(A(x2), 1e-300), 5)))
        if A(x1) * A(x2) > 2 * s1: continue
        f = lambda tau, z: np.concatenate([[-v for v in u(z[0], z[1])], (-Du(z[0], z[1]) @ z[2:].reshape(2, 2)).ravel()])
        sol = solve_ivp(f, (0, T), [x1, x2, 1, 0, 0, 1], rtol=1e-10, atol=1e-60, t_eval=np.linspace(0, T, 25)); rho = min(1, x1 + h)
        for k, tau in enumerate(sol.t):
            X1, X2 = sol.y[0, k], sol.y[1, k]; rs = min(1, X1 + hh(X2, T - tau, r)); D = sol.y[2:, k].reshape(2, 2)
            M = np.diag([1 / rs, 1]) @ D @ np.diag([rho, 1]); mx = np.maximum(mx, abs(M)); mn = min(mn, M[0, 0])
        Xi = sol.y[0, -1]; q = Xi * h / (x1 * r); up = max(up, q); lo = min(lo, q) if Xi <= .5 else lo
        d1x = max(d1x, abs(sol.y[2, -1]))
    print("kappa=%.0e T=%.1f: max|M| = [[%.2f %.2f],[%.4f %.2f]], min M11 = %.3f; Xi h/(x1 r) in [%.2f (Xi<=1/2), %.2f]; largest d1 X1 = %.1e" % (kappa, T, *mx.ravel(), mn, lo, up, d1x), flush=True)
print("Curated by Paata Ivanisvili")
for kappa in (1e-4, 1e-8, 1e-12, 1e-16, 1e-24): test(kappa, .05, 1e-3, 60., 90)
