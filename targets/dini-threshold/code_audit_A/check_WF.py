"""Audit check of Proposition WF (independent of the constructor's scripts), in 60-digit arithmetic.

Data as in the proposition: A = diag(eps^n), n < 2N; Q[2a,2b+1] = (gamma/pi)/(b-a+1/2); P0 = Q^T; u = N^{-1/2} sum_b e_{2b+1}.
zeta(sigma) = K(sigma)^* u = A^{-1} exp(-sigma B^*) u with B^* = (I-Q)A^{-1}; with B^* = V diag(mu) V^{-1}, d = V^{-1}u:
   Wu := int_0^inf sigma ||zeta||^2 dsigma = sum_{kl} d_k conj(d_l) <A^{-1}V_k, A^{-1}V_l> / (mu_k + conj mu_l)^2   (Lemma W's quantity)
   Eu := int_0^inf <A zeta, zeta> dsigma  = sum_{kl} d_k conj(d_l) <V_k, A^{-1}V_l> / (mu_k + conj mu_l)
Checks: (i) energy inequality Eu <= 2(1+gamma) Wu and Eu >= 2(1-gamma) Wu; (ii) the limit
Eu -> (1/2)||(I+T_+Q)u||^2 as eps -> 0 (strictly upper triangular part, i.e. the orientation of step (4));
(iii) Wu against the claimed lower bound (1/(4(1+gamma)))[1+(gamma/pi)^2 (log(2N+1)-1)^2];
(iv) the same with the transposed coupling (P0 = Q instead of Q^T), which should NOT grow with N.
Run: nice -n 10 python3 check_WF.py
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 60


def Qmat(N, gamma, transpose=False):
    Q = mp.zeros(2 * N, 2 * N)
    for a in range(N):
        for b in range(N):
            v = mp.mpf(gamma) / mp.pi / (mp.mpf(b - a) + mp.mpf(1) / 2)
            if transpose:
                Q[2 * b + 1, 2 * a] = v
            else:
                Q[2 * a, 2 * b + 1] = v
    return Q


def integrals(N, gamma, eps, transpose=False):
    n = 2 * N
    Q = Qmat(N, gamma, transpose)
    Ainv = mp.diag([mp.mpf(eps) ** (-k) for k in range(n)])
    Bs = (mp.eye(n) - Q) * Ainv
    mu, V = mp.eig(Bs)
    u = mp.zeros(n, 1)
    for b in range(N):
        u[2 * b + 1] = 1 / mp.sqrt(N)
    d = mp.lu_solve(V, u)
    G = V.H * Ainv * Ainv * V      # <A^{-1}V_k, A^{-1}V_l> = conj(V_l) ... entry (l,k)
    H = V.H * Ainv * V
    Wu = mp.mpc(0)
    Eu = mp.mpc(0)
    for k in range(n):
        for l in range(n):
            c = d[k] * mp.conj(d[l])
            s = mu[k] + mp.conj(mu[l])
            Wu += c * G[l, k] / s ** 2
            Eu += c * H[l, k] / s
    return mp.re(Wu), mp.re(Eu)


def limit_E(N, gamma, transpose=False):
    n = 2 * N
    Q = np.zeros((n, n))
    for a in range(N):
        for b in range(N):
            v = gamma / np.pi / (b - a + 0.5)
            if transpose:
                Q[2 * b + 1, 2 * a] = v
            else:
                Q[2 * a, 2 * b + 1] = v
    u = np.zeros(n)
    u[1::2] = 1 / np.sqrt(N)
    Tp = np.triu(Q, 1)
    return 0.5 * np.linalg.norm(u + Tp @ u) ** 2


if __name__ == "__main__":
    for gamma in (0.5, 0.9):
        for transpose in (False, True):
            print(f"--- gamma={gamma}, P0 = {'Q (transposed coupling)' if transpose else 'Q^T (as in WF)'}")
            for N in (1, 2, 3, 4):
                bound = (1 + (gamma / np.pi) ** 2 * (np.log(2 * N + 1) - 1) ** 2) / (4 * (1 + gamma))
                row = f"N={N}: predicted E={limit_E(N, gamma, transpose):.4f}, WF lower bound for Wu={bound:.4f} |"
                for eps in ("1e-1", "1e-2", "1e-4"):
                    Wu, Eu = integrals(N, gamma, mp.mpf(eps), transpose)
                    ok = (Eu <= 2 * (1 + gamma) * Wu * (1 + 1e-12)) and (Eu >= 2 * (1 - gamma) * Wu * (1 - 1e-12))
                    row += f" eps={eps}: E={float(Eu):.4f} Wu={float(Wu):.4f} energy_ok={ok};"
                print(row, flush=True)
    print("--- limit quantity (1/2)||(I+T_+Q)u||^2 and (1/2)[1+(g/pi)^2(log(2N+1)-1)^2] for larger N, gamma=0.5")
    for N in (8, 32, 128, 512, 2048):
        E = limit_E(N, 0.5)
        lb = 0.5 * (1 + (0.5 / np.pi) ** 2 * (np.log(2 * N + 1) - 1) ** 2)
        print(f"N={N:5d}: E_limit={E:.4f} >= bound {lb:.4f}: {E >= lb}", flush=True)
