# Curated by Paata Ivanisvili
"""Numerical sanity checks for blind_reconstruction_A.md (not used in any proof).

Part 1 (n = 1, discrete measures with common atoms, no truncation is active):
  r1 = A2cal / N                    (Lemma 1: bounded for non-degenerate kernels)
  r2 = B_1 / (T_local + A2cal)      (Proposition 5: bounded for all kernels)
  r3 = N / (A2cal + T_local + T_local^t)   (Theorem B; conditional on (H))
  Random multi-scale measures, followed by a hill climb on the log-weights.

Part 2 (Theorem D2, n = 1): lambda^{1/2} * sup over intervals R, polynomials p of
  degree <= d and truncations (a,b) of |int_R sin(lam y) Phi p dy| / ||p||_{L^2(R)}.
"""
import sys
import numpy as np

rng = np.random.default_rng(20261221)


# ---------------------------------------------------------------- kernels, n = 1
def k_rot(d):
    """m = 2, direction rotates with log|x-y|; |k| = 1/|x-y|."""
    t = np.abs(d)
    return np.stack([np.cos(3 * np.log(t)) / t, np.sin(3 * np.log(t)) / t])


def k_hilbert(d):
    return np.stack([1.0 / d])


def k_pos(d):
    return np.stack([1.0 / np.abs(d)])


def _g_flat(t):
    """Non-degenerate, but the derivative vanishes on every second dyadic shell."""
    s = np.log2(t) / 2.0
    i = np.floor(s)
    f = 2 * (s - i)                       # f in [0,2): flat for f in [0,1], falling after
    u = np.clip(f - 1, 0, 1)
    u = u * u * (3 - 2 * u)
    return 2.0 ** (-2 * (i + u))


def k_flat(d):
    return np.stack([np.sign(d) * _g_flat(np.abs(d))])


KERNELS = {"rotating (m=2)": k_rot, "hilbert": k_hilbert, "positive": k_pos, "flat pieces": k_flat}


def kernel_matrix(k, x):
    d = x[:, None] - x[None, :]
    np.fill_diagonal(d, 1.0)
    K = k(d)
    for i in range(K.shape[0]):
        np.fill_diagonal(K[i], 0.0)
    return K


def norm_op(K, s, w):
    M = np.concatenate([np.sqrt(w)[:, None] * Ki * np.sqrt(s)[None, :] for Ki in K], axis=0)
    return np.linalg.norm(M, 2)


def one_tailed(x, s, w):
    """sup_Q w(Q) int_{R\\Q} (l(Q)+|y-c_Q|)^{-2} ds; the best Q is the hull of its atoms."""
    J, best = len(x), 0.0
    cw = np.concatenate([[0], np.cumsum(w)])
    for i in range(J):
        for j in range(i, J):
            l, c = x[j] - x[i], 0.5 * (x[i] + x[j])
            out = np.r_[0:i, j + 1:J]
            if len(out):
                best = max(best, (cw[j + 1] - cw[i]) * np.sum(s[out] / (l + np.abs(x[out] - c)) ** 2))
    return best


def tests(K, x, s, w):
    """(local indicator test, global affine test B_1)"""
    J = len(x)
    tl, b1 = 0.0, 0.0
    for i in range(J):
        acc0 = np.zeros((K.shape[0], J))
        acc1 = np.zeros((K.shape[0], J))
        c = x[i]
        S = np.zeros((2, 2))
        for j in range(i, J):
            acc0 += K[:, :, j] * s[j]
            acc1 += K[:, :, j] * s[j] * (x[j] - c)
            S += s[j] * np.array([[1, x[j] - c], [x[j] - c, (x[j] - c) ** 2]])
            loc = np.sum(w[i:j + 1] * np.sum(acc0[:, i:j + 1] ** 2, axis=0))
            tl = max(tl, loc / S[0, 0])
            W = np.array([[np.sum(w * np.sum(acc0 * acc0, 0)), np.sum(w * np.sum(acc0 * acc1, 0))],
                          [0, np.sum(w * np.sum(acc1 * acc1, 0))]])
            W[1, 0] = W[0, 1]
            if j == i:
                b1 = max(b1, W[0, 0] / S[0, 0])
            else:
                # generalized eigenvalue of (W,S) after diagonal scaling
                D = np.diag(1 / np.sqrt(np.diag(S)))
                Ss, Ws = D @ S @ D, D @ W @ D
                ev, U = np.linalg.eigh(Ss)
                if ev[0] > 1e-9:
                    R = U / np.sqrt(ev)
                    b1 = max(b1, np.linalg.eigvalsh(R.T @ Ws @ R)[-1])
                else:
                    b1 = max(b1, W[0, 0] / S[0, 0])
    return np.sqrt(tl), np.sqrt(b1)


