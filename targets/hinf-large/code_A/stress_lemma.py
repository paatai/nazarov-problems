"""Stress test (evidence only) of the weighted lemma of constructor_A.md (Lemma 3.4):
    Q(psi, V) := min_{kappa anti-analytic} mean |psi + kappa|^2 / (1 + V^2)  >=  c * beta(psi)^4
when V >= 0 satisfies the L^1-type bound coming from I(g) <= 1/2 (here: mean(Phi0(V)) <= 1/2, Phi0' = arctan).
Discrete model as in check_main.py.  We put a spike of height G on an arc of length delta (G*delta ~ 1, which
saturates the L^1 bound) and search psi in spans of functions concentrated near the spike, minimizing Q/beta^2.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import cvxpy as cp
from scipy.optimize import minimize

M = 512
HALF = M // 2
ZETA = np.exp(2j * np.pi * np.arange(M) / M)
E_AN = ZETA[:, None] ** np.arange(HALF)[None, :]           # analytic basis on the grid
E_ANTI = ZETA[:, None] ** (-np.arange(1, HALF + 1))[None, :]  # anti-analytic basis


def Phi0(r):
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)


def Q(psiv, w):
    # weighted least squares: min_kappa mean w |psi + B c|^2
    B = E_ANTI
    A = (B.conj().T * w) @ B
    rhs = -(B.conj().T * w) @ psiv
    c = np.linalg.solve(A, rhs)
    r = psiv + B @ c
    return np.mean(w * np.abs(r) ** 2)


def beta(psiv):
    c = cp.Variable(HALF, complex=True)
    psic = np.fft.fft(psiv) / M
    prob = cp.Problem(cp.Maximize(cp.real(cp.sum(cp.multiply(np.conj(psic[:HALF]), c)))), [cp.abs(E_AN @ c) <= 1])
    prob.solve(solver=cp.CLARABEL)
    return prob.value


def kernel(lam):
    return np.sqrt(1 - abs(lam) ** 2) / (1 - np.conj(lam) * ZETA)


def main():
    rng = np.random.default_rng(1)
    print("delta    G     mean Phi0(V)   min Q/beta^2   Q/beta^4 at argmin   beta")
    for width in [4, 8, 16]:
        delta = width / M
        G = 0.45 / delta                     # mean Phi0(V) ~ 0.45*... <= 1/2
        V = np.zeros(M)
        V[:width] = G
        w = 1.0 / (1 + V ** 2)
        # dictionary concentrated near the spike (around angle 0..delta)
        dic = [np.ones(M, complex)]
        for rho in [0.9, 0.97, 0.99]:
            for ang in [0.0, delta / 2 * 2 * np.pi, delta * 2 * np.pi]:
                dic.append(kernel(rho * np.exp(1j * ang)))
        for m in [1, 3, 9, 27]:
            dic.append(ZETA ** m * kernel(0.97 * np.exp(1j * np.pi * delta)))
        D = np.array(dic)
        best = (np.inf, None, None)
        for trial in range(60):
            coef = rng.normal(size=len(D)) + 1j * rng.normal(size=len(D))
            psi = coef @ D
            psi = psi / np.sqrt(np.mean(np.abs(psi) ** 2))
            b = beta(psi)
            q = Q(psi, w)
            if q / b ** 2 < best[0]:
                best = (q / b ** 2, q / b ** 4, b)
        print(f"{delta:.4f}  {G:7.1f}   {np.mean(Phi0(V)):.3f}        {best[0]:.4f}        {best[1]:.4f}            {best[2]:.4f}")


if __name__ == "__main__":
    main()
