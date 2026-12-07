"""Exact eigenvalue counts dim W_E = #{spec T_E in [0, nu/2)} for sets E that depend only on the signs xi_k, k in F.

If E depends only on (xi_k)_{k in F}, then <T_E phi_k, phi_l> = nu * delta_{kl} whenever k or l is outside F, so
T_E = (|F| x |F| matrix G) (+) nu * I and dim W_E = #{eigenvalues of G below nu/2} exactly.
G[l, k] = E_omega[ xi_k xi_l c_omega(k - l) ],  c_omega(j) = int_{E_omega} e(j theta) d theta.
Sections E_omega are unions of cells of a uniform grid of size L (exact cell integrals) or unions of arcs (closed form).
Single-threaded; evidence only.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import itertools
import numpy as np


def sign_patterns(m):
    return np.array(list(itertools.product([1.0, -1.0], repeat=m)))


def arc_coeffs(a, b, js):
    """int_a^b e(j t) dt for arrays of arcs [a,b] (b>a, length<=1) and integer js; returns (len(a), len(js))."""
    a = np.asarray(a, float)[:, None]
    b = np.asarray(b, float)[:, None]
    js = np.asarray(js)[None, :]
    out = np.empty((a.shape[0], js.shape[1]), complex)
    nz = js[0] != 0
    jn = js[:, nz]
    out[:, nz] = (np.exp(2j * np.pi * jn * b) - np.exp(2j * np.pi * jn * a)) / (2j * np.pi * jn)
    out[:, ~nz] = (b - a)
    return out


def grid_coeffs(ind, js):
    """ind: (n_omega, L) boolean section indicators on cells [i/L,(i+1)/L). Exact cell integrals."""
    L = ind.shape[1]
    js = np.asarray(js)
    S = np.fft.ifft(ind.astype(float), axis=1) * L  # S[:, j] = sum_i ind_i e(j i / L)
    base = S[:, np.mod(js, L)]
    fac = np.where(js == 0, 1.0 / L, (np.exp(2j * np.pi * js / L) - 1) / (2j * np.pi * np.where(js == 0, 1, js)))
    return base * fac[None, :]


def compression(F, xi, coeff_fn):
    """G[l,k] = mean_omega xi_k xi_l c_omega(F_k - F_l). coeff_fn(js) -> (n_omega, len(js))."""
    F = np.asarray(F)
    m = len(F)
    diffs = (F[None, :] - F[:, None])  # diffs[l,k] = F_k - F_l
    uniq, inv = np.unique(diffs.ravel(), return_inverse=True)
    C = coeff_fn(uniq)  # (n_omega, n_uniq)
    G = np.zeros((m, m), complex)
    for l in range(m):
        for k in range(m):
            G[l, k] = np.mean(xi[:, k] * xi[:, l] * C[:, inv[l * m + k]])
    return (G + G.conj().T) / 2


def count_below(G, thr):
    ev = np.linalg.eigvalsh(G)
    return int(np.sum(ev < thr)), ev


def report(name, nu, G, extra=""):
    c, ev = count_below(G, nu / 2)
    c2 = int(np.sum(ev < nu ** 2))
    c3 = int(np.sum(ev < nu ** 3))
    print(f"{name:42s} nu={nu:9.3e} dimW_E={c:3d} (#<nu^2: {c2:3d}, #<nu^3: {c3:3d}) "
          f"log(6/nu)={np.log(6/nu):6.2f} dim/log(1/nu)={c/np.log(1/nu):5.3f} dim/log2(1/nu)={c/np.log2(1/nu):5.3f} {extra}")
    return c


def family_lemma25():
    print("== (a) Lemma 2.5: E = X_N x [0,1/2), F={1..N}  (claim: dim W_E >= N/3 - C log(N+1); expect ~N/2)")
    for N in [4, 6, 8, 10, 12]:
        F = np.arange(1, N + 1)
        xi = sign_patterns(N)
        allplus = np.all(xi > 0, axis=1)

        def cf(js):
            C = np.zeros((xi.shape[0], len(js)), complex)
            C[allplus] = arc_coeffs([0.0], [0.5], js)
            return C
        G = compression(F, xi, cf)
        nu = 2.0 ** (-N - 1)
        report(f"N={N}", nu, G, extra=f"N/2={N/2}")


def family_nns_example():
    print("== (b) NNS example: F={-N..N}, X = all signs +1, arc |theta|<=ell/2 (dim W_E robust to thresholds nu^2, nu^3)")
    for N in [2, 3, 4, 5, 6]:
        F = np.arange(-N, N + 1)
        m = len(F)
        xi = sign_patterns(m)
        allplus = np.all(xi > 0, axis=1)
        for ell in [0.2, 0.05]:
            def cf(js, ell=ell):
                C = np.zeros((xi.shape[0], len(js)), complex)
                C[allplus] = arc_coeffs([-ell / 2], [ell / 2], js)
                return C
            G = compression(F, xi, cf)
            nu = 2.0 ** (-m) * ell
            report(f"N={N} (m={m}) ell={ell}", nu, G, extra=f"m-1={m-1}")


def S_values(F, xi, L):
    th = np.arange(L) / L
    E = np.exp(2j * np.pi * np.outer(F, th))  # (m, L)
    return (xi @ E) / np.sqrt(len(F))  # (n_omega, L)


def family_sublevel():
    print("== (c) sublevel sets E = {|S|^2 <= s}, S = m^{-1/2} sum_{k in F} xi_k e(k theta); grid L=2048")
    L = 2048
    for m in [8, 10, 12]:
        F = np.arange(1, m + 1)
        xi = sign_patterns(m)
        S2 = np.abs(S_values(F, xi, L)) ** 2
        for s in [0.1, 0.01, 0.001]:
            ind = S2 <= s
            nu = ind.mean()
            if nu == 0:
                continue
            G = compression(F, xi, lambda js: grid_coeffs(ind, js))
            report(f"m={m} s={s}", nu, G)


def family_superlevel():
    print("== (d) superlevel sets E = {|S|^2 > Lv} (NOTE §5): large ||A_E||_HS (positive eigenvalue) but few eigenvalues below nu/2")
    L = 2048
    for m in [10, 12]:
        F = np.arange(1, m + 1)
        xi = sign_patterns(m)
        S2 = np.abs(S_values(F, xi, L)) ** 2
        for Lv in [3.0, 5.0, 7.0]:
            ind = S2 > Lv
            nu = ind.mean()
            if nu == 0:
                continue
            G = compression(F, xi, lambda js: grid_coeffs(ind, js))
            A = G - nu * np.eye(m)
            hs = np.linalg.norm(A)  # HS norm of A_E restricted to span(phi_F) (the rest of A_E is 0)
            ev = np.linalg.eigvalsh(G)
            nns_count = int(np.floor(hs ** 2 / (nu / 2) ** 2))  # NNS: sigma_{j+1}^2 <= ||A||_HS^2/(j+1) < nu^2/4 once j+1 > 4||A||^2/nu^2
            report(f"m={m} Lv={Lv}", nu, G,
                   extra=f"||A_E||_HS/nu={hs/nu:6.2f} max eig/nu={ev.max()/nu:6.2f} NNS-type count bound={nns_count}")


def family_random_arcs(seed=1):
    print("== (e) random sets: each E_omega a random union of 1-3 arcs of total length ~ U[0, 2 nu0]")
    rng = np.random.default_rng(seed)
    for m in [8, 10, 12]:
        F = np.arange(-(m // 2), m - m // 2)
        xi = sign_patterns(m)
        n_om = xi.shape[0]
        for nu0 in [0.1, 0.01, 0.001]:
            L = 4096
            ind = np.zeros((n_om, L), bool)
            for w in range(n_om):
                r = rng.integers(1, 4)
                tot = rng.uniform(0, 2 * nu0)
                for _ in range(r):
                    a = rng.uniform(0, 1)
                    ln = tot / r
                    i0 = int(a * L)
                    i1 = i0 + max(1, int(round(ln * L)))
                    idx = np.arange(i0, i1) % L
                    ind[w, idx] = True
            nu = ind.mean()
            G = compression(F, xi, lambda js: grid_coeffs(ind, js))
            report(f"m={m} nu0={nu0}", nu, G)


def family_adversarial_pairs():
    print("== (f) bathtub-adversarial sets: W = pairs subspace span{(phi_{2j-1}-phi_{2j})/sqrt2}, E = {K_W <= s}")
    L = 2048
    th = np.arange(L) / L
    for d in [4, 5, 6]:
        m = 2 * d
        F = np.arange(1, m + 1)
        xi = sign_patterns(m)
        eps = xi[:, 0::2] * xi[:, 1::2]  # (n_om, d)
        Ssum = eps.sum(axis=1)
        K = d - np.outer(Ssum, np.cos(2 * np.pi * th))  # K(omega, theta) = sum_j (1 - eps_j cos 2 pi theta)
        for frac in [0.5, 0.25, 0.1]:
            ind = K <= frac * d
            nu = ind.mean()
            if nu == 0:
                continue
            G = compression(F, xi, lambda js: grid_coeffs(ind, js))
            report(f"d={d} E={{K<={frac}d}}", nu, G)


def family_cantor():
    print("== (g) Cantor-type sets E = X_r x G, G = {theta: {q_j theta} >= eps for j=1..J}, F={-N..N}")
    L = 2 ** 14
    th = (np.arange(L) + 0.5) / L
    for (N, r) in [(5, 3), (6, 4)]:
        F = np.arange(-N, N + 1)
        m = len(F)
        xi = sign_patterns(m)
        Xr = np.all(xi[:, :r] > 0, axis=1)
        for (qs, eps) in [((4, 64), 0.25), ((3, 27, 243), 0.2), ((8, 512), 0.4)]:
            G0 = np.ones(L, bool)
            for q in qs:
                G0 &= np.mod(q * th, 1.0) >= eps
            ind = np.zeros((xi.shape[0], L), bool)
            ind[Xr] = G0
            nu = ind.mean()
            G = compression(F, xi, lambda js: grid_coeffs(ind, js))
            report(f"N={N} r={r} q={qs} eps={eps}", nu, G)


if __name__ == "__main__":
    family_lemma25()
    family_nns_example()
    family_sublevel()
    family_superlevel()
    family_random_arcs()
    family_adversarial_pairs()
    family_cantor()
