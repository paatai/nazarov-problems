"""Sanity check (evidence only) for R1/R2 on a model window problem.

Model: kernel V_beta(z) = -|z|^{1-beta}/(1-beta), external field U(s) = s^2/2 (strictly convex,
walls far away so inactive). Expected continuum equilibrium: f(t) = A (R^2 - t^2)^{beta/2}, i.e. a soft
edge with exponent beta/2. Checks:
 (1) k*f is linear on (-R,R) for f = (1-t^2)^{beta/2}  (so this f is the equilibrium up to scaling);
 (2) discrete minimizers with N equal masses: first particle -> -R, and N^{1/(1+beta/2)} (q_1 + R) stays bounded;
 (3) sup |R_q - Q_eq| on (0, u] decreases with N.
"""
import numpy as np
from scipy import integrate, optimize, special

def kconv_unit(t, beta):
    """int_{-1}^{1} sign(t-y)|t-y|^{-beta} (1-y^2)^{beta/2} dy for |t|<1."""
    g = lambda y: (1 - y * y) ** (beta / 2)
    f1 = lambda y: g(y) * (t - y) ** (-beta)
    f2 = lambda y: g(y) * (y - t) ** (-beta)
    a1, _ = integrate.quad(f1, -1, t, limit=400, points=[t])
    a2, _ = integrate.quad(f2, t, 1, limit=400, points=[t])
    return a1 - a2

def discrete_min(N, beta, q0=None):
    c = 1.0 / N
    if q0 is None:
        q0 = np.sort(np.cos(np.pi * (np.arange(N)[::-1] + 0.5) / N)) * 1.0
    q = q0.copy()
    for it in range(200):
        D = q[:, None] - q[None, :]
        np.fill_diagonal(D, 1.0)
        K = np.sign(D) * np.abs(D) ** (-beta)
        np.fill_diagonal(K, 0.0)
        Psi = beta * np.abs(D) ** (-1 - beta)
        np.fill_diagonal(Psi, 0.0)
        grad = c * (-c * K.sum(axis=1) + q)          # dE/dq_i
        H = -c * c * Psi
        H[np.diag_indices(N)] = c * c * Psi.sum(axis=1) + c
        step = np.linalg.solve(H, grad)
        lam = 1.0
        while True:
            qn = q - lam * step
            if np.all(np.diff(qn) > 0):
                break
            lam *= 0.5
        q = qn
        if np.max(np.abs(grad)) / c < 1e-11:
            break
    return q

def main():
    for beta in (0.3, 0.5, 0.8):
        ts = np.array([-0.9, -0.6, -0.3, 0.3, 0.6, 0.9])
        vals = np.array([kconv_unit(t, beta) for t in ts])
        ratio = vals / ts
        print(f"beta={beta}: k*f / t on (-1,1) (should be constant):", np.round(ratio, 6))
        lam1 = np.mean(ratio)
        # f = A (R^2 - t^2)^{beta/2}: k*f(t) = A R^{beta/2*2 - beta + 1} lam1 * (t/R) ... scale: y = R y'
        # k*f(t) = A R^{beta} R^{-beta} R * lam1 * (t/R) = A lam1 t, mass = A R^{1+beta} B(1/2, 1+beta/2)
        A = 1.0 / lam1                       # need k*f = U' = t
        R = (1.0 / (A * special.beta(0.5, 1 + beta / 2))) ** (1 / (1 + beta))
        mass_unit = special.beta(0.5, 1 + beta / 2)
        def Qeq(v):
            # F(t) = A R^{1+beta} int_{-1}^{t/R} (1-s^2)^{beta/2} ds ; invert numerically
            return optimize.brentq(lambda t: A * R ** (1 + beta) * integrate.quad(lambda s: (1 - s * s) ** (beta / 2), -1, t / R)[0] - v, -R, R)
        q = None
        for N in (100, 200, 400, 800):
            q = discrete_min(N, beta, None if q is None else np.interp(np.linspace(0, 1, N), np.linspace(0, 1, len(q)), q))
            vmid = (np.arange(N) + 0.5) / N
            u = 0.5
            idx = vmid <= u
            # sup over v in (0,u] of |R_q(v) - Q_eq(v)|: check at cell endpoints
            err = 0.0
            for i in np.where(idx)[0]:
                for v in (max(i / N, 1e-12), (i + 1) / N):
                    if v <= u:
                        err = max(err, abs(q[i] - Qeq(v)))
            print(f"  N={N}: q1+R={q[0]+R:.5f}, N^(1/(1+b/2))(q1+R)={(q[0]+R)*N**(1/(1+beta/2)):.4f}, "
                  f"N(q1+R)={(q[0]+R)*N:.3f}, sup_(0,1/2]|R_q-Q_eq|={err:.5f}")

if __name__ == "__main__":
    main()
