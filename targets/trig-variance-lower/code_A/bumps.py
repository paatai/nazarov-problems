"""Bump lemma (Lemma 4.3) and site choice of Section 4.4 for m = 2 (evidence only).

chi(lambda) = exp(-1 / (1 - (4|lambda|)^2)) for |lambda| < 1/4 (even, >= 0, support in {|lambda| <= 1/4}).
Phi_c(u) = S_L^{-1} sum_k chi(k/L) e^{i k.(u-c)/L},  S_L = sum_k chi(k/L),
<Phi_c, Phi_c'>_H = (D / S_L^2) sum_k chi(k/L)^2 e^{i k.(c'-c)/L},   D = #Lambda_L.
Reports: min of Phi_0 on the disc |v| <= 4; the diagonal Gram entry; for sites on the lattice rho' Z^2 / 2 pi L Z^2,
the off-diagonal Gram row sum and the tail sum of sup_{|v|<=3} |Phi_{c_j}(c_i + v)| over j != i (the C^0 part of (H5)(iv)).
"""
import numpy as np


def chi(lam):
    s = 4.0 * np.sqrt((lam ** 2).sum(-1))
    out = np.zeros_like(s)
    inside = s < 1
    out[inside] = np.exp(-1.0 / (1.0 - s[inside] ** 2))
    return out


def setup(L, cutoff):
    r = np.arange(-L, L + 1)
    K = np.array(np.meshgrid(r, r, indexing="ij")).reshape(2, -1).T.astype(float)
    if cutoff == "ball":
        K = K[(K ** 2).sum(1) <= L * L + 1e-9]
    D = len(K)
    w = chi(K / L)
    keep = w > 0
    return K[keep], w[keep], D


def phi(u, K, w, L):
    # u: (n,2) points relative to the centre
    S = w.sum()
    return (np.cos(u @ K.T / L) * w).sum(1) / S


def gram(dc, K, w, L, D):
    S = w.sum()
    return D / S ** 2 * (np.cos(dc @ K.T / L) * w ** 2).sum(1)


def run(L, rho, cutoff):
    K, w, D = setup(L, cutoff)
    t = np.linspace(-4, 4, 81)
    V = np.array(np.meshgrid(t, t, indexing="ij")).reshape(2, -1).T
    V = V[(V ** 2).sum(1) <= 16]
    min_phi = phi(V, K, w, L).min()
    nL = int(np.floor(2 * np.pi * L / rho))
    rp = 2 * np.pi * L / nL
    idx = np.arange(nL)
    I = np.array(np.meshgrid(idx, idx, indexing="ij")).reshape(2, -1).T
    I = (I + nL // 2) % nL - nL // 2  # minimal representatives
    C = I * rp
    C = C[(I != 0).any(1)]
    g0 = gram(np.zeros((1, 2)), K, w, L, D)[0]
    row = np.abs(gram(C, K, w, L, D)).sum()
    t3 = np.linspace(-3, 3, 13)
    B3 = np.array(np.meshgrid(t3, t3, indexing="ij")).reshape(2, -1).T
    B3 = B3[(B3 ** 2).sum(1) <= 9]
    tail = sum(np.abs(phi(B3 - c, K, w, L)).max() for c in C)
    return min_phi, g0, row, tail, nL ** 2


CASES = [(16, 8), (16, 16), (32, 8), (32, 16), (64, 8), (64, 16), (64, 32), (128, 32), (128, 64), (256, 64)]

if __name__ == "__main__":
    for cutoff in ["cube", "ball"]:
        for L, rho in CASES:
            mp, g0, row, tail, J = run(L, rho, cutoff)
            print(f"{cutoff} L={L} rho={rho} J={J}: min_B4 Phi={mp:.3f}  G_ii={g0:.2f}  "
                  f"sum_j!=i |G_ij|={row:.3f}  sum_j!=i sup_B3 |Phi_j|={tail:.4f}", flush=True)
