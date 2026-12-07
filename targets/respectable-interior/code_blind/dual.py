"""Certified (up to quadrature) LOWER bounds for dist_{L^p}(Psi, H^p(M_2)) by weak duality:
    dist >= Re<Psi, G> / ||G||_{L^{p'}(S_1)}   for any G in H^{p'}_0(M_2),
maximized over matrix polynomials G = sum_{k=1}^K G_k z^k with L-BFGS (Wirtinger gradient of the 2x2 trace norm,
d||G||_{S_1}/d conj(G) = G (G^*G)^{-1/2} / 2 where G is invertible).
"""
import numpy as np
from scipy.optimize import minimize


class DualProblem:
    def __init__(self, Psi, p, K):
        self.Psi = Psi
        self.PsiH = np.conj(np.transpose(Psi, (0, 2, 1)))
        self.M = Psi.shape[0]
        self.p = p
        self.pp = p / (p - 1)
        self.K = K
        self.dR = 0.5 * self.analysis(self.PsiH)      # d Re<Psi,G> / d conj(G_k), k = 1..K

    def synth(self, c):           # c: (K, 2, 2) coefficients of z^1..z^K
        X = np.zeros((self.M, 2, 2), dtype=complex)
        X[1: self.K + 1] = c
        return np.fft.ifft(X, axis=0) * self.M

    def analysis(self, g):
        return (np.fft.fft(g, axis=0) / self.M)[1: self.K + 1]

    @staticmethod
    def trace_norm_and_polar(G):
        a, b, c, d = G[:, 0, 0], G[:, 0, 1], G[:, 1, 0], G[:, 1, 1]
        fro2 = np.abs(a) ** 2 + np.abs(b) ** 2 + np.abs(c) ** 2 + np.abs(d) ** 2
        det = a * d - b * c
        tn = np.sqrt(fro2 + 2 * np.abs(det))
        # polar factor of an invertible 2x2: W = (G + e^{i arg det} adj(G)^*) / ||G||_{S_1}
        ph = np.where(np.abs(det) > 0, det / np.maximum(np.abs(det), 1e-300), 0)
        adjH = np.empty_like(G)
        adjH[:, 0, 0] = np.conj(d)
        adjH[:, 0, 1] = -np.conj(c)
        adjH[:, 1, 0] = -np.conj(b)
        adjH[:, 1, 1] = np.conj(a)
        W = (G + ph[:, None, None] * adjH) / np.maximum(tn, 1e-300)[:, None, None]
        return tn, W

    def value_grad(self, x):
        K, pp = self.K, self.pp
        c = (x[: 4 * K] + 1j * x[4 * K:]).reshape(K, 2, 2)
        G = self.synth(c)
        R = np.real(np.mean(np.trace(self.Psi @ G, axis1=1, axis2=2)))
        tn, W = self.trace_norm_and_polar(G)
        Nn = np.mean(tn ** pp)
        dN = self.analysis((pp * tn ** (pp - 1) * 0.5)[:, None, None] * W)
        J = R / Nn ** (1 / pp)
        dJ = self.dR / Nn ** (1 / pp) - R * (1 / pp) * Nn ** (-1 / pp - 1) * dN
        g = 2 * dJ.ravel()
        return -J, -np.concatenate([g.real, g.imag])

    def value(self, c):
        G = self.synth(c)
        R = np.real(np.mean(np.trace(self.Psi @ G, axis1=1, axis2=2)))
        tn, _ = self.trace_norm_and_polar(G)
        return R / np.mean(tn ** self.pp) ** (1 / self.pp)

    def maximize(self, inits, maxiter=5000):
        best, bestc = -np.inf, None
        for c0 in inits:
            x0 = np.concatenate([c0.real.ravel(), c0.imag.ravel()])
            res = minimize(self.value_grad, x0, jac=True, method="L-BFGS-B",
                           options={"maxiter": maxiter, "maxfun": 4 * maxiter, "ftol": 1e-15, "gtol": 1e-12})
            c = (res.x[: 4 * self.K] + 1j * res.x[4 * self.K:]).reshape(self.K, 2, 2)
            v = self.value(c)
            if v > best:
                best, bestc = v, c
        return best, bestc


if __name__ == "__main__":
    import warnings
    warnings.filterwarnings("ignore")
    import bnp_weird as bw
    M = 4096
    d = bw.build_U(M=M, verbose=False)
    zeta, U = d["zeta"], d["U"]
    rng = np.random.default_rng(0)
    for p in [2.5, 4.0]:
        dp = DualProblem(U, p, 48)
        inits = [(rng.normal(size=(48, 2, 2)) + 1j * rng.normal(size=(48, 2, 2))) * (0.7 ** np.arange(48))[:, None, None] for _ in range(3)]
        v, _ = dp.maximize(inits)
        # Phi_0 + 0.3 * (generic smooth matrix function)
        X = np.zeros((M, 2, 2), dtype=complex)
        X[:, 0, 0] = zeta.conj()
        X += 0.3 * np.stack([np.stack([np.cos(np.angle(zeta)), zeta.conj() ** 2], -1), np.stack([np.sin(2 * np.angle(zeta)), 0.5 * zeta ** 3], -1)], -2)
        v2, _ = DualProblem(X, p, 48).maximize(inits)
        print(f"p={p}: dual LB for U = {v:.10f} (exact 1);  for Phi_0 + 0.3 X: {v2:.8f}")
