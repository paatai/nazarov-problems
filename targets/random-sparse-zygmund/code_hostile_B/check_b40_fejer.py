"""Hostile check of Lemma B4.0 (Fejer approximation of pulled-back grid sets).

For random k-grid sets B in T^K (K = 1, 2, 3), random D in (Z\\0)^K (both signs) and L in
{1,...,64}: Psi = sum_{cells in B} prod_j sigma_L chi_{c_j}(D_j x).
  * Psi is evaluated on a grid from the product formula (independent of its spectral formula);
    we check 0 <= Psi <= 1 and that its DFT vanishes off P(D;L) and matches the spectral formula.
  * ||e||_1 and ||e||_2^2 are computed exactly (E = B^{(D)} is an explicit union of arcs):
      ||e||_1   = mu(E) + hatPsi(0) - 2<chi_E, Psi>      (valid because 0 <= Psi <= 1)
      ||e||_2^2 = mu(E) - 2<chi_E, Psi> + ||Psi||_2^2
    and compared with the bound K k (2 + log L) / (4 L).
"""
import itertools
import sys
import numpy as np

from hb_common import arc_fhat, union_fhat, random_partition, partition_cells, gridset_arcs, fejer_weights


def psi_spectrum(cut_list, B, D, L):
    nu, w = fejer_weights(L)
    F = []
    for cuts in cut_list:
        cells = partition_cells(cuts)
        F.append(np.array([w * arc_fhat(a, b, nu) for (a, b) in cells]))  # (k_j, 2L+1)
    K = len(D)
    Bf = B.astype(float)
    if K == 1:
        T = np.einsum("a,ax->x", Bf, F[0])
    elif K == 2:
        T = np.einsum("ab,ax,by->xy", Bf, F[0], F[1])
    else:
        T = np.einsum("abc,ax,by,cz->xyz", Bf, F[0], F[1], F[2])
    spec = {}
    for idx in itertools.product(range(2 * L + 1), repeat=K):
        r = int(sum(int(nu[i]) * int(d) for i, d in zip(idx, D)))
        spec[r] = spec.get(r, 0.0) + T[idx]
    return spec, F


def psi_on_grid(cut_list, B, D, L, F, G):
    """Psi(t/G), t = 0..G-1, from the product formula."""
    nu, _ = fejer_weights(L)
    t = np.arange(G)
    vals = []
    for (cuts, d, Fj) in zip(cut_list, D, F):
        # g_c(u) = sum_nu F[c,nu] e(nu u / G), u = 0..G-1 ; then sigma_L chi_c(D_j t/G) = g_c(D_j t mod G)
        coeff = np.zeros((Fj.shape[0], G), dtype=complex)
        coeff[:, nu % G] = Fj
        g = np.fft.ifft(coeff, axis=1) * G
        u = (int(d) * t) % G
        vals.append(g[:, u].real)  # (k_j, G)
    K = len(D)
    if K == 1:
        P = np.einsum("a,at->t", B.astype(float), vals[0])
    elif K == 2:
        P = np.einsum("ab,at,bt->t", B.astype(float), vals[0], vals[1])
    else:
        P = np.einsum("abc,at,bt,ct->t", B.astype(float), vals[0], vals[1], vals[2])
    return P


def main():
    rng = np.random.default_rng(20261209)
    worst_ratio = 0.0
    worst_case = None
    min_psi, max_psi = 1.0, 0.0
    max_offspec = 0.0
    max_specdiff = 0.0
    max_l2_over_l1 = 0.0
    rows = []
    trials = 0
    for K in (1, 2, 3):
        for L in (1, 2, 4, 8, 16, 32, 64):
            if K == 3 and L > 16:
                continue
            for rep in range(12 if K < 3 else 6):
                k_list = [int(rng.integers(1, 7)) for _ in range(K)]
                k = max(k_list)
                cut_list = [random_partition(kj, rng) for kj in k_list]
                B = rng.random(tuple(k_list)) < 0.5
                if not B.any():
                    B.flat[0] = True
                Dmax = 40 if K < 3 else 12
                D = [int(rng.integers(1, Dmax + 1)) * int(rng.choice([-1, 1])) for _ in range(K)]
                spec, F = psi_spectrum(cut_list, B, D, L)
                arcs = gridset_arcs(cut_list, B, D)
                muE = sum(b - a for a, b in arcs)
                rs = np.array(sorted(spec.keys()))
                psihat = np.array([spec[int(r)] for r in rs])
                chihat = union_fhat(arcs, rs)
                inner = float(np.real(np.sum(chihat * np.conj(psihat))))
                psi0 = float(np.real(spec.get(0, 0.0)))
                normpsi2 = float(np.sum(np.abs(psihat) ** 2))
                e1 = muE + psi0 - 2 * inner
                e22 = muE - 2 * inner + normpsi2
                bound = K * k * (2 + np.log(L)) / (4 * L)
                ratio = e1 / bound
                # grid check
                R = L * sum(abs(d) for d in D)
                G = 1 << int(np.ceil(np.log2(4 * R + 8)))
                G = max(G, 4096)
                P = psi_on_grid(cut_list, B, D, L, F, G)
                min_psi = min(min_psi, P.min())
                max_psi = max(max_psi, P.max())
                Ph = np.fft.fft(P) / G  # Ph[r mod G] = hatPsi(r)
                mask = np.zeros(G, dtype=bool)
                mask[rs % G] = True
                max_offspec = max(max_offspec, float(np.abs(Ph[~mask]).max()) if (~mask).any() else 0.0)
                max_specdiff = max(max_specdiff, float(np.abs(Ph[rs % G] - psihat).max()))
                if e1 > 0:
                    max_l2_over_l1 = max(max_l2_over_l1, e22 / e1)
                trials += 1
                if ratio > worst_ratio:
                    worst_ratio = ratio
                    worst_case = (K, L, k_list, D, e1, bound)
                rows.append((K, L, k, e1, e22, bound, ratio))
    print(f"trials = {trials}")
    print(f"min Psi on grids = {min_psi:.3e}, max Psi on grids = {max_psi:.12f}")
    print(f"max |DFT(Psi)| off P(D;L) = {max_offspec:.2e}; max |DFT - spectral formula| = {max_specdiff:.2e}")
    print(f"max ||e||_2^2 / ||e||_1 = {max_l2_over_l1:.4f}  (must be <= 1)")
    print(f"max ||e||_1 / (K k (2+log L)/(4L)) = {worst_ratio:.4f} at K,L,k_list,D = {worst_case[:4]}")
    print("K  L   mean ratio  max ratio   (ratio = ||e||_1 / bound)")
    for K in (1, 2, 3):
        for L in (1, 2, 4, 8, 16, 32, 64):
            rr = [r[6] for r in rows if r[0] == K and r[1] == L]
            if rr:
                print(f"{K}  {L:2d}  {np.mean(rr):9.4f}  {np.max(rr):9.4f}")
    ok = (min_psi > -1e-9) and (max_psi < 1 + 1e-9) and (max_offspec < 1e-9) and (worst_ratio <= 1.0) and (max_l2_over_l1 <= 1 + 1e-9)
    print("LEMMA B4.0 CHECK:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
