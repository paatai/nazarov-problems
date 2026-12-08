"""Numerical evidence for blind_reconstruction_L2.md (evidence only, not proof).

Part A (L-B6): exact grid model of E_SC (grid unit d_{L+1}); min over all lattice steps t in d_{j+1}Z cap (0, d_j/(4n)]
    of mu(E_t)/mu, against the proved lower bound 1 - c_j n t / mu(W_j); and the non-lattice step t* = d_L/(n+1).
Part B (L-B8(b) and the chain): exhaustive check of the jump lemma; construction of J_j, H^(j), A_j and check of
    H^(j) + m T_j subset A_{j-1} (0 < |m| <= n) and J_L subset A_L; |C_L|/|I|.
Part C (L-B10): sup over the unit circle of |P(w^K)| / |q(w)| against (2K)^d for random and adversarial unit vectors a.
Part D (L-B8(a)): the counterexample with n+1 frequencies; worst ratio |u_0|^2 / sum_{0<|j|<=n} |u_j|^2 with n frequencies.
Part E (assembly): trigonometric polynomials with spectrum in a Sidon set, adversarial for the hole set H^(j): check
    int_{H^(j)} |f|^2 <= (d+1) (||G_j||^2 + d int_{A_{j-1}} |f|^2) and ||G_j|| <= 8^d kappa_j.
Single-threaded.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import itertools
import math
import numpy as np
import scipy.linalg as sla


# ---------------------------------------------------------------- grid model

def cheese(n_rho, Q, L, M, inv_d1):
    """rho = 1/n_rho. Grid unit d_{L+1} = d_1 / Q^L. Returns dict of boolean masks and sizes."""
    D = [None] + [Q ** (L + 1 - j) for j in range(1, L + 2)]  # D[j] = d_j / d_{L+1}, D[L+1] = 1
    G = inv_d1 * D[1]  # number of grid cells in [0, 1)
    x = np.arange(G, dtype=np.int64)
    I = x < M * D[1]
    P = [None]
    for j in range(1, L + 1):
        lo, hi = D[j] * (n_rho - 1), D[j] * (n_rho + 1)
        assert lo % (2 * n_rho) == 0 and hi % (2 * n_rho) == 0
        r = x % D[j]
        P.append(~((r >= lo // (2 * n_rho)) & (r < hi // (2 * n_rho))))
    W = [I.copy()]
    for j in range(1, L + 1):
        W.append(W[-1] & P[j])
    Pgt = [None] * (L + 1)
    for j in range(L + 1):
        m = np.ones(G, dtype=bool)
        for i in range(j + 1, L + 1):
            m &= P[i]
        Pgt[j] = m
    return dict(D=D, G=G, I=I, P=P, W=W, Pgt=Pgt, E=W[L], M=M, L=L, Q=Q, n_rho=n_rho)


def shift_set(E, n, t):
    Et = E.copy()
    for k in range(1, n + 1):
        Et &= np.roll(E, -k * t)  # E - kt = {x: x + kt in E}
    return Et


def n_components(mask):
    m = mask.astype(np.int8)
    return int(np.sum((m[1:] == 1) & (m[:-1] == 0)) + (m[0] == 1))


def partA(out):
    out.append("Part A (L-B6): min over lattice t of mu(E_t)/mu  [proved lower bound in brackets]")
    cases = [  # (n, n_rho, Q, L, M, 1/d_1)
        (8, 9, 36, 2, 8, 16), (8, 9, 144, 2, 8, 16), (8, 9, 36, 3, 8, 16),
        (8, 9, 72, 2, 3, 4),   # stress: d_1 / mu close to 1/2
        (10, 11, 44, 2, 8, 16), (8, 12, 48, 2, 8, 16),
    ]
    for (n, n_rho, Q, L, M, inv_d1) in cases:
        S = cheese(n_rho, Q, L, M, inv_d1)
        D, G, E = S["D"], S["G"], S["E"]
        mu = E.sum() / G
        d1 = 1 / inv_d1
        line = f"  n={n} rho=1/{n_rho} Q={Q} L={L} M={M} d1=1/{inv_d1}: mu={mu:.4f}, d1/mu={d1/mu:.3f};"
        for j in range(1, L + 1):
            step = D[j + 1]
            tmax = D[j] // (4 * n)  # t <= d_j/(4n) in grid units
            ts = list(range(step, tmax + 1, step))
            cj = n_components(S["W"][j])
            muWj = S["W"][j].sum()
            worst, worst_lb = 1.0, None
            for t in ts:
                r = shift_set(E, n, t).sum() / E.sum()
                lb = 1 - cj * n * t / muWj
                assert r >= lb - 1e-12, (r, lb)
                if r < worst:
                    worst, worst_lb = r, lb
            line += f" j={j}: {len(ts)} steps, min {worst:.4f} [{worst_lb:.4f}]"
        out.append(line)
        if (Q % (n + 1)) == 0 and n_rho == n + 1:
            tstar = D[L] // (n + 1)
            out.append(f"      non-lattice t* = d_L/(n+1) (allowed size for j=1): mu(E_t*)/mu = {shift_set(E, n, tstar).sum()/E.sum():.4f}")


# ---------------------------------------------------------------- jump lemma and chain

def jump_ok(Q, rhoQ, n, s):
    B = set(range(rhoQ))  # block {0,...,rhoQ-1}; translation invariance covers all blocks
    for b in range(Q):
        Bb = {(b + r) % Q for r in B}
        for N0 in Bb:
            for j in range(-n, n + 1):
                if j == 0:
                    continue
                if (N0 + j * s) % Q in Bb or abs(j * s) >= Q:
                    return False
    return True


def partB(out):
    out.append("Part B (L-B8(b) jump lemma, exhaustive; chain A_j)")
    for (n, Q, rhoQ) in [(8, 36, 4), (8, 72, 8), (8, 108, 8), (10, 44, 4), (5, 60, 8), (3, 40, 4)]:
        smin, smax = rhoQ, ((Q - rhoQ) // n)
        ok = all(jump_ok(Q, rhoQ, n, s) for s in range(smin, smax + 1)) if smin <= smax else None
        out.append(f"  n={n} Q={Q} rhoQ={rhoQ} (rho(n+1)={rhoQ*(n+1)/Q:.3f}): s in [{smin},{smax}]: all ok = {ok}")
    # necessity of rho <= 1/(n+1): s = rho Q with rho slightly above 1/(n+1)
    n, Q, rhoQ = 8, 35, 4
    out.append(f"  rho(n+1) = {rhoQ*(n+1)/Q:.3f} > 1: s = rhoQ = {rhoQ} ok = {jump_ok(Q, rhoQ, n, rhoQ)} (expected False)")
    for (n, n_rho, Q, L, M, inv_d1) in [(8, 9, 36, 2, 8, 16), (8, 9, 36, 3, 8, 16), (10, 11, 44, 2, 8, 16), (8, 12, 48, 3, 8, 16)]:
        S = cheese(n_rho, Q, L, M, inv_d1)
        D, G, E, P, Pgt = S["D"], S["G"], S["E"], S["P"], S["Pgt"]
        rhoQ = Q // n_rho
        A = E.copy()
        x = np.arange(G)
        alpha, beta = 0, M * D[1]
        allok = True
        for j in range(1, L + 1):
            Jprev = (x >= alpha) & (x < beta)
            alpha, beta = alpha + D[j], beta - D[j]
            J = (x >= alpha) & (x < beta)
            H = J & ~P[j] & Pgt[j]
            T = rhoQ * D[j + 1]
            for m in range(-n, n + 1):
                if m == 0:
                    continue
                Hs = np.roll(H, m * T)  # H + mT
                if np.any(Hs & ~(A & Jprev & P[j] & Pgt[j])):
                    allok = False
            A = A | H
            if np.any(J & Pgt[j] & ~A):
                allok = False
        CL = (x >= alpha) & (x < beta)
        out.append(f"  chain n={n} rho=1/{n_rho} Q={Q} L={L}: inclusions hold = {allok}; C_L subset A_L = {not np.any(CL & ~A)}; "
                   f"|C_L|/|I| = {CL.sum()/(M*D[1]):.4f}; mu(A_L)/|I| = {A.sum()/(M*D[1]):.4f}")


# ---------------------------------------------------------------- root reflection

def reflect(a, K):
    """Unit a in C^{n+1}, q(w) = sum a_k w^k. Returns (d, B, alpha') with P(W) = prod (W - v_i^K) = sum B_k W^k."""
    a = np.asarray(a, dtype=complex)
    d = max(k for k in range(len(a)) if abs(a[k]) > 0)
    if d == 0:
        return 0, np.array([1.0 + 0j]), abs(a[0])
    roots = np.roots(a[: d + 1][::-1])
    v = np.where(np.abs(roots) <= 1, roots, 1 / np.conj(roots))
    alpha = abs(a[d]) * np.prod(np.maximum(np.abs(roots), 1.0))
    B = np.poly(v ** K)[::-1]  # increasing powers, B[d] = 1
    return d, B, alpha


def partC(out, rng):
    out.append("Part C (L-B10): max_w |P(w^K)|/|q(w)| / (2K)^d  (must be <= 1); min |alpha'| 2^d (must be >= 1)")
    theta = np.linspace(0, 1, 20001, endpoint=False)
    w = np.exp(2j * np.pi * theta)
    for K in [2, 4, 7]:
        for n in [3, 8, 12]:
            worst, worst_alpha = 0.0, np.inf
            for trial in range(300):
                kind = trial % 4
                if kind == 0:
                    a = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
                else:
                    if kind == 1:   # roots near the circle
                        r = np.exp(2j * np.pi * rng.random(n)) * (1 + 1e-3 * rng.normal(size=n))
                    elif kind == 2:  # mixture of large and tiny roots
                        r = np.exp(2j * np.pi * rng.random(n)) * np.exp(3 * rng.normal(size=n))
                    else:            # clustered roots
                        r = np.exp(2j * np.pi * (0.1 + 0.01 * rng.random(n)))
                    a = np.poly(r)[::-1]
                a = a / np.linalg.norm(a)
                d, B, alpha = reflect(a, K)
                qv = np.polyval(a[::-1], w)
                Pv = np.polyval(B[::-1], w ** K)
                mask = np.abs(qv) > 1e-9
                ratio = np.max(np.abs(Pv[mask]) / np.abs(qv[mask])) / (2 * K) ** d
                worst = max(worst, ratio)
                worst_alpha = min(worst_alpha, alpha * 2 ** d)
            out.append(f"  K={K} n={n}: worst ratio/(2K)^d = {worst:.3e}, min |alpha'|2^d = {worst_alpha:.3f}")


# ---------------------------------------------------------------- L-B8(a)

def partD(out, rng):
    out.append("Part D (L-B8(a))")
    for n in [2, 5, 8]:
        s, N0 = 3, 0
        lam = np.arange(n + 1) / ((n + 1) * s)
        u = np.array([np.mean(np.exp(2j * np.pi * lam * (N0 + j * s))) for j in range(-n, n + 1)])
        out.append(f"  n+1={n+1} frequencies, p(x) = mean_i exp(2 pi i i x/((n+1)s)): |p(N0)| = {abs(u[n]):.3f}, "
                   f"max_{{j!=0}} |p(N0+js)| = {np.max(np.abs(np.delete(u, n))):.1e}  -> (a) fails")
    for n in [2, 3, 5, 8]:
        best = 0.0
        js = np.array([j for j in range(-n, n + 1) if j != 0])
        for trial in range(4000):
            if trial % 2 == 0:
                z = np.exp(2j * np.pi * rng.random(n))
            else:  # near-equispaced nodes, the extremal configuration for n+1 nodes
                z = np.exp(2j * np.pi * (np.arange(n) / (n + 1) + 0.02 * rng.normal(size=n)))
            V = z[None, :] ** js[:, None]
            Gm = V.conj().T @ V
            one = np.ones(n)
            try:
                val = float(np.real(one @ np.linalg.solve(Gm, one)))
            except np.linalg.LinAlgError:
                continue
            best = max(best, val)
        out.append(f"  n={n} frequencies: max found of |u_0|^2/sum_{{0<|j|<=n}}|u_j|^2 = {best:.4f} (claimed bound n = {n})")


# ---------------------------------------------------------------- end-to-end per-level inequality

def interval_gram(mask, lam):
    """int_A e^{2 pi i (lam_a - lam_b) x} dx for A = union of grid cells (exact)."""
    G = mask.size
    F = np.fft.fft(mask.astype(float))
    diff = lam[:, None] - lam[None, :]
    r = diff.astype(np.int64)
    S = np.conj(F[np.mod(r, G)])  # sum_{i in A} e^{2 pi i r i / G}
    with np.errstate(divide="ignore", invalid="ignore"):
        cellint = np.where(r == 0, 1.0 / G, (np.exp(2j * np.pi * r / G) - 1) / (2j * np.pi * r))
    return S * cellint


def sidon(p):
    return np.array([2 * p * k + (k * k) % p for k in range(p)], dtype=np.int64)


def partE(out, rng):
    out.append("Part E (assembly, adversarial f): ratio LHS/RHS of int_H|f|^2 <= (d+1)(||G||^2 + d S_{j-1}) and ||G||/(8^d kappa)")
    n, n_rho, Q, L, M, inv_d1 = 8, 9, 36, 2, 8, 16
    S = cheese(n_rho, Q, L, M, inv_d1)
    D, G, E, P, Pgt = S["D"], S["G"], S["E"], S["P"], S["Pgt"]
    rhoQ = Q // n_rho
    x = np.arange(G)
    for scale_name, scale in [("Sidon S_11 x 1", 1), ("Sidon S_11 x inv_d1", inv_d1), ("Sidon S_11 x inv_d1*Q/9", inv_d1 * Q // 9)]:
        lam = sidon(11) * scale
        A = E.copy()
        alpha, beta = 0, M * D[1]
        rep = []
        for j in range(1, L + 1):
            alpha, beta = alpha + D[j], beta - D[j]
            J = (x >= alpha) & (x < beta)
            H = J & ~P[j] & Pgt[j]
            GA, GH = interval_gram(A, lam), interval_gram(H, lam)
            # adversarial f: maximise int_H |f|^2 / int_A |f|^2
            GAr = GA + 1e-13 * np.trace(GA).real * np.eye(len(lam))
            evals, evecs = sla.eigh(GH, GAr)
            c = evecs[:, -1]
            c = c / np.linalg.norm(c)
            tj = (rhoQ // 4) * D[j + 1] / G  # t_j = rho d_j / 4 in [0,1) units
            T = 4 * tj
            ph = np.exp(2j * np.pi * lam * tj)
            Gam = np.array([[np.sum(np.abs(c) ** 2 * ph ** (k - l)) for l in range(n + 1)] for k in range(n + 1)])
            ev, V = np.linalg.eigh(Gam)
            a = np.conj(V[:, 0])  # ||sum_k a_k S_{kt} f||^2 = conj(a)^* Gam conj(a)
            a[np.abs(a) < 1e-14] = 0
            a = a / np.linalg.norm(a)
            kappa = math.sqrt(np.sum(np.abs(c) ** 2 * np.abs(np.polyval(a[::-1], ph)) ** 2))
            d, B, _ = reflect(a, 4)
            Gnorm = math.sqrt(np.sum(np.abs(c) ** 2 * np.abs(np.polyval(B[::-1], np.exp(2j * np.pi * lam * T))) ** 2))
            SA = float(np.real(c.conj() @ GA @ c))
            SH = float(np.real(c.conj() @ GH @ c))
            rhs = (d + 1) * (Gnorm ** 2 + d * SA)
            gk = f"||G||/(8^d kappa)={Gnorm/(8**d*kappa):.2e}" if kappa > 1e-9 else f"kappa~0 (exact dependence), ||G||={Gnorm:.1e}"
            rep.append(f"j={j}: d={d}, ratio={SH/rhs:.2e}, {gk}")
            A = A | H
        out.append(f"  {scale_name}: " + "; ".join(rep))


if __name__ == "__main__":
    rng = np.random.default_rng(20261208)
    out = []
    partA(out)
    partB(out)
    partC(out, rng)
    partD(out, rng)
    partE(out, rng)
    txt = "\n".join(out)
    print(txt)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.txt"), "w") as fh:
        fh.write(txt + "\n")
