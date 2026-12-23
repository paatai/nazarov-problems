# Curated by Paata Ivanisvili
# Hostile audit A, target lambda-p-log-integrability.  Evidence only, never a proof.
#
# Theorem 1(2) on simple examples.  For a finite set F of integers and s = (p-2)/2 > 0 let
#     K_s(F) = sup { int log^s(1+1/|f|) dmu : spec f in F, ||f||_2 = 1 }.
# The supremum is searched by gradient ascent from many starting points; so every printed value is a LOWER estimate of K_s.
#   Part 1: K_s of the single blocks, and K_s of glued sets with 2 and 3 blocks at moderate scales n_j, m_j.
#           Theorem 1(2) says K_s(glued) <= C_s (1 + sup_j K_s(F_j)).
#           In Part 1 the integrand is truncated at |f| = 1e-14 (double precision), for blocks and glued sets alike; for {0..7} and s = 2
#           the truncation lowers the value of (1-z)^7/norm from 57.04 to about 53.9, elsewhere it is not visible.
#   Part 2: the independent model  X = sum_i exp(i phi_i) g_i(y_i)  with many blocks (Lemma C(b)): Monte Carlo of
#           E log_+^s(1/|X|) for the extremal g_i of Part 1 and several weight vectors, also with a tail of tiny weights.
#   Part 3: the inequality (3.1) of Lemma C, both sides computed.
import math
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize

rng = np.random.default_rng(20261221)
TWO_PI = 2 * np.pi


class Problem:
    """int log^s(1+||c||/|f_c|) dmu on a uniform grid; complex coefficients c on the frequency list freq."""

    def __init__(self, freq, s, ngrid, shift=0.377):
        self.freq = np.asarray(freq, dtype=np.int64)
        self.s = s
        self.n = ngrid
        self.shift = shift * TWO_PI / ngrid
        self.phase = np.exp(1j * self.freq * self.shift)

    def values(self, c):
        spec = np.zeros(self.n, dtype=complex)
        np.add.at(spec, self.freq % self.n, c * self.phase)
        return np.fft.ifft(spec) * self.n

    def value_and_grad(self, z):
        d = len(self.freq)
        c = z[:d] + 1j * z[d:]
        nrm = np.linalg.norm(c)
        c = c / nrm
        f = self.values(c)
        a = np.abs(f)
        eps = 1e-14
        a = np.maximum(a, eps)
        L = np.log1p(1 / a)
        val = np.mean(L ** self.s)
        # d/da L^s = s L^{s-1} * (-1/(a(a+1)))
        w = -self.s * L ** (self.s - 1) / (a * (a + 1))
        # derivative with respect to conj(c_k): (1/n) sum w f/(2|f|) conj(e_k) ; real gradient = 2*Re/Im
        h = w * f / a
        H = np.fft.fft(h) / self.n
        g = H[self.freq % self.n] * np.conj(self.phase)
        # project on the tangent space of the sphere
        g = g - np.real(np.vdot(c, g)) * c
        g = g / nrm
        return val, np.concatenate([g.real, g.imag])

    def maximise(self, starts, maxiter=300, fine=8):
        """Ascent on this grid.  The ascent can cheat by moving zeros of f onto grid points, and its line search can stop abnormally near the
        logarithmic singularity.  So for every start the best point met is re-evaluated on a grid that is `fine` times finer and shifted
        differently, together with the start itself, and only these verified values are used."""
        V = Problem(self.freq, self.s, fine * self.n, shift=0.6180339)
        best, bestc = -1.0, None
        d = len(self.freq)
        for c0 in starts:
            z0 = np.concatenate([c0.real, c0.imag])
            z0 = z0 / np.linalg.norm(z0)
            rec = {"v": -1.0, "z": z0}

            def fun(z):
                v, g = self.value_and_grad(z)
                if v > rec["v"]:
                    rec["v"], rec["z"] = v, np.array(z)
                return -v, -g

            minimize(fun, z0, jac=True, method="L-BFGS-B", options={"maxiter": maxiter})
            for z in (z0, rec["z"]):
                v = V.value_and_grad(z)[0]
                if v > best:
                    c = z[:d] + 1j * z[d:]
                    best, bestc = v, c / np.linalg.norm(c)
        return best, bestc


def zero_of_max_order(F):
    F = list(F)
    c = []
    for j in F:
        p = 1.0
        for l in F:
            if l != j:
                p *= (j - l)
        c.append(1 / p)
    c = np.array(c, dtype=complex)
    return c / np.linalg.norm(c)


def exact_binomial(L, s):
    """int log^s(1+1/|h|) for h = (1-z)^{L-1}/norm, without truncation (one-dimensional quadrature)."""
    nrm = math.sqrt(math.comb(2 * (L - 1), L - 1))
    return quad(lambda th: math.log1p(nrm / (2 * math.sin(th / 2)) ** (L - 1)) ** s, 0, math.pi, limit=400,
                points=[1e-6, 1e-4, 1e-2, 0.1])[0] / math.pi


def random_starts(d, k):
    return [rng.normal(size=d) + 1j * rng.normal(size=d) for _ in range(k)]


