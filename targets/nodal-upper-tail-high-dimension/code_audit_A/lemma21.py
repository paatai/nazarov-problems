# Curated by Paata Ivanisvili
# Hostile audit A: tests of Lemma 2.1 (trigonometric) and Lemma 2.2 (algebraic) of constructor_A.md.
# Own code. The two sides of the inequalities are compared for ALL thresholds eta at which a count jumps.
# (a) double precision, M = 1, 2, 3, adversarial node sets; (b) multiprecision, M = 1, 2, clustered nodes.
import sys
import numpy as np
import mpmath as mp

rng = np.random.default_rng(95)


def freq(t, M):
    a = np.arange(-t, t + 1)
    return np.stack(np.meshgrid(*[a] * M, indexing="ij"), -1).reshape(-1, M)


def sv_trig(Y, t):
    """singular values of L_t -> C^Y, basis e_beta orthonormal"""
    E = np.exp(1j * Y @ freq(t, Y.shape[1]).T)
    return np.linalg.svd(E, compute_uv=False)


def cheb(x, t):
    th = np.arccos(np.clip(x, -1, 1))
    b = np.arange(t + 1)
    return np.where(b > 0, np.sqrt(2), 1.0) * np.cos(np.multiply.outer(th, b))


def sv_alg(X, t):
    """singular values of P_t -> C^X, orthonormal basis prod sqrt2^{b_i>0} T_{b_i}(x_i)"""
    B = np.ones((len(X), 1))
    for i in range(X.shape[1]):
        B = np.einsum("ij,ik->ijk", B, cheb(X[:, i], t)).reshape(len(X), -1)
    return np.linalg.svd(B, compute_uv=False)


def compare(s_lo, s_hi, shift, floor=1e-11):
    """largest N_hi(shift * eta^2) / N_lo(eta) over all eta; N(eta) = #{s >= eta}.
    The quotient is largest just above a singular value of the low degree."""
    best = (0.0, None)
    cand = np.concatenate([s_lo * (1 + 1e-9), np.sqrt(s_hi / shift)])
    for eta in cand:
        if eta < 1e-6 or shift * eta ** 2 < floor * s_hi[0]:
            continue
        lo, hi = int((s_lo >= eta).sum()), int((s_hi >= shift * eta ** 2).sum())
        if hi == 0:
            continue
        q = np.inf if lo == 0 else hi / lo
        if q > best[0]:
            best = (q, (eta, lo, hi))
    return best


