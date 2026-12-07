"""N1b: Lemma B with enlarged decomposition space. u ranges over V_N, but u0, u1 may range over V_{N'} (N' >> N),
so the computed K_2 converges (as N' grows) to the true K_2 restricted to u in V_N. Also a dilated Hermite basis
(h_n(x/s)/sqrt(s), whose FT is sqrt(s) (-i)^n h_n(s xi)) to adapt to the anisotropic box (p != q).
"""
import numpy as np
from common import hermite_matrix, weight_gram, parallel_sum, gen_eig_extremes, phase


def grams(p, q, k0, m, Nbig, s, taus, dx=0.004):
    # space side: basis g_n(x) = h_n(x/s)/sqrt(s); Fourier side: hat g_n(xi) = sqrt(s) (-i)^n h_n(s xi)
    Lx = s * (np.sqrt((2 * Nbig + 1) / (2 * np.pi)) + 4)
    Lxi = (np.sqrt((2 * Nbig + 1) / (2 * np.pi)) + 4) / s
    x = np.arange(-Lx, Lx + dx * s / 2, dx * s)
    xi = np.arange(-Lxi, Lxi + dx / s / 2, dx / s)
    Hx = hermite_matrix(Nbig, x / s) / np.sqrt(s)
    Hxi = hermite_matrix(Nbig, s * xi) * np.sqrt(s)
    d = phase(Nbig)
    ax, axi = 1 + x * x, 1 + xi * xi

    def G(wx, wxi):
        A = weight_gram(Hx, wx, dx * s)
        B = weight_gram(Hxi, wxi, dx / s)
        B = ((np.conj(d)[:, None] * B) * d[None, :]).real
        return A + B

    G0 = G(ax ** (p * k0), axi ** (q * k0))
    G1 = G(ax ** (p * m), axi ** (q * m))
    out = {}
    for t in taus:
        Gn = G(np.minimum(ax ** (p * k0), t * t * ax ** (p * m)), np.minimum(axi ** (q * k0), t * t * axi ** (q * m)))
        out[t] = (G0, G1, Gn)
    return out


if __name__ == "__main__":
    p, q, k0, m = 3, 1.5, 1 / 1.5, 2.0
    taus = [1e-4, 3.16e-4, 1e-3, 3.16e-3, 1e-2, 3.16e-2]
    for s in [1.0, 0.5]:
        for N, Nbig in [(120, 120), (120, 240), (120, 400), (200, 200), (200, 400)]:
            gr = grams(p, q, k0, m, Nbig, s, taus)
            vals = []
            for t in taus:
                G0, G1, Gn = gr[t]
                P = parallel_sum(G0, t * t * G1)[:N, :N]
                lo, hi = gen_eig_extremes(P, Gn[:N, :N])
                vals.append(hi)
            print(f"s={s} N={N} N'={Nbig}: sup K2^2/N_tau^2 per tau:", " ".join(f"{v:.3f}" for v in vals), flush=True)
