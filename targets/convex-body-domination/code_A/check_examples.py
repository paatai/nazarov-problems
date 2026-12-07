"""Sanity checks for the lower-bound examples in constructor_A.md, Section 2.

Part A: <H f_k, g_k> for the quarter-shift pattern versus c_H = 4G/pi^2 and the
        proved error bound 1.06 s_k (exact cell-by-cell double integrals).
Part B: convex-body products P_{1,1}(I) = <<f>>_I . <<g>>_I for the test families
        (lower estimates by alternating maximization, upper estimates by the
        L^2 Gram bound and by Corollary 2.4), over dyadic and random intervals.
Run: python3 check_examples.py  (single-threaded numpy, a few seconds).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import numpy as np

CATALAN = 0.915965594177219015
C_H = 4 * CATALAN / math.pi ** 2


def phi(u):
    u = np.asarray(u, dtype=float)
    out = np.zeros_like(u)
    nz = u != 0
    out[nz] = u[nz] * np.log(np.abs(u[nz])) - u[nz]
    return out


def hilbert_pairing(u, v, h):
    """<H u, v> for step functions with values u, v on consecutive cells of length h."""
    m = len(u)
    offs = np.arange(-(m - 1), m)
    # I_m = int_{x in cell i} int_{y in cell j} dy dx / (x - y), m = i - j
    kern = (phi((offs + 1) * h) - 2 * phi(offs * h) + phi((offs - 1) * h)) / math.pi
    conv = np.convolve(u, kern)  # conv[i + m - 1] = sum_j u_j kern[i - j]
    hu = conv[m - 1: 2 * m - 1]
    return float(np.dot(v, hu))


def part_a():
    print("Part A: Hilbert pairing, c_H = 4G/pi^2 = %.6f" % C_H)
    w = np.array([1.0, 0.0, -1.0, 0.0])
    v = np.array([0.0, 1.0, 0.0, -1.0])
    for N in [1, 2, 4, 8, 16, 64, 256, 1024]:
        s = 1.0 / N
        u = np.tile(w, N)
        vv = np.tile(v, N)
        val = hilbert_pairing(u, vv, s / 4)
        print("  N=%5d  <Hf,g>=%.6f  error=%.2e  bound 1.06 s=%.2e" % (N, val, val - C_H, 1.06 * s))
    # Sibling-shift pattern: periodic pairing vanishes, finite pairing small
    w2 = np.array([1.0, -1.0, 0.0, 0.0])
    v2 = np.array([0.0, 0.0, 1.0, -1.0])
    for N in [16, 256]:
        val = hilbert_pairing(np.tile(w2, N), np.tile(v2, N), 1.0 / (4 * N))
        print("  half-period pattern, N=%d: <Hf,g>=%.2e" % (N, val))


PATTERNS = {
    "S": (np.array([1, -1, 0, 0]), np.array([0, 0, 1, -1])),
    "H": (np.array([1, 0, -1, 0]), np.array([0, 1, 0, -1])),
}


def build(n, L, pattern):
    """Values of f_k, g_k on the finest grid of mesh s_n/4 = 2^{-Ln-2}."""
    pf, pg = PATTERNS[pattern]
    ncell = 2 ** (L * n + 2)
    idx = np.arange(ncell)
    F = np.zeros((ncell, n))
    G = np.zeros((ncell, n))
    for k in range(1, n + 1):
        # quarter index of the cell inside its level-k interval
        q = (idx >> (L * (n - k))) & 3
        F[:, k - 1] = pf[q]
        G[:, k - 1] = pg[q]
    return F, G


def cb_product_lower(Fi, Gi, rng, restarts=6, iters=30):
    best = 0.0
    m = Fi.shape[0]
    for _ in range(restarts):
        psi = rng.choice([-1.0, 1.0], size=m)
        b = psi @ Gi / m
        val = 0.0
        for _ in range(iters):
            phi_ = np.sign(Fi @ b)
            a = phi_ @ Fi / m
            psi = np.sign(Gi @ a)
            b = psi @ Gi / m
            new = float(a @ b)
            if new <= val + 1e-14:
                val = max(val, new)
                break
            val = new
        best = max(best, val)
    return best


def gram_upper(Fi, Gi):
    m = Fi.shape[0]
    Gf = Fi.T @ Fi / m
    Hg = Gi.T @ Gi / m
    ef, Uf = np.linalg.eigh(Gf)
    eg, Ug = np.linalg.eigh(Hg)
    Sf = Uf @ np.diag(np.sqrt(np.clip(ef, 0, None))) @ Uf.T
    Sg = Ug @ np.diag(np.sqrt(np.clip(eg, 0, None))) @ Ug.T
    return float(np.linalg.norm(Sf @ Sg, 2))


def proven_upper(n, L, i0, i1):
    """rho_L + beta_{1,1} (1 + |N(J)|) for J = [i0 h, i1 h), h = 2^{-Ln-2}."""
    rho = 0.75 + 2.0 ** (-L - 1) + 1.0 / (2 * (2 ** L - 1))
    t_cells = i1 - i0
    straddled = 0
    for k in range(1, n + 1):
        mesh = 2 ** (L * (n - k))  # s_k/4 in cells
        if 4 * mesh > 4 * t_cells:  # s_k > 4t
            first = (i0 // mesh + 1) * mesh
            if first < i1:
                straddled += 1
    return rho + 0.25 * (1 + straddled)


def part_b(n, L, pattern, n_random, rng):
    F, G = build(n, L, pattern)
    ncell = F.shape[0]
    worst_low = 0.0
    worst_gram = 0.0
    violations = 0
    count = 0
    intervals = []
    size = ncell
    while size >= 1:
        for i0 in range(0, ncell, size):
            intervals.append((i0, i0 + size))
        size //= 2
        if len(intervals) > 6000:
            break
    for _ in range(n_random):
        length = int(max(1, round(ncell ** rng.uniform(0, 1))))
        i0 = int(rng.integers(0, ncell - length + 1))
        intervals.append((i0, i0 + length))
    for i0, i1 in intervals:
        Fi, Gi = F[i0:i1], G[i0:i1]
        low = cb_product_lower(Fi, Gi, rng)
        gram = gram_upper(Fi, Gi)
        prov = proven_upper(n, L, i0, i1)
        worst_low = max(worst_low, low)
        worst_gram = max(worst_gram, gram)
        if low > min(gram, prov) + 1e-9:
            violations += 1
        count += 1
    print("  n=%d L=%d pattern %s: %d intervals, max lower est. %.4f, max Gram bound %.4f, "
          "violations of proved bounds: %d" % (n, L, pattern, count, worst_low, worst_gram, violations))


if __name__ == "__main__":
    part_a()
    print("Part B: convex-body products of the test families")
    rng = np.random.default_rng(1)
    for (n, L) in [(2, 3), (3, 3), (4, 3)]:
        for pattern in ["S", "H"]:
            part_b(n, L, pattern, n_random=400 if n < 4 else 150, rng=rng)
