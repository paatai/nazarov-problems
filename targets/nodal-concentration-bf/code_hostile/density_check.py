"""Check that the grid component counter reproduces a stable density on large boxes (evidence only)."""
import numpy as np
import tile_transfer_sim as T

for rep in range(2):
    h = 0.04; L = 96.0; margin = 6.0
    n_core = int(round(L / h)); n_marg = int(round(margin / h)); n = n_core + 2 * n_marg
    nfft = 1 << int(np.ceil(np.log2(n + 2 * n_marg)))
    W = T.rng.standard_normal((nfft, nfft)) * h
    k = (np.arange(nfft) + nfft // 2) % nfft - nfft // 2
    X, Y = np.meshgrid(k * h, k * h, indexing="ij")
    q = np.sqrt(2 / np.pi) * np.exp(-(X**2 + Y**2))
    F = np.fft.irfft2(np.fft.rfft2(W) * np.fft.rfft2(q), s=W.shape)[n_marg:n_marg + n_core, n_marg:n_marg + n_core]
    for side in [8, 16, 32, 64, 96]:
        m = int(round(side / h))
        cnt = T.count_inside(F[:m, :m])
        print(f"rep {rep}: box side {side}: N = {cnt}, N/area = {cnt/side**2:.4f}")
