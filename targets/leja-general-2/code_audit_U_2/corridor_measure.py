# Curated by Paata Ivanisvili
# Hostile audit no. 2 of n162_U: test of Lemma 9 (harmonic measure from infinity of the clusters, corridor against direct passage through the layers).
# Discs of radius eps*d(c) at the sites (and, with tree=1, a second disc at distance d(c)/10), central disc of radius 0.02 r_0.
# Equilibrium charges in the point charge approximation (error O(eps)).  Output: log(1/omega) of the centre and of the smallest cluster, increments per layer,
# compared with the claimed upper bound pi*log(X)/alpha per layer (sector of opening alpha) and with pi*log(X)/(2 alpha) (full corridor).
import numpy as np, sys
def layer(p, al):
    b = np.cos(al / 2); th = np.pi * (np.arange(p) + .5) / p; t = 2 * np.arccos(b * np.cos(th)); return np.exp(1j * t), np.sin(th) / (p * np.sin(t / 2))
def measures(p, P0, M, eps=0.002, tree=0, gap=2.0):
    al = gap / np.sqrt(p); X = 1 + P0 / p; L, d = layer(p, al); r = X ** (np.arange(M) - M + 0.)
    c = (r[:, None] * L[None, :]).ravel(); dd = (r[:, None] * d[None, :]).ravel(); lay = np.repeat(np.arange(M), p)
    if tree: c = np.concatenate([c, c + dd / 10]); dd = np.concatenate([dd, dd]); lay = np.concatenate([lay, lay])
    c = np.concatenate([[0], c]); s = np.concatenate([[0.02 * r[0]], eps * dd]); lay = np.concatenate([[-1], lay])
    A = np.abs(c[:, None] - c[None, :]); np.fill_diagonal(A, s); w = np.linalg.solve(-np.log(A), np.ones(len(c))); w /= w.sum(); return w, lay, X, al
if __name__ == "__main__":
    for p, P0, Ms, tree in [(64, 16, (4, 8, 12, 16, 24, 32), 0), (128, 16, (4, 8, 12, 16, 24, 32), 0), (256, 16, (4, 8, 12, 16, 20), 0), (64, 16, (4, 8, 12, 16, 24), 1), (128, 16, (4, 8, 12, 16), 1)]:
        prev = None
        for M in Ms:
            w, lay, X, al = measures(p, P0, M, tree=tree); a = np.log(1 / w[0]); m = np.log(1 / w.min())
            inc = "" if prev is None else f", increments per layer: centre {(a-prev[1])/(M-prev[0]):.3f}, minimum {(m-prev[2])/(M-prev[0]):.3f}"
            print(f"p={p} P0={P0} tree={tree} M={M}: log(1/omega_centre)={a:.2f}, log(1/min omega)={m:.2f} (layer {lay[w.argmin()]}){inc}; bound pi logX/alpha={np.pi*np.log(X)/al:.3f}, full corridor pi logX/(2alpha)={np.pi*np.log(X)/(2*al):.3f}", flush=True)
            prev = (M, a, m)
