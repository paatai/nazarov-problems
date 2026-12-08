"""Evidence for the H^2 estimates (T2) Lemma A, (T3) Lemma 2.5 + (T1), (T5) Lemma M.

Problem: maximize |c_N(h)| over h = sum_{k in idx} c_k z^k, idx = head U [N, L], subject to ||h||_2 <= 1 and
int_F |h|^2 dmu <= rho^2, F = union of arcs of total measure nu.  This is a truncation of the H^2 problem, so the value
is a LOWER bound for the true supremum; any of our upper bounds must dominate it.

Value: V^2 = min_{t in [0,1)} e^*((1-t)I + (t/rho^2)A)^{-1} e (S-procedure dual; exact for complex Hermitian forms),
and a feasible c is built from the minimizer (certified primal lower bound).  Single-threaded numpy/scipy."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize_scalar


def gram(idx, arcs):
    d = (idx[None, :] - idx[:, None]).astype(float)  # j - k
    A = np.zeros(d.shape, dtype=complex)
    for (t0, ell) in arcs:
        nz = d != 0
        A[~nz] += ell
        dd = d[nz]
        A[nz] += (np.exp(2j * np.pi * dd * (t0 + ell)) - np.exp(2j * np.pi * dd * t0)) / (2j * np.pi * dd)
    return (A + A.conj().T) / 2


def extremal(head, N, L, rho, arcs):
    idx = np.array(sorted(set(head)) + list(range(N, L + 1)))
    A = gram(idx, arcs)
    lam, U = np.linalg.eigh(A)
    lam = np.clip(lam, 0.0, None)
    e = np.zeros(len(idx), dtype=complex)
    e[list(idx).index(N)] = 1.0
    u2 = np.abs(U.conj().T @ e) ** 2

    def q(t):
        return float(np.sum(u2 / ((1 - t) + t * lam / rho ** 2)))

    res = minimize_scalar(q, bounds=(0.0, 1.0 - 1e-15), method="bounded", options={"xatol": 1e-14})
    t = res.x
    dual = np.sqrt(min(q(t), 1.0))
    w = (U.conj().T @ e) / ((1 - t) + t * lam / rho ** 2)
    c = U @ w
    n2 = float(np.real(np.vdot(c, c)))
    f2 = float(np.real(np.vdot(c, A @ c)))
    s = max(n2, f2 / rho ** 2)
    primal = abs(c[list(idx).index(N)]) / np.sqrt(s)
    return primal, dual


def bound_A(N, rho, nu):
    rs = np.linspace(0.01, 0.999, 2000)
    vals = -N * np.log(rs) + 0.5 * np.log(2 * (1 + rs) / (1 - rs)) + nu * (1 - rs) / (1 + rs) * np.log(rho)
    return float(np.exp(vals.min()))


def bound_naz(n, rho, nu):
    G = np.sqrt(2) * rho ** nu
    if G > 1:
        return np.inf
    return float(np.exp(n + n * np.log(1 + np.log(1 / G)) + np.log(G)))


def stages(head, N, eta):
    H = sorted(head)
    if not H:
        return 0
    k1 = H[0]
    H = [k - k1 for k in H]
    Ni = N - k1
    S = 0
    while H:
        S += 1
        rem = [k for k in H if k > (1 - eta) * Ni]
        M = rem[0] if rem else Ni
        H = [k - M for k in rem]
        Ni -= M
    return S


def bound_M(head, N, rho, nu):
    n = len(head)
    best = np.inf
    for eta in [0.5, 0.25, 0.1]:
        S = stages(head, N, eta)
        for th in [0.4, 0.2, 0.1, 0.05]:
            for sg in [0.5, 0.25, 0.1, 0.05]:
                ex = (1 - sg) * (nu - rho ** (2 * sg)) - th
                val = np.log(np.sqrt(2)) + n * np.log(44 * max(S, 1) / (eta * th)) + ex * np.log(rho)
                best = min(best, val)
    return float(np.exp(best))


def run(label, head, N, L, rho, arcs):
    nu = sum(l for _, l in arcs)
    p, d = extremal(head, N, L, rho, arcs)
    bA, bN, bM = bound_A(N, rho, nu), bound_naz(len(head), rho, nu), bound_M(head, N, rho, nu)
    ok = p <= min(bA, bN, bM) * (1 + 1e-9)
    print(f"{label:28s} n={len(head):3d} N={N:4d} S(1/2)={stages(head, N, 0.5):2d} rho={rho:.0e} "
          f"primal={p:.3e} dual={d:.3e} | A={bA:.2e} Naz={bN:.2e} M={bM:.2e} | all bounds hold: {ok}")


if __name__ == "__main__":
    arc = [(0.0, 0.5)]
    comb = [(j / 8, 1 / 16) for j in range(8)]
    for F, Fname in [(arc, "arc"), (comb, "8 arcs")]:
        print(f"--- F = {Fname}, measure 1/2 ---")
        for rho in [1e-3, 1e-6]:
            for N in [2, 4, 8, 16]:
                run(f"dense block [0,N)", list(range(N)), N, N + 160, rho, F)
            for n in [2, 4, 6]:
                N = 2 ** (n + 1)
                run(f"dyadic N-k_j=2^j", [N - 2 ** j for j in range(1, n + 1)], N, N + 160, rho, F)
            for n in [2, 4, 6]:
                N = 128
                run(f"single scale k_j<=N/2", [int(j * (N // 2) / max(n - 1, 1)) for j in range(n)], N, N + 160, rho, F)
            rng = np.random.default_rng(1)
            for n in [3, 6]:
                N = 200
                run(f"random sparse", sorted(rng.choice(N, n, replace=False).tolist()), N, N + 160, rho, F)
