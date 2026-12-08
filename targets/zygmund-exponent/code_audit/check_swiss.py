"""Hostile audit, zygmund-exponent: exact / numerical checks of constructor_B §3 (periodic Swiss cheese). Evidence only.

(1) Lemma B8(b): exhaustive check that a progression with step s in [rho Q, (1-rho)Q/n] through a hole block avoids it.
(2) Lemma B10: sup_{|w|=1} |Phi(w^K)| / |q(w)| <= (2K)^d for unit q (random and adversarial root configurations).
(3) Lemma B6 (exact, grid of mesh d_{L+1}): mu(E_t) > mu/2 for all lattice steps t in d_{j+1}Z, 0 < t <= d_j/(4n),
    centred and left-aligned holes, parameters satisfying (S); also the slack of the bound.
(4) Theorem B9 geometry (exact, same grid): A_j \\ A_{j-1} c Gamma_j, Gamma_j + iT c A_{j-1} (0<|i|<=n, T = rho d_j),
    C_L c A_L.
(5) Theorem B9 chain on the grid: for random f and the best unit near-annihilator a at step t0 = T/4 (smallest singular
    vector), check S_j <= (1 + d(d+1)) S_{j-1} + (d+1) ||G||^2 and ||G|| <= 8^d kappa_actual (discrete torus, exact shifts).
Single-threaded numpy; a few minutes.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import math

import numpy as np


# ---------------------------------------------------------------- (1) Lemma B8(b)
def check_B8b():
    bad = 0
    cases = 0
    for n in range(1, 13):
        js = np.array([j for j in range(-n, n + 1) if j != 0])
        for Q in range(2, 121):
            for g in range(1, Q // (n + 1) + 1):  # g = rho Q, (n+1) g <= Q
                for s in range(g, (Q - g) // n + 1):
                    for start in {0, (Q - g) // 2, Q - g, 7 % Q}:  # left-aligned, centred, right-aligned, other
                        inblock = np.zeros(Q, dtype=bool)
                        inblock[(start + np.arange(g)) % Q] = True
                        N0 = (start + np.arange(g))[:, None]
                        img = (N0 + js[None, :] * s) % Q
                        cases += img.size
                        bad += int(inblock[img].sum()) + int((np.abs(js * s) >= Q).sum()) * g
    print(f"(1) Lemma B8(b): {cases} (n,Q,rhoQ,s,block,N0,j) cases, violations = {bad}")


# ---------------------------------------------------------------- (2) Lemma B10
def phi_over_q(a, K, ngrid=4096):
    """Return sup_{|w|=1} |Phi(w^K)| / |q(w)| and d, where q = sum a_k w^k (unit), Phi as in Lemma B10."""
    a = np.asarray(a, dtype=complex)
    # trim trailing zeros (degree d)
    d = len(a) - 1
    while d > 0 and abs(a[d]) < 1e-14:
        d -= 1
    a = a[: d + 1]
    if d == 0:
        return 1.0, 0
    roots = np.roots(a[::-1])
    refl = np.array([r if abs(r) <= 1 else 1 / np.conj(r) for r in roots])
    # Phi(v) = prod (v - refl^K), monic of degree d
    w = np.exp(2j * np.pi * (np.arange(ngrid) + 0.5) / ngrid)
    logPhi = np.zeros(ngrid)
    for r in refl:
        logPhi += np.log(np.abs(w ** K - r ** K) + 1e-300)
    logq = np.log(np.abs(np.polyval(a[::-1], w)) + 1e-300)
    return float(np.exp(np.max(logPhi - logq))), d


def check_B10(rng):
    print("(2) Lemma B10: max over trials of sup_w |Phi(w^K)|/|q(w)| / (2K)^d   (claim <= 1)")
    for n in (1, 2, 4, 6, 8):
        for K in (2, 4, 7):
            worst = 0.0
            for trial in range(300):
                kind = trial % 5
                if kind == 0:
                    a = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
                elif kind == 1:  # roots far outside the disc (reflection matters)
                    roots = 10 ** rng.uniform(0.2, 2, n) * np.exp(2j * np.pi * rng.uniform(size=n))
                    a = np.poly(roots)[::-1]
                elif kind == 2:  # roots near the circle
                    roots = (1 + 0.01 * rng.normal(size=n)) * np.exp(2j * np.pi * rng.uniform(size=n))
                    a = np.poly(roots)[::-1]
                elif kind == 3:  # roots near 0 and at 0
                    roots = 0.01 * (rng.normal(size=n) + 1j * rng.normal(size=n))
                    roots[0] = 0
                    a = np.poly(roots)[::-1]
                else:  # all roots at the K-th roots of unity times a common point (Phi has a K-fold coincidence)
                    base = np.exp(2j * np.pi * rng.uniform())
                    roots = base * np.exp(2j * np.pi * rng.integers(0, K, n) / K) * (1 + 0.05 * rng.normal(size=n))
                    a = np.poly(roots)[::-1]
                a = a / np.linalg.norm(a)
                val, d = phi_over_q(a, K)
                worst = max(worst, val / (2 * K) ** d)
            print(f"   n={n}, K={K}: worst ratio = {worst:.4f}")


# ---------------------------------------------------------------- Swiss cheese on a grid of mesh d_{L+1}
def swiss_cheese(M, Q, L, g, centred=True):
    """Grid of M*Q^L cells (cell = d_{L+1}); returns digits array (L x size), inE (bool), and helpers.
    d_j = Q^{L+1-j} cells; holes of level j: digit delta_j in block G (g consecutive residues)."""
    size = M * Q ** L
    x = np.arange(size, dtype=np.int64)
    digits = np.empty((L, size), dtype=np.int32)
    for j in range(1, L + 1):
        dj1 = Q ** (L - j)  # d_{j+1} in cells
        digits[j - 1] = (x // dj1) % Q
    start = (Q - g) // 2 if centred else 0
    inG = np.zeros(Q, dtype=bool)
    inG[start:start + g] = True
    hole = inG[digits]  # L x size
    inE = ~hole.any(axis=0)
    return size, digits, hole, inE, inG


def mu_Et(inE, t, n):
    size = inE.size
    Et = inE.copy()
    for k in range(1, n + 1):
        sh = k * t
        if sh >= size:
            return 0
        tmp = np.zeros(size, dtype=bool)
        tmp[: size - sh] = inE[sh:]
        Et &= tmp
    return int(Et.sum())


def check_B6():
    print("(3) Lemma B6 (exact): min over lattice t of mu(E_t)/mu  (claim > 1/2)")
    # (n, rho Q = g, Q, L, M): rho = g/Q <= 1/(n+1), rho <= 1/9, (1-rho)^{-L} <= e, d_1 < mu/2, Q >= 16 n^2, 4 | g
    configs = [(2, 8, 72, 2, 8), (3, 8, 144, 2, 8), (2, 8, 72, 3, 8), (8, 116, 1044, 2, 8), (4, 28, 260, 2, 8)]
    for (n, g, Q, L, M) in configs:
        rho = g / Q
        assert rho <= 1 / (n + 1) and rho <= 1 / 9 and (1 - rho) ** (-L) <= math.e and Q >= 16 * n * n
        for centred in (True, False):
            if centred and ((Q - g) % 2):
                continue
            size, digits, hole, inE, inG = swiss_cheese(M, Q, L, g, centred)
            muE = int(inE.sum())
            d1 = Q ** L
            assert d1 < muE / 2, "d_1 < mu/2 violated"
            assert abs(muE / size - (1 - rho) ** L) < 1e-12
            out = []
            for j in range(1, L + 1):
                dj = Q ** (L + 1 - j)
                dj1 = Q ** (L - j)
                tmax = dj // (4 * n)
                worst = 1.0
                for t in range(dj1, tmax + 1, dj1):
                    worst = min(worst, mu_Et(inE, t, n) / muE)
                out.append(f"j={j}: {worst:.4f}")
            print(f"   n={n}, rho={g}/{Q}, L={L}, M={M}, {'centred' if centred else 'left'}: " + ", ".join(out))


def check_B9_geometry():
    print("(4) Theorem B9 geometry (exact): inclusions A_j\\A_{j-1} c Gamma_j, Gamma_j+iT c A_{j-1}, C_L c A_L")
    configs = [(2, 8, 72, 2, 8), (3, 8, 144, 2, 8), (2, 8, 72, 3, 8), (4, 28, 260, 2, 8)]
    for (n, g, Q, L, M) in configs:
        for centred in (True, False):
            size, digits, hole, inE, inG = swiss_cheese(M, Q, L, g, centred)
            x = np.arange(size)
            d = [None] + [Q ** (L + 1 - j) for j in range(1, L + 1)]  # d[j] in cells
            sigma = [0] * (L + 1)
            for j in range(1, L + 1):
                sigma[j] = sigma[j - 1] + d[j]
            C = [(x >= sigma[j]) & (x < size - sigma[j]) for j in range(L + 1)]
            A = [inE.copy()]
            ok = True
            for j in range(1, L + 1):
                good_finer = np.ones(size, dtype=bool)
                for i in range(j + 1, L + 1):
                    good_finer &= ~hole[i - 1]
                Aj = A[j - 1] | (C[j] & good_finer)
                Gam = C[j] & hole[j - 1] & good_finer
                if np.any(Aj & ~A[j - 1] & ~Gam):
                    ok = False
                T = g * Q ** (L - j)  # rho d_j in cells
                idx = np.nonzero(Gam)[0]
                for i in range(-n, n + 1):
                    if i == 0:
                        continue
                    y = idx + i * T
                    if np.any((y < 0) | (y >= size)) or not np.all(A[j - 1][y]):
                        ok = False
                A.append(Aj)
            if np.any(C[L] & ~A[L]):
                ok = False
            print(f"   n={n}, rho={g}/{Q}, L={L}, {'centred' if centred else 'left'}: all inclusions hold = {ok};"
                  f" mu(C_L)/mu = {C[L].sum() / inE.sum():.3f}")


def check_B9_chain(rng):
    """Discrete torus Z_size (I = whole torus here would break C_j; we use I = [0,size) inside a torus of 2*size)."""
    print("(5) Theorem B9 chain on the grid: max over levels/trials of LHS/RHS (claim <= 1), and ||G||/(8^d kappa)")
    for (n, g, Q, L, M) in [(2, 8, 72, 2, 8), (3, 8, 144, 2, 8)]:
        size, digits, hole, inE, inG = swiss_cheese(M, Q, L, g, True)
        Ntor = 2 * size
        x = np.arange(size)
        d = [None] + [Q ** (L + 1 - j) for j in range(1, L + 1)]
        sigma = [0] * (L + 1)
        for j in range(1, L + 1):
            sigma[j] = sigma[j - 1] + d[j]
        C = [(x >= sigma[j]) & (x < size - sigma[j]) for j in range(L + 1)]
        worst_chain, worst_G = 0.0, 0.0
        for trial in range(6):
            # random f on the torus: smooth-ish random trig polynomial (band-limited) plus a spike part
            F = np.zeros(Ntor, dtype=complex)
            band = rng.integers(50, Ntor // 4)
            F[:band] = rng.normal(size=band) + 1j * rng.normal(size=band)
            f = np.fft.ifft(F) * Ntor
            f /= np.sqrt(np.mean(np.abs(f) ** 2))
            A = np.zeros(Ntor, dtype=bool)
            A[:size] = inE
            S_prev = np.sum(np.abs(f[A]) ** 2)
            for j in range(1, L + 1):
                T = g * Q ** (L - j)
                t0 = T // 4
                shifts = np.stack([np.roll(f, -k * t0) for k in range(n + 1)])  # f(x + k t0)
                Gram = shifts.conj() @ shifts.T  # (n+1)x(n+1)
                w, V = np.linalg.eigh(Gram)
                a = V[:, 0]
                kappa = math.sqrt(max(w[0], 0.0))
                # Lemma B10 with K = 4
                dd = n
                while dd > 0 and abs(a[dd]) < 1e-14:
                    dd -= 1
                roots = np.roots(a[: dd + 1][::-1]) if dd > 0 else np.array([])
                refl = np.array([r if abs(r) <= 1 else 1 / np.conj(r) for r in roots])
                B = np.poly(refl ** 4)[::-1] if dd > 0 else np.array([1.0])  # monic Phi, coefficients B_0..B_d
                G = sum(B[k] * np.roll(f, -k * T) for k in range(dd + 1))
                normG = math.sqrt(np.sum(np.abs(G) ** 2))
                worst_G = max(worst_G, normG / (8 ** dd * max(kappa, 1e-300)))
                good_finer = np.ones(size, dtype=bool)
                for i in range(j + 1, L + 1):
                    good_finer &= ~hole[i - 1]
                Aj = np.zeros(Ntor, dtype=bool)
                Aj[:size] = A[:size] | (C[j] & good_finer)
                S_j = np.sum(np.abs(f[Aj]) ** 2)
                rhs = (1 + dd * (dd + 1)) * S_prev + (dd + 1) * normG ** 2
                worst_chain = max(worst_chain, S_j / rhs)
                A, S_prev = Aj, S_j
        print(f"   n={n}, rho={g}/{Q}, L={L}: max S_j/RHS = {worst_chain:.3e}, max ||G||/(8^d kappa) = {worst_G:.3e}")


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    check_B8b()
    check_B10(rng)
    check_B6()
    check_B9_geometry()
    check_B9_chain(rng)
