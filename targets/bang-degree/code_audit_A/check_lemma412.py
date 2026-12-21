"""Hostile audit A, target bang-degree: Lemma 4.12 extremal functions (evidence only, not a proof).

Setting: phi(x) = x/(x + s(1-x)), s = 2/3, so kappa = phi'(0) = 3/2, x0 = 0, psi = phi^{-1}, psi(y) = s y/(1-(1-s)y).
Psi(x) = kappa' int_0^x exp(-nu u^2) du, theta = Psi o psi, f_j = a Re(i^{-j} exp(i lambda theta)), lambda = A(j).
The slack eta is enforced directly: nu is the smallest grid value with Psi' <= (1-eta) phi' on [0,1].

Computed (independently of code_A/, which works in the x-variable):
  * Taylor series of theta(y_c + h) - theta(y_c) in h from theta' = kappa' exp(-nu psi^2) psi' (closed-form series of psi,
    one convolution, exponential recurrence), then of exp(i lambda (theta(y_c+h) - theta(y_c))); all orders k <= K = 4j,
    vectorized over a grid of y_c (401 points).
  * E_eff(j) = max_{k<=K} [log sup_y |(d/dy)^k e^{i lambda theta}| - k log lambda - log G(k)],
    G(k) = M_k lambda^{-k} / (M_j lambda^{-j}). f_j is in C_A (orders <= K) iff the loss E in a = M_j lambda^{-j} e^{-E}
    satisfies E >= E_eff(j). Lemma 4.12 claims E = 1 + log(1/eta)/2 suffices for j >= j_0.
  * Claim 1: j! b_j / (lambda kappa')^j >= 1, b_n the (non-negative) coefficients of exp(lambda kappa' int_0^s e^{nu v^2} dv).
  * The resulting lower bound R_j = (W_j/M_j)^{1/j} >= kappa' (e^{-E_eff} j! b_j / (lambda kappa')^j)^{1/j}.
"""
import math
import sys

import numpy as np

S = 2.0 / 3.0
KAPPA = 1.5
out = []


def p(s=""):
    print(s)
    out.append(s)
    sys.stdout.flush()


def phi_prime(x):
    return S / (S + (1 - S) * x) ** 2


def choose_nu(kp, eta):
    x = np.linspace(0, 1, 20001)
    for nu in np.arange(0.5, 2000, 0.5):
        if np.all(kp * np.exp(-nu * x * x) <= (1 - eta) * phi_prime(x) + 1e-15):
            return float(nu)
    raise RuntimeError("no nu")


def exp_series(G):
    """exp of power series with G[:, 0] = 0, rows independent. Returns F with F[:, 0] = 1."""
    n_rows, K1 = G.shape
    F = np.zeros_like(G)
    F[:, 0] = 1.0
    kG = G * np.arange(K1)
    for n in range(1, K1):
        F[:, n] = np.einsum("ij,ij->i", kG[:, 1:n + 1], F[:, n - 1::-1][:, :n]) / n
    return F


def theta_series(yc, kp, nu, K, sigma):
    """Coefficients (in w, h = sigma w) of theta(yc + h) - theta(yc), orders 0..K; rows = yc."""
    D = 1 - (1 - S) * yc[:, None]
    c = (1 - S) / D
    n = np.arange(K + 1)[None, :]
    # psi(yc + h) = (S/D)(yc + h) sum_n c^n h^n
    cs = (c * sigma) ** n
    u = (S / D) * (yc[:, None] * cs)
    u[:, 1:] += (S / D) * sigma * cs[:, :-1]
    # u^2 (truncated), v = -nu u^2
    u2 = np.array([np.convolve(row, row)[:K + 1] for row in u])
    v = -nu * u2
    v0 = v[:, 0].copy()
    v[:, 0] = 0.0
    w = exp_series(v) * np.exp(v0)[:, None]
    # psi'(yc + h) = (S/D^2) sum (n+1) c^n h^n
    dpsi = (S / D ** 2) * (n + 1) * cs
    tp = kp * np.array([np.convolve(a, b)[:K + 1] for a, b in zip(w, dpsi)])  # theta'(yc + sigma w), in powers of w
    th = np.zeros_like(tp)
    th[:, 1:] = sigma * tp[:, :-1] / np.arange(1, K + 1)[None, :]
    return th


