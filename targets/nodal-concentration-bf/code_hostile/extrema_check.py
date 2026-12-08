"""Scale check of the simulation: variance of F and density of local maxima vs the BF value 1/(pi*2*sqrt(3)) (evidence only)."""
import numpy as np
from scipy import ndimage
import tile_transfer_sim as T

h = 0.04; L = 64.0; margin = 6.0
n_core = int(round(L / h)); n_marg = int(round(margin / h)); n = n_core + 2 * n_marg
nfft = 1 << int(np.ceil(np.log2(n + 2 * n_marg)))
W = T.rng.standard_normal((nfft, nfft)) * h
k = (np.arange(nfft) + nfft // 2) % nfft - nfft // 2
X, Y = np.meshgrid(k * h, k * h, indexing="ij")
q = np.sqrt(2 / np.pi) * np.exp(-(X**2 + Y**2))
F = np.fft.irfft2(np.fft.rfft2(W) * np.fft.rfft2(q), s=W.shape)[n_marg:n_marg + n_core, n_marg:n_marg + n_core]
print("Var F (should be ~1):", F.var())
mx = (F == ndimage.maximum_filter(F, size=3)) & (F > ndimage.minimum_filter(F, size=3))
print("local max density:", mx[1:-1, 1:-1].sum() / L**2, " theory (BF) 1/(2*sqrt(3)*pi) =", 1 / (2 * np.sqrt(3) * np.pi))
