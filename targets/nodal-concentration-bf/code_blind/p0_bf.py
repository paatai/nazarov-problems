"""Evidence only. Bargmann-Fock field F(x) = exp(-|x|^2/2) * sum_{j,k<=J} a_jk x1^j x2^k / sqrt(j! k!),
a_jk iid N(0,1), covariance exp(-|x-y|^2/2).

(1) p0 = P(min_{unit square} F > 0)  (L2, Step 1)
(2) association check: P(F > 0 on b x b block of unit squares) >= p0^(b^2)  (L2, Step 2)
(3) Steiner count: #closed unit lattice squares meeting a convex set <= vol + sqrt2*per + 2*pi  (L2, Step 3)
"""
import math
import numpy as np

rng = np.random.default_rng(20261208)


def basis(half, npts, J):
    """Monomial basis on the grid [-half, half]^2 (square centred at 0; stationarity)."""
    t = np.linspace(-half, half, npts)
    P = np.stack([t ** j / math.sqrt(math.factorial(j)) for j in range(J + 1)])  # (J+1, npts)
    g = np.exp(-t ** 2 / 2)
    return P * g  # separable factor: F(x1,x2) = sum_jk a_jk P1_j(x1) P2_k(x2)


def prob_positive(half, npts, J, nsamp, batch=4000):
    P = basis(half, npts, J)
    hits = 0
    done = 0
    while done < nsamp:
        b = min(batch, nsamp - done)
        A = rng.standard_normal((b, J + 1, J + 1))
        # F[s, u, v] = sum_jk A[s,j,k] P[j,u] P[k,v]
        F = np.einsum("sjk,ju,kv->suv", A, P, P, optimize=True)
        hits += int(np.sum(F.reshape(b, -1).min(axis=1) > 0))
        done += b
    p = hits / nsamp
    return p, math.sqrt(p * (1 - p) / nsamp)


def steiner_check():
    worst = -1e9
    rows = []
    for R in [0.3, 1.0, 2.5, 7.3, 20.0, 55.5]:
        for cx, cy in [(0.0, 0.0), (0.37, 0.81)]:
            # closed disc of radius R centred at (cx, cy): count unit squares [i,i+1]x[j,j+1] meeting it
            lo, hi = int(math.floor(-R - 2)), int(math.ceil(R + 2))
            cnt = 0
            for i in range(lo + int(cx), hi + int(cx) + 1):
                for j in range(lo + int(cy), hi + int(cy) + 1):
                    dx = max(i - cx, 0.0, cx - (i + 1))
                    dy = max(j - cy, 0.0, cy - (j + 1))
                    if dx * dx + dy * dy <= R * R:
                        cnt += 1
            bound = math.pi * R * R + math.sqrt(2) * 2 * math.pi * R + 2 * math.pi
            rows.append((R, cx, cy, cnt, bound))
            worst = max(worst, cnt - bound)
    return rows, worst


if __name__ == "__main__":
    N1 = 200_000
    p0, e0 = prob_positive(0.5, 41, 14, N1)
    print(f"p0 = P(min_[0,1]^2 F > 0) ~ {p0:.4f} +- {e0:.4f}  (N={N1}, grid 41x41)")
    p0c, e0c = prob_positive(0.5, 81, 14, 50_000)
    print(f"   grid-refinement check (81x81, N=50000): {p0c:.4f} +- {e0c:.4f}")
    for b, npts, J in [(2, 81, 22), (3, 121, 30)]:
        pb, eb = prob_positive(b / 2, npts, J, 200_000)
        print(f"b={b}: P(F>0 on [0,{b}]^2) ~ {pb:.5f} +- {eb:.5f};  p0^{b*b} = {p0 ** (b * b):.5f}"
              f"  ratio = {pb / p0 ** (b * b):.2f}")
    rows, worst = steiner_check()
    for R, cx, cy, cnt, bound in rows:
        print(f"disc R={R:5.1f} centre=({cx},{cy}): squares={cnt:6d}  Steiner bound={bound:9.1f}")
    print("max(count - bound) =", round(worst, 2), "(must be <= 0)")