def logfact(k):
    return math.lgamma(k + 1)


def run(name, A_fun, eta, kp, js, ny=401, nu=None):
    if nu is None:
        nu = choose_nu(kp, eta)
    else:
        x = np.linspace(0, 1, 20001)
        ratio = float(np.max(kp * np.exp(-nu * x * x) / phi_prime(x)))
        p(f"(fixed nu = {nu}: max theta' = {ratio:.4f} on [0,1])")
    E_claim = 1 + 0.5 * math.log(1 / eta)
    yg = np.linspace(0, 1, ny)
    p(f"-- A = {name}, eta = {eta}, kappa' = {kp} (< (1-eta) kappa = {(1 - eta) * KAPPA}), nu = {nu}, "
      f"E = 1 + log(1/eta)/2 = {E_claim:.4f} --")
    for j in js:
        K = 4 * j
        idx = np.arange(1, K + 2, dtype=np.float64)
        Avals = A_fun(idx)
        logM = np.concatenate([[0.0], np.cumsum(np.log(Avals))])[:K + 1]
        lam = float(A_fun(np.array([float(j)]))[0])
        sigma = min(0.5, K / (3.0 * lam))
        th = theta_series(yg, kp, nu, K, sigma)
        F = exp_series(1j * lam * th)
        ks = np.arange(K + 1)
        lgk = np.array([logfact(k) for k in ks])
        with np.errstate(divide="ignore"):
            logabs = np.log(np.abs(F)) + lgk[None, :] - ks[None, :] * math.log(sigma * lam)
        sup_y = logabs.max(axis=0)
        logG = (logM - ks * math.log(lam)) - (logM[j] - j * math.log(lam))
        gap = sup_y - logG
        Eeff = float(gap.max())
        kstar = int(gap.argmax())
        ystar = float(yg[int(logabs[:, kstar].argmax())])
        # Claim 1 in the rotated variable
        m = np.arange(K + 1)
        I = np.zeros(K + 1)
        for mm in range(0, (K - 1) // 2 + 1):
            I[2 * mm + 1] = math.exp(mm * math.log(nu) - logfact(mm)) / (2 * mm + 1) if nu > 0 else (1.0 if mm == 0 else 0.0)
        tau = K / (3.0 * lam * kp)  # scaling s = tau t
        Gs = lam * kp * I * tau ** m
        Fs = exp_series(Gs[None, :])[0]
        log_jfact_bj = math.log(Fs[j]) + logfact(j) - j * math.log(tau)
        claim1 = log_jfact_bj - j * math.log(lam * kp)
        Rj = kp * math.exp((claim1 - Eeff) / j)
        p(f"j={j:4d}: lambda={lam:10.2f}  E_eff={Eeff:8.4f} (k*={kstar}, k*/j={kstar / j:.3f}, y*={ystar:.3f})  "
          f"E_eff<=E: {Eeff <= E_claim}  log[j! b_j/(lambda kappa')^j]={claim1:7.4f} (>=0: {claim1 >= -1e-9})  R_j>={Rj:.4f}")


if __name__ == "__main__":
    E = math.e
    js = [10, 20, 40, 80, 120, 160]
    run("j^2", lambda j: j ** 2, 0.25, 1.1, js)
    run("j^1.5", lambda j: j ** 1.5, 0.25, 1.1, js)
    run("j log^2(j+e)", lambda j: j * np.log(j + E) ** 2, 0.25, 1.1, js)
    run("j log(j+e)", lambda j: j * np.log(j + E), 0.25, 1.1, js)
    run("j log(j+e)", lambda j: j * np.log(j + E), 0.1, 1.3, js)
    p("Cross-check against code_A/results_lemma45.txt (setting of constructor_A.md section 4.11: kappa' = 1.4, nu = 4,")
    p("max theta' = 0.990; reported E_eff = 0.75, 1.15, 1.64, 2.29, 2.77, 3.16 and R_j = 1.384, ..., 1.406):")
    run("j log(j+e)", lambda j: j * np.log(j + E), 0.01, 1.4, js, nu=4.0)
    with open(__file__.replace(".py", "_out.txt"), "w") as fh:
        fh.write("\n".join(out) + "\n")
