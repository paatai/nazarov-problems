"""Lower estimates of ||H_Psi||_{H^q(C^n) -> H^2_-(C^m)} by maximizing ||P_-(Psi f)||_2 / ||f||_q over analytic
vector polynomials f of degree <= N (L-BFGS with analytic Wirtinger gradient, random + supplied initializations).
Psi is given by samples on the uniform grid of size M (must be well resolved: tails of its Fourier series negligible).
A maximization only gives LOWER bounds for the norm; it is evidence, not proof.
"""
import numpy as np
from scipy.optimize import minimize


class HankelProblem:
    def __init__(self, Psi, q, N):
        self.Psi = Psi                      # (M, m, n)
        self.PsiH = np.conj(np.transpose(Psi, (0, 2, 1)))
        self.M, self.m, self.n = Psi.shape
        self.q = q
        self.N = N

    def synth(self, c):                     # c: (N+1, n) -> f on grid (M, n)
        X = np.zeros((self.M, self.n), dtype=complex)
        X[: self.N + 1] = c
        return np.fft.ifft(X, axis=0) * self.M

    def analysis(self, g):                  # coefficients 0..N of g (M, n)
        return (np.fft.fft(g, axis=0) / self.M)[: self.N + 1]

    def value_grad(self, x):
        N, n, M, q = self.N, self.n, self.M, self.q
        c = (x[: (N + 1) * n] + 1j * x[(N + 1) * n:]).reshape(N + 1, n)
        f = self.synth(c)
        y = np.einsum("jab,jb->ja", self.Psi, f)
        Y = np.fft.fft(y, axis=0) / M
        Y[: M // 2] = 0.0                   # keep negative frequencies (P_-)
        F = np.sum(np.abs(Y) ** 2)
        z = np.fft.ifft(Y, axis=0) * M
        dF = self.analysis(np.einsum("jab,jb->ja", self.PsiH, z))
        af = np.linalg.norm(f, axis=1)
        Nq = np.mean(af ** q)
        dNq = (q / 2) * self.analysis((af ** (q - 2))[:, None] * f)
        L = -F / Nq ** (2 / q)
        dL = -(dF / Nq ** (2 / q) - F * (2 / q) * Nq ** (-2 / q - 1) * dNq)
        g = 2 * dL.ravel()
        return L, np.concatenate([g.real, g.imag])

    def ratio(self, c):
        f = self.synth(c)
        y = np.einsum("jab,jb->ja", self.Psi, f)
        Y = np.fft.fft(y, axis=0) / self.M
        Y[: self.M // 2] = 0.0
        return np.sqrt(np.sum(np.abs(Y) ** 2)) / np.mean(np.linalg.norm(f, axis=1) ** self.q) ** (1 / self.q)

    def maximize(self, restarts=10, inits=(), seed=0, maxiter=3000):
        rng = np.random.default_rng(seed)
        N, n = self.N, self.n
        starts = list(inits)
        for _ in range(restarts):
            decay = rng.uniform(0.3, 0.98)
            c = (rng.normal(size=(N + 1, n)) + 1j * rng.normal(size=(N + 1, n))) * (decay ** np.arange(N + 1))[:, None]
            starts.append(c)
        best, bestc, vals = -np.inf, None, []
        for c0 in starts:
            x0 = np.concatenate([c0.real.ravel(), c0.imag.ravel()])
            res = minimize(self.value_grad, x0, jac=True, method="L-BFGS-B",
                           options={"maxiter": maxiter, "maxfun": 4 * maxiter, "ftol": 1e-15, "gtol": 1e-12})
            c = (res.x[: (N + 1) * n] + 1j * res.x[(N + 1) * n:]).reshape(N + 1, n)
            v = self.ratio(c)
            vals.append(v)
            if v > best:
                best, bestc = v, c
        return best, bestc, np.array(vals)


if __name__ == "__main__":
    # validation on symbols with known Hankel norm
    M = 2048
    zeta = np.exp(2j * np.pi * np.arange(M) / M)
    for p in [3.0, 4.0, 6.0]:
        q = 2 * p / (p - 2)
        # (i) Phi_0 = diag(conj z, 0): norm 1
        Phi0 = np.zeros((M, 2, 2), dtype=complex)
        Phi0[:, 0, 0] = zeta.conj()
        v, _, _ = HankelProblem(Phi0, q, 32).maximize(restarts=4)
        # (ii) scalar p-badly approximable phi = conj(z) conj(h)/h^{2/q}, h outer: ||H_phi|| = ||phi||_p (BNP Thm 2.1)
        h = (1 + 0.6 * zeta) ** 2 * np.exp(0.3 * zeta ** 3)          # outer (no zeros in closed disc)
        phi = zeta.conj() * np.conj(h) / np.exp((2 / q) * np.log(h))   # principal branch: Re(1+0.6z)>0 => fine
        # note: h^{2/q} must be the analytic branch; log h = 2 log(1+0.6 z) + 0.3 z^3 (analytic)
        phi = zeta.conj() * np.conj(h) / np.exp((2 / q) * (2 * np.log(1 + 0.6 * zeta) + 0.3 * zeta ** 3))
        normp = np.mean(np.abs(phi) ** p) ** (1 / p)
        v2, _, _ = HankelProblem(phi[:, None, None], q, 64).maximize(restarts=4)
        # (iii) 2x2 embedding of phi plus a smaller second block
        Phi3 = np.zeros((M, 2, 2), dtype=complex)
        Phi3[:, 0, 0] = phi
        Phi3[:, 1, 1] = 0.3 * zeta.conj() ** 2
        v3, _, _ = HankelProblem(Phi3, q, 64).maximize(restarts=4)
        print(f"p={p}: Phi0 -> {v:.10f} (exact 1);  scalar pba -> {v2:.10f} vs ||phi||_p = {normp:.10f};  block -> {v3:.10f} (>= {normp:.6f})")
