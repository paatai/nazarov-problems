"""Hostile audit A, bandlimited-variance-upper: Monte Carlo of Var N for the band-limited ensemble on the round S^2.

Evidence only.  f_T = sum over l(l+1) <= T^2 (alpha = 0, V = 0) of iid N(0,1) times a real orthonormal basis of degree-l
harmonics.  Nodal domains are counted on a (theta, phi) grid with Ntheta = 8T, Nphi = 16T (about 16 points per
wavelength): {f > 0} with 8-connectivity, {f < 0} with 4-connectivity, periodic in phi, and one extra node at each pole
(the exact pole value) joined to the same-sign points of the first/last ring.  On S^2, N = Omega - 1.
Predictions: Var N >= c T^2 (lower bound, [BV]); Var N <= C T^3 (V2); Var N <= C T^{5/2} (V3 on S^2).
Counter checks: (i) zonal and sectoral harmonics with known nodal-domain counts (tesseral harmonics are not used: their
nodal lines cross, a non-generic configuration on which any grid count is ambiguous); (ii) the same random samples
counted at the base grid and at the doubled grid (discretization error).
Run: OMP_NUM_THREADS=2 nice -n 10 python3 mc_var_s2.py > mc_var_s2_output.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import time
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import sph_harm_y

S8 = np.ones((3, 3), dtype=bool)
S4 = ndimage.generate_binary_structure(2, 1)


def count_sign(mask, pole_n, pole_s, eight):
    lab, n = ndimage.label(mask, structure=S8 if eight else S4)
    if n == 0:
        return int(pole_n) + int(pole_s)
    Nphi = mask.shape[1]
    a, b = [], []
    # periodic seam in phi
    L0, L1 = lab[:, 0], lab[:, -1]
    k = (L0 > 0) & (L1 > 0)
    a.append(L0[k]); b.append(L1[k])
    if eight:
        for sh in (1, -1):
            L1s = np.roll(L1, sh)
            k = (L0 > 0) & (L1s > 0)
            if sh == 1:
                k[0] = False
            else:
                k[-1] = False
            a.append(L0[k]); b.append(L1s[k])
    nodes = n + 1
    extra = 0
    if pole_n:
        r = lab[0][lab[0] > 0]
        a.append(r); b.append(np.full_like(r, nodes)); nodes += 1; extra += 1
    if pole_s:
        r = lab[-1][lab[-1] > 0]
        a.append(r); b.append(np.full_like(r, nodes)); nodes += 1; extra += 1
    a = np.concatenate(a); b = np.concatenate(b)
    g = coo_matrix((np.ones(len(a)), (a, b)), shape=(nodes, nodes))
    nc, _ = connected_components(g, directed=False)
    return nc - 1  # label 0 (background) is an isolated node


def count_domains(F, fn, fs):
    pos = count_sign(F > 0, fn > 0, fs > 0, True)
    neg = count_sign(F < 0, fn < 0, fs < 0, False)
    return pos + neg


class Synth:
    def __init__(self, L, Nth, Nph):
        self.L, self.Nth, self.Nph = L, Nth, Nph
        self.th = (np.arange(Nth) + 0.5) * np.pi / Nth
        # A[m] : (Nth, L-m+1) real orthonormal Legendre parts, l = m..L
        self.A = []
        for m in range(L + 1):
            ls = np.arange(m, L + 1)
            Y = sph_harm_y(ls[None, :], m, self.th[:, None], 0.0).real
            self.A.append(Y)
        ls = np.arange(0, L + 1)
        self.pole_n = sph_harm_y(ls, 0, 0.0, 0.0).real
        self.pole_s = sph_harm_y(ls, 0, np.pi, 0.0).real

    def coeffs(self, rng, S):
        L = self.L
        g0 = rng.standard_normal((L + 1, S))
        cs = [None] + [rng.standard_normal((L - m + 1, S)) + 1j * rng.standard_normal((L - m + 1, S))
                       for m in range(1, L + 1)]
        return g0, cs

    def sample(self, rng, S, co=None):
        L, Nth, Nph = self.L, self.Nth, self.Nph
        g0, cs = self.coeffs(rng, S) if co is None else co
        H = np.zeros((S, Nth, Nph // 2 + 1), dtype=complex)
        H[:, :, 0] = (self.A[0] @ g0).T
        fn = self.pole_n @ g0
        fs = self.pole_s @ g0
        for m in range(1, L + 1):
            c = cs[m]
            # real basis sqrt(2) Y_l^m(theta) (cos m phi, sin m phi); irfft convention below
            H[:, :, m] = (self.A[m] @ c).T * (np.sqrt(2) / 2)
        F = np.fft.irfft(H * Nph, n=Nph, axis=2)
        # m = 0 term: irfft of H[...,0]*Nph gives H0 (mean term counted once) -- correct for the mean;
        # m >= 1 terms: irfft gives 2 Re(H_m e^{i m phi}) = sqrt(2) Re(c Y e^{i m phi}), as required.
        return F, fn, fs


def counter_check():
    print("Counter check on real harmonics (expected counts in brackets)")
    Nth, Nph = 128, 256
    th = (np.arange(Nth) + 0.5) * np.pi / Nth
    ph = np.arange(Nph) * 2 * np.pi / Nph
    TH, PH = np.meshgrid(th, ph, indexing="ij")
    for (l, m) in ((10, 0), (11, 0), (25, 0), (9, 9), (20, 20)):
        F = (sph_harm_y(l, m, TH, PH)).real
        fn = sph_harm_y(l, m, 0.0, 0.0).real
        fs = sph_harm_y(l, m, np.pi, 0.0).real
        if m == 0:
            exp = l + 1
        else:
            exp = (l - m + 1) * 2 * m
        # poles are on the nodal set when m > 0; use the ring sign there
        if m > 0:
            fn, fs = 0.0, 0.0
        print(f"  Y_{l}^{m} (real part): counted {count_domains(F, fn, fs)}  [{exp}]")


def resolution_check(rng):
    print("Resolution check: same samples counted on grids (8T,16T) and (16T,32T)")
    for T, ns in ((16, 200), (32, 100), (64, 40)):
        L = max(l for l in range(0, T + 1) if l * (l + 1) <= T * T)
        s1, s2 = Synth(L, 8 * T, 16 * T), Synth(L, 16 * T, 32 * T)
        d = []
        for _ in range(ns // 10):
            co = s1.coeffs(rng, 10)
            F1, a1, b1 = s1.sample(rng, 10, co)
            F2, a2, b2 = s2.sample(rng, 10, co)
            for s in range(10):
                n1, n2 = count_domains(F1[s], a1[s], b1[s]), count_domains(F2[s], a2[s], b2[s])
                d.append((n1, n2))
        d = np.array(d, dtype=float)
        print(f"  T={T}: mean count base {d[:, 0].mean():.2f}, doubled {d[:, 1].mean():.2f}, "
              f"mean |diff| {np.abs(d[:, 0] - d[:, 1]).mean():.3f}, max |diff| {np.abs(d[:, 0] - d[:, 1]).max():.0f}")


def main():
    counter_check()
    rng = np.random.default_rng(20261221)
    resolution_check(rng)
    plan = [(8, 4000), (16, 4000), (32, 3000), (64, 1500), (96, 800)]
    print("Monte Carlo, alpha = 0, V = 0, l(l+1) <= T^2")
    print("   T  nsamp   E N/T^2     Var N/T^2 (+-se)     Var N/T^2.5   Var N/T^3   secs")
    for T, ns in plan:
        L = max(l for l in range(0, T + 1) if l * (l + 1) <= T * T)
        syn = Synth(L, 8 * T, 16 * T)
        t0 = time.time()
        Ns = []
        done = 0
        bs = max(1, min(50, int(1e7 // (8 * T * 16 * T))))
        while done < ns:
            S = min(bs, ns - done)
            F, fn, fs = syn.sample(rng, S)
            for s in range(S):
                Ns.append(count_domains(F[s], fn[s], fs[s]) - 1)
            done += S
        Ns = np.array(Ns, dtype=float)
        v = Ns.var(ddof=1)
        mu4 = np.mean((Ns - Ns.mean()) ** 4)
        se = np.sqrt(max(mu4 - v * v, 0) / len(Ns))
        print(f"  {T:3d}  {ns:5d}  {Ns.mean() / T**2:8.4f}   {v / T**2:8.4f} (+-{se / T**2:.4f})   "
              f"{v / T**2.5:9.4f}   {v / T**3:9.5f}   {time.time() - t0:5.0f}", flush=True)


if __name__ == "__main__":
    main()
