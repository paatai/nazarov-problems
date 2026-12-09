"""Auditor 2 (version 3): end-to-end finite-model test of Theorem 1.6 and of the chain in its proof.

Model: n signs xi_0..xi_{n-1} (all 2^n patterns, equal weight), f = sum_k a_k xi_k e(k theta), k = 0..n-1,
E = Omega_1 x G with Omega_1 a random event and G a random finite union of arcs (Gram matrices computed in
closed form, no quadrature).  The constant A of Nazarov's Turan lemma is not known explicitly, so the
end-to-end bound is tested in its A-free form, which is what the proof actually shows:

    int_E |f-b|^2 >= (p/2) int_G F >= (p/2) tau_{d+2}(G) int_0^1 F >= (p^2/10) tau_{d+2}(G) ||f||^2,

where d = d_{Omega_1} and tau_m(G) = min over m-element sets S of frequencies of the smallest eigenvalue of the
Gram matrix (int_G e((k-l)theta))_{k,l in S} (the best constant in int_G |q|^2 >= tau int_0^1 |q|^2 for
q with frequencies in S).  Lemma 10.1 plus Theorem 2.6 replaces tau_{d+2}(G) by (g/A)^{2d+3}.

(f, b) is optimized adversarially: for fixed a the optimal random constant is b(omega) = clip(mean_G f(omega,.),
||f||/20) pointwise; for fixed b the optimal unit vector a solves a trust-region problem on the sphere.
Alternating these two steps decreases the objective; several restarts per instance.

Also checked at the optimizer: dim V~ <= d + 1, identity (10.2), sandwich (10.3), int_0^1 F >= p/5.
Single-threaded numpy.  Run:  OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 thm16_model.py
"""
import itertools
import math
import sys

import numpy as np

rng = np.random.default_rng(91807)
KAPPA = 1 / 20


def arcs_gram(arcs, n):
    """Gamma[k,l] = int_G e((k-l) theta) dtheta and u_k = int_G e(k theta) dtheta for G = union of arcs."""
    diff = np.subtract.outer(np.arange(n), np.arange(n))
    Gam = np.zeros((n, n), dtype=complex)
    u = np.zeros(n, dtype=complex)
    g = 0.0
    for (s, t) in arcs:
        g += t - s
        with np.errstate(divide="ignore", invalid="ignore"):
            blk = (np.exp(2j * np.pi * diff * t) - np.exp(2j * np.pi * diff * s)) / (2j * np.pi * diff)
        blk[diff == 0] = t - s
        Gam += blk
        k = np.arange(n)
        with np.errstate(divide="ignore", invalid="ignore"):
            uk = (np.exp(2j * np.pi * k * t) - np.exp(2j * np.pi * k * s)) / (2j * np.pi * k)
        uk[0] = t - s
        u += uk
    # x^* Gam x = int_G |sum_k x_k e(k theta)|^2 needs Gam[k,l] = int_G e((l-k) theta)
    return np.conj(Gam), u, g


def random_arcs():
    m = int(rng.integers(1, 4))
    pts = np.sort(rng.random(2 * m))
    arcs = [(pts[2 * i], pts[2 * i] + (pts[2 * i + 1] - pts[2 * i]) * rng.uniform(0.02, 1.0)) for i in range(m)]
    return arcs


def tau_m(Gam, m):
    n = Gam.shape[0]
    m = min(m, n)
    best = np.inf
    for S in itertools.combinations(range(n), m):
        best = min(best, np.linalg.eigvalsh(Gam[np.ix_(S, S)])[0])
    return max(best, 0.0)


def sphere_min(M, v):
    """min over ||a|| = 1 of a^* M a - 2 Re(a^* v), M Hermitian PSD."""
    w, U = np.linalg.eigh(M)
    vt = U.conj().T @ v
    if np.linalg.norm(vt) < 1e-15:
        return U[:, 0]
    # a = (M - lam)^{-1} v with lam < w[0] and ||a|| = 1; ||a(lam)|| is increasing in lam on (-inf, w0)
    tol = 1e-12 * max(1.0, abs(w[-1]))
    deg = w <= w[0] + tol
    if np.linalg.norm(vt[deg]) < 1e-13:
        # hard case: v has no component on the bottom eigenspace
        part = np.zeros_like(vt)
        part[~deg] = vt[~deg] / (w[~deg] - w[0])
        r = np.linalg.norm(part)
        if r <= 1:
            part[np.argmax(deg)] = math.sqrt(1 - r * r)
            return U @ part
    lo, hi = w[0] - np.linalg.norm(v) - 1.0, w[0]
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid >= w[0]:
            break
        nrm = np.linalg.norm(vt / (w - mid))
        if nrm > 1:
            hi = mid
        else:
            lo = mid
    lam = lo
    a = U @ (vt / (w - lam))
    return a / np.linalg.norm(a)


def objective(a, b, X, mask, Gam, u, g, w):
    """int_E |f-b|^2 with f = sum a_k xi_k e(k theta)."""
    xs = X * a[None, :]                     # rows: x_omega = a o omega
    quad = np.real(np.einsum("ij,jk,ik->i", xs.conj(), Gam, xs))
    lin = xs @ u                            # int_G f(omega, .)
    val = quad - 2 * np.real(np.conj(b) * lin) + g * np.abs(b) ** 2
    return np.sum(w * mask * val)


def best_b(a, X, u, g):
    m = (X * a[None, :]) @ u / g
    r = np.linalg.norm(a) * KAPPA
    absm = np.abs(m)
    scale = np.where(absm > r, r / np.maximum(absm, 1e-300), 1.0)
    return m * scale


