"""Discretised sanity check of the deterministic step (5.1) of Theorem 1 for Bargmann-Fock (evidence only).

F = q*W, F_r = (q chi_r)*W, G_r = F - F_r on a grid (white noise on cells, FFT convolution, margins cropped).
For each tile Q_j (side s) we compute
  - N_F(j): number of nodal components of F contained in the open tile (= number of sign domains of F compactly inside
    the tile; NS 2016 outer-boundary bijection), grid proxy with 4-connectivity for {F>0} and 8-connectivity for {F<0};
  - stable_j: grid proxy of Crit_mu(F_r; Q_j) = empty  (min over grid points of max(|F_r|, |grad F_r|) > mu);
  - Y_j = stable_j * N(F_r; Q_j^-), Q_j^- = tile shrunk by 1 on each side;
  - g_j = sup_{Q_j} |G_r|.
Lemma 2 predicts N_F(j) >= Y_j whenever stable_j and g_j < mu.  We report violations (should be 0 up to discretisation),
the fraction of stable tiles, and the sums in (5.1).
"""
import numpy as np
from scipy import ndimage

rng = np.random.default_rng(20261208)


def chi(t):
    """Smooth radial cutoff: 1 on [0,1], 0 on [2,inf), C^infty in between."""
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    out[t <= 1] = 1.0
    mid = (t > 1) & (t < 2)
    u = t[mid] - 1.0
    a = np.exp(-1.0 / np.maximum(1 - u, 1e-300))
    b = np.exp(-1.0 / np.maximum(u, 1e-300))
    out[mid] = a / (a + b)
    return out


def count_inside(sign_block):
    """Number of sign domains of a block not touching the block boundary."""
    pos = sign_block > 0
    neg = ~pos
    s4 = ndimage.generate_binary_structure(2, 1)
    s8 = ndimage.generate_binary_structure(2, 2)
    total = 0
    for mask, st in ((pos, s4), (neg, s8)):
        lab, n = ndimage.label(mask, structure=st)
        if n == 0:
            continue
        border = np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))
        total += n - np.count_nonzero(border)
    return total


def run(h=0.04, ntiles=12, s=8.0, r=2.0, mu=0.05, margin=6.0, seed_shift=0):
    n_tile = int(round(s / h))
    n_core = ntiles * n_tile
    n_marg = int(round(margin / h))
    n = n_core + 2 * n_marg
    nfft = 1 << int(np.ceil(np.log2(n + 2 * n_marg)))
    W = rng.standard_normal((nfft, nfft)) * h  # white noise mass of each cell
    k = (np.arange(nfft) + nfft // 2) % nfft - nfft // 2
    X, Y = np.meshgrid(k * h, k * h, indexing="ij")
    R = np.hypot(X, Y)
    q = np.sqrt(2 / np.pi) * np.exp(-R**2)
    qr = q * chi(R / r)
    Wf = np.fft.rfft2(W)
    F = np.fft.irfft2(Wf * np.fft.rfft2(q), s=W.shape)
    Fr = np.fft.irfft2(Wf * np.fft.rfft2(qr), s=W.shape)
    sl = slice(n_marg, n_marg + n_core)
    F, Fr = F[sl, sl], Fr[sl, sl]
    G = F - Fr
    gx, gy = np.gradient(Fr, h)
    crit = np.maximum(np.abs(Fr), np.hypot(gx, gy))
    res = []
    shrink = int(round(1.0 / h))
    for a in range(ntiles):
        for b in range(ntiles):
            blk = (slice(a * n_tile, (a + 1) * n_tile + 1), slice(b * n_tile, (b + 1) * n_tile + 1))
            if blk[0].stop > n_core or blk[1].stop > n_core:
                continue
            NF = count_inside(F[blk])
            stable = crit[blk].min() > mu
            inner = (slice(blk[0].start + shrink, blk[0].stop - shrink), slice(blk[1].start + shrink, blk[1].stop - shrink))
            Nr_inner = count_inside(Fr[inner])
            g = np.abs(G[blk]).max()
            res.append((NF, stable, Nr_inner, g))
    return res, float(np.sqrt(np.mean(G**2)))


if __name__ == "__main__":
    for (r, mu) in [(1.5, 0.05), (2.0, 0.05), (2.0, 0.02)]:
        allres = []
        sd = []
        for rep in range(3):
            res, g_sd = run(r=r, mu=mu)
            allres += res
            sd.append(g_sd)
        arr = np.array([(a, int(b), c, d) for a, b, c, d in allres], dtype=float)
        NF, st, Nr, g = arr.T
        good = (st > 0) & (g < mu)
        Yj = st * Nr
        viol = int(np.sum(good & (NF < Yj)))
        print(f"r={r}, mu={mu}: tiles={len(arr)}, sd(G_r)~{np.mean(sd):.2e} (theory <= e^(-r^2)={np.exp(-r*r):.2e}), "
              f"max sup|G_r|={g.max():.3e}")
        print(f"   stable fraction={st.mean():.3f}, good (stable & sup|G|<mu) fraction={good.mean():.3f}, "
              f"violations of N_F>=Y_j on good tiles: {viol}")
        print(f"   mean N_F per tile={NF.mean():.2f} (per unit area {NF.mean()/64:.4f}), mean Y_j={Yj.mean():.2f}, "
              f"sum_j N_F={NF.sum():.0f} >= sum_good Y_j={np.sum(Yj*good):.0f}")
