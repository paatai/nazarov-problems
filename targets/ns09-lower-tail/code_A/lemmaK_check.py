# Evidence only (not part of any proof): sanity check of the scaling in Lemma K for m = 1.
# P = (x0^2 + x1^2)^(n/2) equals 1 on S^1, so sum over cells of size n^(-1/2) of sup|P|^2 is about 2*pi*sqrt(n).
# Lemma K forces ||P||_B^2 >= c*sqrt(n); we compute ||P||_B^2 = sum_k C(n/2,k)^2 (2k)!(n-2k)!/n! exactly
# and a random Kostlan polynomial's ratio  sum_cells sup|P|^2 / ||P||_B^2 on a fine grid.
import math, random
from fractions import Fraction

def bombieri_sq_of_radial(n):
    h = n // 2
    s = Fraction(0)
    for k in range(h + 1):
        s += Fraction(math.comb(h, k) ** 2 * math.factorial(2 * k) * math.factorial(n - 2 * k), math.factorial(n))
    return float(s)

def random_ratio(n, rng, T=1.0, grid_per_cell=40):
    # f_n(t) = sum_j xi_j sqrt(C(n,j)) cos(t)^j sin(t)^(n-j); ||f_n||_B^2 = sum xi_j^2
    xi = [rng.gauss(0, 1) for _ in range(n + 1)]
    w = [math.sqrt(math.comb(n, j)) for j in range(n + 1)]
    ncell = max(1, int(2 * math.pi * math.sqrt(n) / T))
    tot = 0.0
    for c in range(ncell):
        best = 0.0
        for g in range(grid_per_cell + 1):
            t = 2 * math.pi * (c + g / grid_per_cell) / ncell
            ct, st = math.cos(t), math.sin(t)
            val = sum(xi[j] * w[j] * ct ** j * st ** (n - j) for j in range(n + 1))
            best = max(best, val * val)
        tot += best
    return tot / sum(x * x for x in xi)

if __name__ == "__main__":
    for n in (16, 64, 256, 1024):
        b = bombieri_sq_of_radial(n)
        print(f"n={n:5d}  ||(x0^2+x1^2)^(n/2)||_B^2={b:9.4f}  /sqrt(n)={b/math.sqrt(n):.4f}  cells*1/||.||^2={2*math.pi*math.sqrt(n)/b:.4f}")
    rng = random.Random(1)
    for n in (16, 64, 256):
        r = max(random_ratio(n, rng) for _ in range(3))
        print(f"n={n:5d}  random Kostlan: max over 3 samples of sum_cells sup|P|^2/||P||_B^2 = {r:.4f}")