def node_sets(M, n):
    out = {}
    out["uniform"] = rng.uniform(-1, 1, (n, M))
    for eps in (1e-1, 1e-2, 1e-3, 1e-5):
        c = rng.uniform(-0.6, 0.6, M)
        out[f"cluster {eps:g}"] = c + eps * rng.uniform(-1, 1, (n, M))
    if M >= 2:
        x = rng.uniform(-1, 1, (n, M))
        for eps in (0.0, 1e-3, 1e-6):
            y = x.copy(); y[:, -1] = 0.3 * x[:, 0] + eps * rng.normal(size=n)
            out[f"hyperplane {eps:g}"] = y
            y = x.copy(); y[:, -1] = 2 * x[:, 0] ** 2 - 0.9 + eps * rng.normal(size=n)
            out[f"parabola {eps:g}"] = y
            y = x.copy(); y[:, 1:] = 0.2 + eps * rng.normal(size=(n, M - 1))
            out[f"line {eps:g}"] = y
            y = x.copy(); y[:, -1] = 0.9 * np.cos(5 * np.arccos(x[:, 0])) + eps * rng.normal(size=n)
            out[f"Chebyshev curve {eps:g}"] = y
        g = np.linspace(-0.95, 0.95, max(2, int(round(n ** (1 / M)))))
        out["grid"] = np.stack(np.meshgrid(*[g] * M, indexing="ij"), -1).reshape(-1, M)
        out["grid x 1e-3"] = 1e-3 * out["grid"] + 0.2
        k = max(2, n // 6)
        ctr = rng.uniform(-0.9, 0.9, (6, M))
        out["six clusters 1e-3"] = np.concatenate([c + 1e-3 * rng.normal(size=(k, M)) for c in ctr])
        # lower sets of different shapes, scaled (tensor grids over a staircase)
        st = np.array([(i, j) + (0,) * (M - 2) for i in range(12) for j in range(12) if (i + 1) * (j + 1) <= 12], float)
        out["staircase"] = np.clip(st / 12 * 1.8 - 0.9, -0.95, 0.95) + (1e-9 * rng.normal(size=st.shape))
    return {k: np.clip(v, -0.999, 0.999) for k, v in out.items()}


def part_a():
    worst1, worst2, viol = 0, 0, 0
    for M, ts, ns in ((1, (2, 4, 8, 16, 32), (5, 20, 60)), (2, (2, 4, 6, 8), (10, 40, 120)), (3, (2, 4), (30, 100))):
        for t in ts:
            b1 = 4 * (3 + 2 * np.log(t)) ** M
            b2 = 2 ** (M + 2) * (3 + 2 * np.log(t)) ** M
            w1, w2 = (0, ""), (0, "")
            for n in ns:
                for name, X in node_sets(M, n).items():
                    q = compare(sv_trig(np.pi * X, t), sv_trig(np.pi * X, 3 * t // 2), np.sqrt(2) * (t + 1) ** (M / 2))
                    if q[0] > w1[0]:
                        w1 = (q[0], f"{name}, n = {n}, (eta, N_t, N_3t/2) = {q[1]}")
                    q = compare(sv_alg(X, t), sv_alg(X, 3 * t // 2), 2 ** (2 * M + 1) * t ** (2.5 * M))
                    if q[0] > w2[0]:
                        w2 = (q[0], f"{name}, n = {n}, {q[1]}")
            viol += (w1[0] > b1) + (w2[0] > b2)
            worst1, worst2 = max(worst1, w1[0] / b1), max(worst2, w2[0] / b2)
            print(f"M = {M}, t = {t}: Lemma 2.1: largest quotient {w1[0]:.3f} (bound {b1:.0f}; {w1[1]});  Lemma 2.2: {w2[0]:.3f} (bound {b2:.0f}; {w2[1]})", flush=True)
    print("violations:", viol, " largest quotient / bound:", round(worst1, 4), round(worst2, 4))


def mp_sv(A):
    """singular values of an mp matrix through the eigenvalues of the smaller Gram matrix"""
    G = A * A.H if A.rows <= A.cols else A.H * A
    e = mp.eigh(G, eigvals_only=True)
    return sorted((mp.sqrt(max(x, mp.mpf(0))) for x in e), reverse=True)


def part_b():
    """clustered nodes with multiprecision: thresholds down to 1e-60"""
    mp.mp.dps = 160
    worst = 0
    for M, t, n, eps in ((1, 6, 12, "1e-3"), (1, 6, 12, "1e-8"), (1, 10, 18, "0.05"), (2, 2, 14, "1e-4"), (2, 2, 14, "1e-9"), (2, 4, 16, "1e-3")):
        c = rng.uniform(-0.5, 0.5, M)
        Y = [[mp.mpf(float(c[i])) + mp.mpf(eps) * mp.mpf(float(rng.uniform(-1, 1))) for i in range(M)] for _ in range(n)]

        def ev(d):
            f = freq(d, M)
            A = mp.matrix(n, len(f))
            for i in range(n):
                p = [[mp.expj(k * Y[i][r]) for k in range(-d, d + 1)] for r in range(M)]
                for j, b in enumerate(f):
                    z = mp.mpc(1)
                    for r in range(M):
                        z *= p[r][int(b[r]) + d]
                    A[i, j] = z
            return mp_sv(A)
        lo, hi = ev(t), ev(3 * t // 2)
        shift = mp.sqrt(2) * mp.mpf(t + 1) ** (mp.mpf(M) / 2)
        q = 0
        for eta in [s * (1 + mp.mpf("1e-30")) for s in lo] + [mp.sqrt(s / shift) for s in hi]:
            a, b = sum(s >= eta for s in lo), sum(s >= shift * eta ** 2 for s in hi)
            if b:
                q = max(q, mp.inf if a == 0 else mp.mpf(b) / a)
        bound = 4 * (3 + 2 * mp.log(t)) ** M
        worst = max(worst, q / bound)
        print(f"multiprecision: M = {M}, t = {t}, {n} nodes in a cluster of size {eps}: smallest singular value at 3t/2 {mp.nstr(hi[-1], 3)}, largest quotient {mp.nstr(q, 4)}, bound {mp.nstr(bound, 4)}", flush=True)
    print("largest quotient / bound:", mp.nstr(worst, 3))


if __name__ == "__main__":
    part_a()
    part_b()