def part1():
    print("Part 1: K_s of blocks and of glued sets (values found by ascent = lower estimates of the suprema)")
    families = {
        "A: {0,1},{0,1}": [[0, 1], [0, 1]],
        "B: {0..3},{0..3}": [list(range(4)), list(range(4))],
        "C: {0..7},{0}": [list(range(8)), [0]],
        "D: {0},{0..7}": [[0], list(range(8))],
        "E: {0,1,3},{0..5},{0,2,3,7}": [[0, 1, 3], list(range(6)), [0, 2, 3, 7]],
        "F: {0..7},{0..7}": [list(range(8)), list(range(8))],
    }
    out = {}
    for name, blocks in families.items():
        for s in (0.5, 1.0, 2.0):
            Ks, cs = [], []
            for F in blocks:
                P = Problem(F, s, 2 ** 13)
                b, c = P.maximise([zero_of_max_order(F)] + random_starts(len(F), 6))
                Ks.append(b)
                cs.append(c)
            # glue: Lambda_1 = 1+F_1, Lambda_j = m_j + n_j F_j
            lam, scale = [], []
            top = 0
            for j, F in enumerate(blocks):
                if j == 0:
                    n, m = 1, 1
                else:
                    n = 9 * top + 1
                    m = 9 * (n + top) + 2
                blk = [m + n * x for x in F]
                lam.append(blk)
                scale.append((n, m))
                top = max(blk)
            freq = sum(lam, [])
            ngrid = 2 ** int(math.ceil(math.log2(16 * top)))
            ngrid = min(max(ngrid, 2 ** 14), 2 ** 18)
            P = Problem(freq, s, ngrid)
            starts = random_starts(len(freq), 2)
            sizes = [len(F) for F in blocks]
            off = np.cumsum([0] + sizes)
            J = len(blocks)
            weights = [[1.0] * J]
            for j in range(J):
                for eta in (0.0, 1e-4, 1e-2, 0.1, 0.3):
                    w = [eta] * J
                    w[j] = 1.0
                    weights.append(w)
            for wts in weights:
                c0 = np.zeros(len(freq), dtype=complex)
                for j in range(J):
                    c0[off[j]:off[j + 1]] = wts[j] * cs[j]
                starts.append(c0)
            b, c = P.maximise(starts, maxiter=40, fine=4)
            ratio = b / (1 + max(Ks))
            out[(name, s)] = ratio
            print(f"  {name:30s} s={s:3.1f}  blocks {[round(float(x), 3) for x in Ks]}  glued {b:8.3f}  top freq {top:7d}"
                  f"  glued/(1+sup) = {ratio:.3f}  glued/sup = {b / max(Ks):.3f}")
            sys.stdout.flush()
    print(f"  largest glued/(1+sup) = {max(out.values()):.3f}")


def eval_poly(F, c, y):
    v = np.zeros(len(y), dtype=complex)
    for k, a in zip(F, c):
        v += a * np.exp(1j * k * y)
    return v


def part2():
    print("Part 2: independent model, E log_+^s(1/|X|) against 1 + sup_i K_s(F_i)  (Lemma C(b), Monte Carlo, 4e5 samples)")
    N = 400000
    worst = 0.0
    for L in (4, 8, 16):
        F = list(range(L))
        for s in (0.5, 1.0, 2.0):
            P = Problem(F, s, 2 ** 13)
            K0, c0 = P.maximise(random_starts(L, 6))
            # h_i = (1-z)^{L-1}/norm (zero of maximal order); the ascent from random starts does not beat it
            c = zero_of_max_order(F)
            K = exact_binomial(L, s)
            print(f"  F={{0..{L-1}}} s={s:3.1f}: int log^s(1+1/|h|) = {K:.3f} for h=(1-z)^{L-1}/norm (exact); best value by ascent from random starts {K0:.3f}")
            for label, w in {
                "1 block": np.array([1.0]),
                "2 equal": np.ones(2) / 2,
                "10 equal": np.ones(10) / 10,
                "40 equal": np.ones(40) / 40,
                "geometric 1/2, 15 blocks": 0.5 ** np.arange(1, 16),
                "geometric 1/16, 8 blocks": 16.0 ** -np.arange(8),
            }.items():
                w = w / w.sum()
                X = np.zeros(N, dtype=complex)
                for wi in w:
                    X += math.sqrt(wi) * np.exp(1j * rng.uniform(0, TWO_PI, N)) * eval_poly(F, c, rng.uniform(0, TWO_PI, N))
                val = np.mean(np.maximum(np.log(1 / np.maximum(np.abs(X), 1e-300)), 0) ** s)
                worst = max(worst, val / (1 + K))
                print(f"  F={{0..{L-1}}} s={s:3.1f}   {label:26s} E log_+^s(1/|X|) = {val:7.3f}   ratio {val / (1 + K):.3f}")
    print(f"  largest ratio {worst:.3f}")


def part3():
    print("Part 3: (3.1): P(|X|<=r) <= 2 sum w_i mu{|h_i| < sqrt(2r)} + C1 r^{1/8}; printed: the smallest C1 that works on the sample")
    N = 400000
    need = 0.0
    for L in (2, 8, 16):
        F = list(range(L))
        c = zero_of_max_order(F)
        h = np.abs(eval_poly(F, c, rng.uniform(0, TWO_PI, N)))
        for w in (np.array([1.0]), np.ones(3) / 3, 0.25 ** np.arange(8), np.ones(30) / 30):
            w = w / w.sum()
            X = np.zeros(N, dtype=complex)
            for wi in w:
                X += math.sqrt(wi) * np.exp(1j * rng.uniform(0, TWO_PI, N)) * eval_poly(F, c, rng.uniform(0, TWO_PI, N))
            X = np.abs(X)
            for r in 10.0 ** np.arange(-6, 0.01, 0.5):
                lhs = np.mean(X <= r)
                rhs1 = 2 * np.mean(h < math.sqrt(2 * r))
                need = max(need, (lhs - rhs1) / r ** 0.125)
    print(f"  smallest C1 needed: {need:.3f}")


if __name__ == "__main__":
    t = time.time()
    print("Curated by Paata Ivanisvili")
    part1()
    part2()
    part3()
    print(f"time {time.time() - t:.1f} s")
