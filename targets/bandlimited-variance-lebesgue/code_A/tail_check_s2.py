"""Evidence for Prop. 3.4 and Theorem 4.1 on the round S^2 (V = 0, so c = 1, nu_l = sqrt(l(l+1)+1)).

chi_lambda(x, y) = sum_{nu_l <= lambda} (2l+1)/(4 pi) P_l(cos theta), theta = d(x, y).
Prints, for each lambda:
  tail ratio  = max over r in [1/lambda, 1] of  r * int_{theta > r/2} |chi|^2 dV / lambda^(m-1)   (Prop. 3.4: bounded)
  Leb ratio   = int |chi| dV / lambda^((m-1)/2)                                            (Thm 4.1: bounded)
"""
import numpy as np

M_DIM = 2


def kernel(lmax, theta):
    t = np.cos(theta)
    p_prev, p = np.ones_like(t), t.copy()
    out = (1.0 / (4 * np.pi)) * p_prev + (3.0 / (4 * np.pi)) * p if lmax >= 1 else (1.0 / (4 * np.pi)) * p_prev
    for l in range(1, lmax):
        p_prev, p = p, ((2 * l + 1) * t * p - l * p_prev) / (l + 1)
        out += (2 * (l + 1) + 1) / (4 * np.pi) * p
    return out


def main():
    print("lambda  lmax  tail_ratio  leb_ratio")
    for lam in [8, 16, 32, 64, 128, 256, 512]:
        lmax = max(l for l in range(0, 4 * lam) if np.sqrt(l * (l + 1) + 1) <= lam)
        n = 400 * lam
        theta = (np.arange(n) + 0.5) * np.pi / n
        w = 2 * np.pi * np.sin(theta) * (np.pi / n)
        k = kernel(lmax, theta)
        leb = np.sum(np.abs(k) * w)
        sq = np.abs(k) ** 2 * w
        tail_from = np.cumsum(sq[::-1])[::-1]
        best = 0.0
        for r in np.geomspace(1.0 / lam, 1.0, 40):
            idx = np.searchsorted(theta, r / 2)
            best = max(best, r * tail_from[idx] / lam ** (M_DIM - 1))
        print(f"{lam:6d} {lmax:5d}  {best:10.4f}  {leb / lam ** ((M_DIM - 1) / 2):9.4f}")


if __name__ == "__main__":
    main()
