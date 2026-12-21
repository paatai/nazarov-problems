# Curated by Paata Ivanisvili
# Hostile audit A, target lambda-p-log-integrability.  Evidence only, never a proof.
#  (1) The telescoping (4.2) for three blocks: T_3 = int chi_t(|f|), T_0 = E chi_t(|X|), T_2, T_1 in between, computed separately;
#      |T_j - T_{j-1}| for two choices of the scales; the support statement (4.1): e_j = 0 when |W_j| > 2t + B_j A_j or |W_j| + B_j A_j < t.
#  (2) Theorem 1(1) for p = 4: lambda_4 of glued sets by ascent, against sup lambda_4 of the blocks (the limit constant is at most 2^{1/4}).
#  (3) Remark 6: samples of F_r: |F_r| <= 2*2^{alpha r}, energy bound for lambda_4^4, largest dimension of a Hilbert cube in F_r;
#      lambda_4 lower bound unchanged under phi(m) = sum m_j N_j with N_j = 5^{j-1} (exact count of additive quadruples).
import itertools
import math

import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(99)
TWO_PI = 2 * np.pi
chi = lambda r, t: np.clip(2 - r / t, 0, 1)


def ev(F, c, y):
    v = np.zeros(np.shape(y), dtype=complex)
    for k, a in zip(F, c):
        v = v + a * np.exp(1j * ((k * y) % TWO_PI))
    return v


def part1():
    print("(1) telescoping for three blocks")
    F = [[0, 1, 3], [0, 1, 2, 3], [0, 2, 3]]
    # blocks with zeros: near-extremal shapes; small weights in the first block (Case 2 of the proof)
    g = [np.array([2, -3, 1], complex), np.array([1, -3, 3, -1], complex), np.array([1, -3, 2], complex)]
    for wts in ([1, 1, 1], [0.02, 0.1, 1], [1, 0.1, 0.02]):
        gs = [w * h / np.linalg.norm(h) for w, h in zip(wts, g)]
        nr = math.sqrt(sum(np.linalg.norm(h) ** 2 for h in gs))
        gs = [h / nr for h in gs]
        for scale in ("small", "large"):
            if scale == "small":
                n, m = [1, 5, 60], [1, 9, 300]
            else:
                n, m = [1, 60, 20011], [1, 700, 800003]
            N = 2 ** 20
            x = rng.uniform(0, TWO_PI, N)
            ph = rng.uniform(0, TWO_PI, (3, N))
            y = rng.uniform(0, TWO_PI, (3, N))
            f = [np.exp(1j * ((m[j] * x) % TWO_PI)) * ev(F[j], gs[j], (n[j] * x) % TWO_PI) for j in range(3)]
            X = [np.exp(1j * ph[j]) * ev(F[j], gs[j], y[j]) for j in range(3)]
            worst = [0, 0, 0]
            for t in (0.003, 0.01, 0.03, 0.1, 0.3, 1.0, 2.0):
                T = [np.mean(chi(np.abs(sum(f[:j], 0) + sum(X[j:], 0)), t)) for j in range(4)]
                for j in range(3):
                    worst[j] = max(worst[j], abs(T[j + 1] - T[j]))
            print(f"  weights {wts}, scales {scale}: max_t |T_j - T_(j-1)|, j=1,2,3: " + ", ".join(f"{w:.4f}" for w in worst)
                  + "   (Monte Carlo error about 0.001)")
            # support statement for j = 2: W_2 = X_3
            A = math.sqrt(sum(np.linalg.norm(h) ** 2 for h in gs[:2]))
            B = math.sqrt(3) + math.sqrt(4)
            W = np.abs(X[2])
            for t in (0.01, 0.1, 1.0):
                far = W > 2 * t + B * A
                near = W + B * A < t
                a = np.abs(f[0] + f[1] + X[2])
                b = np.abs(f[0] + X[1] + X[2])
                assert not np.any(chi(a[far], t)) and not np.any(chi(b[far], t))
                assert np.all(chi(a[near], t) == 1) and np.all(chi(b[near], t) == 1)


def lam4(freq, starts, ngrid):
    freq = np.asarray(freq)
    d = len(freq)

    def fun(z):
        c = z[:d] + 1j * z[d:]
        nr = np.linalg.norm(c)
        c = c / nr
        sp = np.zeros(ngrid, complex)
        sp[freq % ngrid] = c
        f = np.fft.ifft(sp) * ngrid
        v = np.mean(np.abs(f) ** 4)
        G = np.fft.fft(4 * np.abs(f) ** 2 * f) / ngrid
        gr = G[freq % ngrid]
        gr = (gr - np.real(np.vdot(c, gr)) * c) / nr
        return -v, -np.concatenate([gr.real, gr.imag])

    best = 0
    bc = None
    for c0 in starts:
        r = minimize(fun, np.concatenate([c0.real, c0.imag]), jac=True, method="L-BFGS-B", options={"maxiter": 200})
        if -r.fun > best:
            best = -r.fun
            bc = r.x[:d] + 1j * r.x[d:]
    return best ** 0.25, bc / np.linalg.norm(bc)


