"""Evidence for constructor_B2.md, section 7 (Theorem 1, Remark 4); no proof depends on it.

For one pair (a, b) and the sets of mlb_pieces.py, computes over spatial centres v (grid with steps s1, s2) and over all frequency
centres theta on the P-grid:
    U = max_{v, theta} Pi_{a,b}(R; v, theta)                                   (no restriction on theta)
    A = max_{v, theta : theta + E_{a,b} misses both axes} Pi_{a,b}(R; v, theta)   (axis-avoiding boxes)
    Z = max_v Pi_{a,b}(R; v, 0)
G_v is the exact DFT of the finitely supported 1_R w_{a,b}(. - v) on the P-grid; box integrals are Riemann sums with cell 1/P^2,
computed for all theta at once by one FFT correlation with the indicator of D_{a,b}.
Usage: python3 mlb_theta.py kinds N a b [P] [s1] [s2]
"""
import sys
import numpy as np
import scipy.fft as sfft
from mlb_pieces import build


def betahat(x):
    y = np.pi * np.asarray(x, dtype=float) / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def shell(P, a, lo_f=0.5, hi_f=1.0):
    t = np.minimum(np.arange(P), P - np.arange(P)) / P
    return (t >= lo_f * 2.0 ** (-a)) & (t < hi_f * 2.0 ** (-a))


def run(kind, N, a, b, P, s1, s2):
    R, off = build(N, kind)
    side = R.shape[0]
    k = np.arange(side) - off
    D = np.outer(shell(P, a), shell(P, b)).astype(float)
    FD = np.conj(sfft.fft2(D, workers=2))
    avoid1 = ~shell(P, a, 3 / 8, 9 / 8)[(-np.arange(P)) % P]   # 0 not in theta_1 + S'_a
    avoid2 = ~shell(P, b, 3 / 8, 9 / 8)[(-np.arange(P)) % P]
    mask = np.outer(avoid1, avoid2)
    U = A = Z = 0.0
    argU = argA = argZ = None
    for v1 in range(-off, side - off, s1):
        w1 = betahat((k - v1) / 2.0 ** a)
        for v2 in range(-off, side - off, s2):
            w2 = betahat((k - v2) / 2.0 ** b)
            f = np.zeros((P, P))
            f[:side, :side] = R * np.outer(w1, w2)
            G = np.abs(sfft.fft2(f, workers=2))
            box = np.real(sfft.ifft2(sfft.fft2(G, workers=2) * FD, workers=2)) / P ** 2   # box[theta] ~ integral of G over theta + D
            u = box.max()
            am = np.where(mask, box, -1).max()
            z = box[0, 0]
            if u > U: U, argU = u, (v1, v2, np.unravel_index(np.argmax(box), box.shape))
            if am > A: A, argA = am, (v1, v2)
            if z > Z: Z, argZ = z, (v1, v2)
    return U, argU, A, argA, Z, argZ


if __name__ == "__main__":
    kinds = sys.argv[1].split(",")
    N, a, b = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    P = int(sys.argv[5]) if len(sys.argv) > 5 else 1024
    s1 = int(sys.argv[6]) if len(sys.argv) > 6 else max(1, 2 ** a // 4)
    s2 = int(sys.argv[7]) if len(sys.argv) > 7 else max(1, 2 ** b // 4)
    for kind in kinds:
        U, aU, A, aA, Z, aZ = run(kind, N, a, b, P, s1, s2)
        tU = (aU[2][0] / P, aU[2][1] / P)
        print(f"{kind} N={N} (a,b)=({a},{b}) P={P} steps=({s1},{s2}): max over all theta U={U:.4f} at v=({aU[0]},{aU[1]}), "
              f"theta=({tU[0]:.4f},{tU[1]:.4f}); axis-avoiding A={A:.4f} at v={aA}; theta=0: Z={Z:.4f} at v={aZ}", flush=True)