def best_a(b, X, mask, Gam, u, w):
    n = X.shape[1]
    M = np.zeros((n, n), dtype=complex)
    v = np.zeros(n, dtype=complex)
    for i in np.nonzero(mask)[0]:
        D = X[i]
        M += w[i] * (D[:, None] * Gam * D[None, :])
        v += w[i] * D * np.conj(u) * b[i]
    return sphere_min(M, v)


def run(ntrials=400):
    worst = np.inf
    viol = 0
    dimviol = sandviol = idviol = avgviol = quadviol = 0
    rows = []
    for trial in range(ntrials):
        n = int(rng.integers(2, 6))
        X = np.array(list(itertools.product([1.0, -1.0], repeat=n)))
        Np = X.shape[0]
        w = np.full(Np, 1.0 / Np)
        mode = trial % 3
        if mode == 0:     # random event
            mask = rng.random(Np) < rng.uniform(0.05, 0.6)
        elif mode == 1:   # an atom of s signs
            s = int(rng.integers(1, n + 1))
            J = rng.choice(n, size=s, replace=False)
            eps = rng.choice([-1.0, 1.0], size=s)
            mask = np.all(X[:, J] == eps[None, :], axis=1)
        else:             # an event defined by a quadratic condition (correlated signs)
            mask = (X[:, 0] * X[:, 1 % n] + X[:, -1] > 0)
        if not mask.any():
            mask[int(rng.integers(Np))] = True
        p = mask.mean()
        arcs = random_arcs()
        Gam, u, g = arcs_gram(arcs, n)
        S1 = (X * (w * mask)[:, None]).T @ X
        d = int(np.sum(np.linalg.eigvalsh(S1) < p / 2 - 1e-12))
        tau = tau_m(Gam, d + 2)
        LB = p * p / 10 * tau
        best = np.inf
        best_ab = None
        for rs in range(6):
            if rs == 0:
                b = np.zeros(Np, dtype=complex)
            elif rs == 1:
                b = KAPPA * X[:, int(rng.integers(n))] * np.exp(2j * np.pi * rng.random())
            else:
                b = KAPPA * np.exp(2j * np.pi * rng.random(Np)) * rng.random(Np)
            a = best_a(b, X, mask, Gam, u, w)
            for _ in range(60):
                b = best_b(a, X, u, g)
                a = best_a(b, X, mask, Gam, u, w)
            b = best_b(a, X, u, g)
            val = objective(a, b, X, mask, Gam, u, g, w)
            if val < best:
                best, best_ab = val, (a.copy(), b.copy())
        ratio = best / LB if LB > 0 else np.inf
        worst = min(worst, ratio)
        if best < LB * (1 - 1e-9):
            viol += 1
        # chain at the optimizer
        a, b = best_ab
        # closed-form objective versus midpoint quadrature over the arcs
        quad_val = 0.0
        for (s_, t_) in arcs:
            K = 20000
            th = s_ + (np.arange(K) + 0.5) * (t_ - s_) / K
            fv = (X * a[None, :]) @ np.exp(2j * np.pi * np.outer(np.arange(n), th))
            quad_val += np.sum((w * mask)[:, None] * np.abs(fv - b[:, None]) ** 2) * (t_ - s_) / K
        if best < -1e-13 or abs(quad_val - best) > 1e-6 * max(best, 1e-4):
            quadviol += 1
        bp = b / KAPPA
        Psi = np.column_stack([X, -bp]) * (mask * np.sqrt(w))[:, None]
        St = Psi.conj().T @ Psi
        ev, U = np.linalg.eigh(St)
        low = ev < p / 2 - 1e-12
        if low.sum() > d + 1:
            dimviol += 1
        P = U[:, ~low] @ U[:, ~low].conj().T
        Mgrid = 8 * n + 8
        Fs = []
        for t in np.arange(Mgrid) / Mgrid:
            x = np.concatenate([a * np.exp(2j * np.pi * np.arange(n) * t), [KAPPA]])
            q = np.real(x.conj() @ St @ x)
            direct = np.sum(w * mask * np.abs(X @ (a * np.exp(2j * np.pi * np.arange(n) * t)) - b) ** 2)
            if abs(q - direct) > 1e-10:
                idviol += 1
            F = np.linalg.norm(P @ x) ** 2
            if not (p / 2 * F <= q + 1e-12 and q <= p / 2 * (1 + KAPPA ** 2) + 2 * F + 1e-12):
                sandviol += 1
            Fs.append(F)
        if np.mean(Fs) < p / 5 - 1e-12:
            avgviol += 1
        rows.append((n, round(p, 4), d, round(g, 4), tau, best, ratio))
    return worst, viol, dimviol, sandviol, idviol, avgviol, quadviol, rows


if __name__ == "__main__":
    worst, viol, dimviol, sandviol, idviol, avgviol, quadviol, rows = run()
    ok = viol == 0 and dimviol == 0 and sandviol == 0 and idviol == 0 and avgviol == 0 and quadviol == 0
    print("instances: %d" % len(rows))
    print("objective negative or closed form != midpoint quadrature (tolerance 1e-6 max(value, 1e-4)): %d" % quadviol)
    print("min over instances of  min_(f,b) int_E|f-b|^2/||f||^2  /  (p^2/10) tau_{d+2}(G)  = %.4f" % worst)
    print("violations of the A-free end-to-end bound: %d" % viol)
    print("dim V~ > d+1: %d;  (10.2) failures: %d;  (10.3) failures: %d;  int F < p/5: %d" % (dimviol, idviol, sandviol, avgviol))
    rows.sort(key=lambda r: r[-1])
    print("five tightest instances (n, p, d, g, tau_{d+2}, min ratio, min ratio / bound):")
    for r in rows[:5]:
        print("   n=%d p=%.4f d=%d g=%.4f tau=%.3e min=%.3e ratio=%.3f" % r)
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
