"""Growth of ||Z|| (Lemma W constant up to factors 2(1+-gamma)) for P0 = gamma * H/||H||, H the discrete
Hilbert matrix, A = diag(2^{-n}), n < N, N up to 128, several gamma. See lemmaW_freq.py.
Fits ||Z|| ~ c0 + c2 (log2 N)^2 and c0 + c1 log2 N on the computed range.
"""
import numpy as np

from lemmaW_freq import Znorm, hilbert


def main():
    Ns = [4, 8, 16, 32, 64, 128]
    for gamma in [0.2, 0.5, 0.8]:
        zs = []
        for N in Ns:
            a = 2.0 ** (-np.arange(N, dtype=float))
            H = hilbert(N)
            P = gamma * H / np.linalg.norm(H, 2)
            zs.append(Znorm(a, P.T))
        zs = np.array(zs)
        L = np.log2(np.array(Ns, dtype=float))
        inc = np.diff(zs)
        print(f"gamma={gamma}: ||Z|| = " + ", ".join(f"{z:.4f}" for z in zs), flush=True)
        print(f"   increments per doubling: " + ", ".join(f"{d:.4f}" for d in inc))
        print(f"   increments / (2 log2 N - 1): " + ", ".join(f"{d / (2 * l - 1):.5f}" for d, l in zip(inc, L[1:])))


if __name__ == "__main__":
    main()
