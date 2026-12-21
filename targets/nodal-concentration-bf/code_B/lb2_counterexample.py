"""Numerical sanity check of Proposition 3.1 of constructor_B.md (evidence only; the proposition is proved there).

u_K(x,y) = (x-1/2)^2 - e^{-2K} (sin(K y) - 1/2).
Claims checked:
  (1) sup over U_2^C = {z in C^2 : dist(z,[0,1]^2) < 2} of |u_K| is < 8   (sampled on a grid of the closure of a box containing U_2^C),
  (2) sup over U = [0,1]^2 of |u_K| >= 1/4,
  (3) N(u_K; U) >= K/(2 pi) - 1/2, counted as negative sign domains not touching the boundary, in the rescaled variable
      X = e^K (x - 1/2) (so that the ovals have width O(1)); u_K > 0 for |X| > 1, so nothing is lost by restricting to |X| <= 2,
  (4) the same count for the polynomial p_K obtained by replacing sin by its Taylor polynomial of degree 2n-1, n = ceil(20 K),
      evaluated on the real interval in 120-digit decimal arithmetic (in double precision the alternating Taylor sum loses all digits
      for K >= 40: its terms reach 1e16).  Since the ovals have x-width O(e^{-K}), an oval lies in int U iff its y-interval does, so
      N(p_K;U) = number of maximal intervals of {S_n(K y) > 1/2} contained in (0,1) (sign runs on a fine y-grid).
"""
import math
from decimal import Decimal, getcontext
import numpy as np
from scipy import ndimage

getcontext().prec = 120


def runs_inside(pos):
    """Number of maximal runs of True in the boolean array pos that touch neither end."""
    p = np.concatenate([[False], pos, [False]]).astype(int)
    starts = np.flatnonzero(np.diff(p) == 1)
    ends = np.flatnonzero(np.diff(p) == -1) - 1
    return int(np.sum((starts > 0) & (ends < len(pos) - 1)))


def poly_count(K, ny=4000):
    n = math.ceil(20 * K)
    # coefficients of S_n(t) = sum_{j<n} (-1)^j t^{2j+1}/(2j+1)!, Horner in u = t^2: S_n = t * sum_j c_j u^j
    coef = []
    f = Decimal(1)
    for j in range(n):
        coef.append(f if j % 2 == 0 else -f)
        f = f / Decimal((2 * j + 2) * (2 * j + 3))
    vals = []
    for y in np.linspace(0.0, 1.0, ny):
        t = Decimal(K) * Decimal(repr(float(y)))
        u = t * t
        acc = Decimal(0)
        for c in reversed(coef):
            acc = acc * u + c
        vals.append(float(t * acc) - 0.5)
    vals = np.array(vals)
    exact = np.sin(K * np.linspace(0.0, 1.0, ny)) - 0.5
    return runs_inside(vals > 0), runs_inside(exact > 0), float(np.max(np.abs(vals - exact)))


def sup_complex(K, m=81):
    # z1 = 1/2 + (a + i b), z2 = c + i d with |a| < 5/2, |b| < 5/2, c in (-2, 3), |d| < 2 contains U_2^C; |u_K| <= |z1-1/2|^2 + e^{-2K}|sin(K z2)| + e^{-2K}/2
    a = np.linspace(-2.5, 2.5, m)
    A, B = np.meshgrid(a, a, indexing="ij")
    part1 = np.abs((A + 1j * B) ** 2)
    mask1 = np.hypot(A, B) < 2.5  # |z1 - 1/2| < 5/2 on U_2^C
    c = np.linspace(-2, 3, 4 * m)
    d = np.linspace(-2, 2, m)
    C, D = np.meshgrid(c, d, indexing="ij")
    part2 = np.exp(-2 * K) * np.abs(np.sin(K * (C + 1j * D)))
    return part1[mask1].max() + part2.max() + np.exp(-2 * K) / 2


def count_negative_domains(K, ny=20000, nx=401):
    y = np.linspace(0.0, 1.0, ny)
    g = np.sin(K * y) - 0.5
    X = np.linspace(-2.0, 2.0, nx)
    # e^{2K} u_K = X^2 - g(y)
    V = X[:, None] ** 2 - g[None, :]
    neg = V < 0
    lab, nlab = ndimage.label(neg, structure=ndimage.generate_binary_structure(2, 2))
    border = np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))
    return nlab - np.count_nonzero(border)


if __name__ == "__main__":
    print("K  bound for sup_{U_2^C}|u_K| (<8?)  sup_U|u_K| (>=1/4)  ratio<=  N(u_K;U) [2D labels]  N(u_K;U) [y-runs]  N(p_K;U) [y-runs]"
          "  max|S_n(Ky)-sin(Ky)| on [0,1]  K/(2pi)-1/2")
    for K in [5, 10, 20, 40, 80]:
        supc = sup_complex(K)
        supU = 0.25  # attained at x = 0, sin(K y) = 1/2 (exists since K > pi/6); larger values only decrease the ratio
        N = count_negative_domains(K)
        Np, Ny, err = poly_count(K)
        print(f"{K:3d}  {supc:8.4f}  {supU:.4f}  {supc / supU:7.3f}  {N:4d}  {Ny:4d}  {Np:4d}  {err:.1e}  {K / (2 * math.pi) - 0.5:7.3f}")
