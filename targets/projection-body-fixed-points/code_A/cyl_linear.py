"""Linearisation of the normalised Pi-map at the unit cylinder, in the diffuse direction (bodies of revolution).
L m = T0^{-1} * [ 4 B Phi_#(|v x w| (unif. equator) x m) ],  B = pi/2, T0 = diag(4,4,pi).
Prints the Perron eigenvalue and the eigenvector shape."""
import numpy as np, json, sys
from rev_zonoid import RevGrid
res = {}
for (N, Nphi) in [(60, 256), (120, 512), (200, 768)]:
    G = RevGrid(N=N, Nphi=Nphi, sub=1)
    B = np.pi / 2
    M = np.zeros((N, N))
    for k in range(N):
        e = np.zeros(N); e[k] = 1.0
        ms = G.src_masses(e)
        md = np.zeros(N)
        wts = (ms[:, None] * G.EQ_w) * (4 * B)
        np.add.at(md, G.EQ_bins.ravel(), wts.ravel())
        _, _, out = G.apply_T(0.0, 0.0, md, 1 / 4.0, 1 / np.pi)
        M[:, k] = out
    ev, V = np.linalg.eig(M)
    i = np.argmax(ev.real)
    v = np.abs(V[:, i].real); v /= v.sum()
    # left eigenvector
    evl, W = np.linalg.eig(M.T)
    j = np.argmax(evl.real); w = np.abs(W[:, j].real); w /= w.max()
    res[f"N{N}_phi{Nphi}"] = dict(perron=float(ev[i].real), second=float(sorted(ev.real)[-2]),
                                  vec_density_over_sin=[float(x) for x in (v / (G.edges[1]-G.edges[0]) / np.sin(G.th))[::max(1, N//10)]],
                                  left_min=float(w.min()), left_max=float(w.max()))
    print(N, Nphi, "Perron eigenvalue:", ev[i].real, " 2nd:", sorted(ev.real)[-2], " left-vec min/max:", w.min(), w.max())
json.dump(res, open("cyl_linear.json", "w"), indent=1)
