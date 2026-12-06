"""Discrete equilibrium of solver (II) on the Table 2 meshes (kernel of the k = 0 operator of radial_fp.operator),
compared with the exact max e^H/||e^H||_1. The suprema at depth delta = 0.3 in out_table2_windows_II.txt level off
at the discrete value, which differs from the exact one by quadrature error of a few 1e-6. Evidence only."""
import numpy as np

from radial_fp import build_faces, equilibrium_max, operator

if __name__ == "__main__":
    for g, T in [(1e4, 1.0), (1e5, 1.0), (1e5, 4.0)]:
        ell = np.sqrt(1.0 + T * (g - 8.0) / 2.0)
        faces = build_faces(g, ell + 10.0 + 4.0 * np.sqrt(T), h_far=g ** -0.5)
        c, hc, lo, di, up, ang = operator(faces, g)
        # zero flux through every face: lo[i+1] Q_i = up[i] Q_{i+1}
        logQ = np.concatenate([[0.0], np.cumsum(np.log(lo[1:]) - np.log(up[:-1]))])
        Q = np.exp(logQ - logQ.max())
        Q /= Q.sum()
        dens = Q / (2.0 * np.pi * c * hc)
        print(f"(gamma, T) = ({g:.0e}, {T:g}): discrete equilibrium, max density = {dens.max():.7f}; "
              f"exact max e^H/||e^H||_1 = {equilibrium_max(g):.7f}", flush=True)