def part2():
    print("(2) lambda_4 of glued sets")
    for F, J in (([0, 1], 4), (list(range(6)), 2), (list(range(6)), 3), ([0, 1, 3, 4], 4)):
        l0, c = lam4(F, [np.ones(len(F), complex)] + [rng.normal(size=len(F)) + 1j * rng.normal(size=len(F)) for _ in range(5)], 4 * max(F) + 8)
        freq, top = [], 0
        for j in range(J):
            n = 1 if j == 0 else 5 * top + 1
            m = 1 if j == 0 else 5 * (n * max(F) + top) + 2
            blk = [m + n * k for k in F]
            freq += blk
            top = max(blk)
        ng = 2 ** int(math.ceil(math.log2(4 * top + 4)))
        l1, _ = lam4(freq, [np.tile(c, J)] + [rng.normal(size=len(freq)) + 1j * rng.normal(size=len(freq)) for _ in range(2)], ng)
        print(f"  F={F}, {J} copies, top {top}: lambda_4(F) = {l0:.4f}, lambda_4(glued) = {l1:.4f}, ratio {l1 / l0:.4f} (2^(1/4) = {2 ** 0.25:.4f})")
        assert l0 <= l1 * (1 + 1e-6) and l1 <= 2 ** 0.25 * l0 * (1 + 1e-3)


def energy(vals):
    # number of (a,b,c,d) with a+b=c+d for a list of integers
    v = np.asarray(vals, dtype=np.int64)
    s = np.add.outer(v, v).ravel()
    _, cnt = np.unique(s, return_counts=True)
    return int(np.sum(cnt.astype(np.int64) ** 2))


def cube_dim(S, r):
    # largest k with a Hilbert cube of dimension k (disjoint nonempty supports) inside S, S a set of 0/1 tuples as bit masks
    S = set(S)
    # a cube with vertices in {0,1}^r: a, and pairwise disjoint nonempty masks b_i with a XOR (union of a subfamily) in S
    level = [((a,), 0) for a in S]
    k = 0
    seen = set()
    while level:
        new = []
        seen = set()
        for H, used in level:
            a = H[0]
            for b in S:
                d = a ^ b
                if d == 0 or d & used:
                    continue
                H2 = tuple(h ^ d for h in H)
                if all(h in S for h in H2):
                    key = frozenset(H + H2)
                    if key not in seen:
                        seen.add(key)
                        new.append((H + H2, used | d))
        if not new:
            return k
        level = new
        k += 1
        if len(level) > 20000:
            level = level[:20000]
    return k


def part3():
    print("(3) samples of F_r")
    for alpha in (0.75, 0.9):
        for r in (6, 8, 10, 12):
            de = 2 ** (-(1 - alpha) * r)
            pts = np.arange(2 ** r)
            bits = ((pts[:, None] >> np.arange(r)) & 1)
            code3 = bits @ (3 ** np.arange(r, dtype=np.int64))
            code5 = bits @ (5 ** np.arange(r, dtype=np.int64))
            okN = okE = 0
            lam = []
            dims = []
            T = 20
            for _ in range(T):
                F = pts[rng.uniform(size=2 ** r) < de]
                okN += len(F) <= 2 * 2 ** (alpha * r)
                E = energy(code3[F])
                if r <= 8:
                    assert E == energy(code5[F])
                lam.append((E / len(F) ** 2) ** 0.25)
                okE += E / len(F) ** 2 >= (3 * 4 ** alpha / 8) ** r / 16
                if r <= 8:
                    dims.append(cube_dim([int(q) for q in F], r))
            k0 = min(k for k in range(1, 30) if (1 - alpha) * 2 ** k > math.log2(2 * k + 2))
            print(f"  alpha={alpha} r={r:2d}: |F|<=2*2^(alpha r) in {okN}/{T}, energy bound in {okE}/{T}, mean lower bound for lambda_4 {np.mean(lam):.3f},"
                  f" bound (1/16)^(1/4)(3*4^a/8)^(r/4) = {(3 * 4 ** alpha / 8) ** (r / 4) / 2:.3f}"
                  + (f", largest cube dimension {max(dims)} (excluded in the limit from k = {k0})" if dims else ""))


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    part1()
    part2()
    part3()
    print("ALL ASSERTIONS HOLD")
