"""Light checks for Proposition E9 of constructor_E.md (single thread, a few seconds).

Outside mass of the lambda-transport: int_{U^c} rho_U / |U| = average over c in U of |S(c) \\ U| / |S(c)|,
S(c) = c + (delta(c)/lam) K, delta(c) = K-distance from c to the complement of U.

(a) n = 1, U = (-1,1): direct quadrature vs r(lam) = 1 - lam + lam*log(2 lam/(1+lam)).
(b) K = U = (-1,1)^n: Monte Carlo, compared with the proved lower bound (1-lam)/2 and the heuristic (1-lam)/(2 lam).
"""
import numpy as np

rng = np.random.default_rng(7)


def frac_inside_1d(c, R):
    return np.clip(np.minimum(c + R, 1.0) - np.maximum(c - R, -1.0), 0.0, None) / (2.0 * R)


def part_a(out):
    out.append("(a) n=1, U=(-1,1): quadrature of the outside fraction vs r(lam)")
    c = (np.arange(2_000_000) + 0.5) / 2_000_000 * 2.0 - 1.0
    for lam in (0.1, 0.25, 0.5, 0.75, 0.9, 0.99):
        R = (1.0 - np.abs(c)) / lam
        num = np.mean(1.0 - frac_inside_1d(c, R))
        ex = 1 - lam + lam * np.log(2 * lam / (1 + lam))
        out.append(f"  lam={lam:.2f}  numeric={num:.6f}  r(lam)={ex:.6f}  (1-lam)/2={(1 - lam) / 2:.6f}")


def part_b(out):
    out.append("(b) K=U=(-1,1)^n: Monte Carlo outside mass / |U|  [lower bound (1-lam)/2, heuristic (1-lam)/(2 lam)]")
    N = 200_000
    for n in (1, 2, 5, 10, 50, 200):
        for lam in (0.5, 0.75, 0.9):
            vals = []
            for _ in range(max(1, 2_000_000 // (N * n))):
                c = rng.uniform(-1, 1, (N, n))
                R = (1.0 - np.abs(c).max(axis=1)) / lam
                inside = frac_inside_1d(c, R[:, None]).prod(axis=1)
                vals.append(np.mean(1.0 - inside))
            m = float(np.mean(vals))
            out.append(f"  n={n:3d} lam={lam:.2f}  outside={m:.4f}  lower={(1 - lam) / 2:.4f}"
                       f"  heuristic={(1 - lam) / (2 * lam):.4f}")


if __name__ == "__main__":
    out = []
    part_a(out)
    part_b(out)
    text = "\n".join(out)
    print(text)
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write(text + "\n")