def ratios(k, x, ls, lw):
    s, w = np.exp(ls), np.exp(lw)
    K = kernel_matrix(k, x)
    Kt = np.transpose(K, (0, 2, 1))
    N = norm_op(K, s, w)
    A2 = np.sqrt(one_tailed(x, s, w)) + np.sqrt(one_tailed(x, w, s))
    tl, b1 = tests(K, x, s, w)
    tlt, _ = tests(Kt, x, w, s)
    return A2 / N, b1 / (tl + A2), N / (A2 + tl + tlt)


def positions(kind, J):
    if kind == "uniform":
        return np.sort(rng.random(J))
    if kind == "one-sided dyadic":
        return np.sort(2.0 ** (-np.arange(J) * 0.7) * (1 + 0.2 * rng.random(J)))
    e = 2.0 ** (-np.arange(J) * 0.45) * (1 + 0.2 * rng.random(J))
    return np.sort(e * np.where(rng.random(J) < 0.5, -1, 1))


def part1(J=14, samples=12, climb=120):
    print("Part 1: n = 1, %d common atoms; maxima over %d random starts + %d climbing steps each"
          % (J, samples, climb))
    print("%-16s %14s %22s %26s" % ("kernel", "A2cal/N", "B_1/(T+A2cal)", "N/(A2cal+T+T^t)"))
    for name, k in KERNELS.items():
        best = np.zeros(3)
        for q in range(samples):
            kind = ["uniform", "one-sided dyadic", "two-sided dyadic"][q % 3]
            x = positions(kind, J)
            t = np.log(np.abs(x - np.median(x)) + 1e-3)
            ls = rng.normal(0, 3, J) - rng.uniform(0, 3) * t
            lw = rng.normal(0, 3, J) + rng.uniform(0, 3) * t
            target = q % 2 + (1 if q % 4 == 3 else 0)     # which ratio is climbed: 0, 1 or 2
            r = np.array(ratios(k, x, ls, lw))
            best = np.maximum(best, r)
            for _ in range(climb):
                ls2 = ls + rng.normal(0, 1, J) * (rng.random(J) < 0.3)
                lw2 = lw + rng.normal(0, 1, J) * (rng.random(J) < 0.3)
                r2 = np.array(ratios(k, x, ls2, lw2))
                best = np.maximum(best, r2)
                if r2[target] > r[target]:
                    ls, lw, r = ls2, lw2, r2
        print("%-16s %14.3f %22.3f %26.3f" % (name, *best))
        sys.stdout.flush()


# ------------------------------------------------------------------------ Part 2
def step(t):
    t = np.clip(t, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        a = np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0)
        b = np.where(t < 1, np.exp(-1 / np.maximum(1 - t, 1e-300)), 0)
    return a / (a + b)


def chi(t):
    return step(t - 1)


H = 0.25


def psi(y):
    u = np.abs(y) / H
    return np.where(u < 1, np.exp(1 - 1 / np.maximum(1 - u * u, 1e-300)), 0)


def part2(d=3):
    print("Part 2: D2, n = 1, polynomials of degree <= %d; block E = [-1/4,1/4], F = 2 + E" % d)
    print("%8s %26s %30s" % ("lambda", "sup test ratio * lam^{1/2}", "norm ratio (sqrt(alpha beta))"))
    taus = [(1e-3, 1e3)] + [(a, b) for a in (0.7, 0.9, 1.1, 1.5, 1.9) for b in (2.0, 2.3, 3.0, 4.5, 50.0) if a < b]
    leg = [np.polynomial.legendre.Legendre.basis(i) for i in range(d + 1)]
    for e in range(4, 13):
        lam = 2.0 ** e
        nodes, wts = np.polynomial.legendre.leggauss(int(60 + lam * 0.4))
        best = 0.0
        for r in [0.5, 0.35, 0.2, 0.1, 0.05] + [c / lam for c in (0.5, 1, 2, 3, 5, 9)]:
            if r > 2 * H:
                continue
            for pos in np.linspace(-H, H - r, 6):
                y = pos + r * (nodes + 1) / 2                  # local variable, true y is 2 + y
                P = np.stack([np.sqrt((2 * i + 1) / r) * L(nodes) for i, L in enumerate(leg)])
                base = np.sin(lam * (y + 2)) * psi(y) * wts * r / 2
                for (a, b) in taus:
                    for x in (-0.2, 0.0, 0.2):
                        dist = np.abs(x - (y + 2))
                        v = P @ (base * chi(dist / a) * chi(b / dist))
                        best = max(best, np.sqrt(np.sum(v * v)))
        g = np.linspace(-H, H, int(40 * lam) + 2001)
        al = np.trapezoid(np.sin(lam * g) ** 2 * psi(g) ** 2, g)
        be = np.trapezoid(np.sin(lam * (g + 2)) ** 2 * psi(g) ** 2, g)
        print("%8d %26.4f %30.4f" % (lam, best * np.sqrt(lam), np.sqrt(al * be)))
        sys.stdout.flush()


if __name__ == "__main__":
    part1()
    part2()
