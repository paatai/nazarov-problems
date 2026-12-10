"""Independent checks of Example 6.3 and of its last (heuristic) paragraph.

phi(x) = exp(-pi x^2), fhat_X = phi + delta phi(. + X).
1. r_0 = sqrt(log(4/3)/pi), phi(r_0) = 3/4, X_0(delta) = r_0 + sqrt(log(4/delta)/pi).
2. (ii): |{xi < 0 : |fhat_X(xi)| > s}| <= 3 sqrt(log(2/s)/pi) for 0 < s < 2, on a grid of (delta, X, s).
3. (iii): min over J = (-X - r_0, -X + r_0) of |fhat_X| / (delta/2) for X = X_0(delta).
4. Last paragraph: fhat = phi + sum_j phi(X_j/2) phi(. + X_j), X_j = 2^j.  The superlevel sets at the level
   exp(-pi T^2) must lie in [-sqrt(5) T, 0] (sqrt 5 = 2.236...) and have measure <= sqrt(5) T; the far end of the
   j-th bump is X_j + sqrt(T^2 - X_j^2/4) <= sqrt(5) T with equality at X_j = 4T/sqrt(5).
"""
import numpy as np

PI = np.pi
phi = lambda x: np.exp(-PI * x * x)


def measure_superlevel(vals, dx, s):
    return np.sum(vals > s) * dx


def main():
    r0 = np.sqrt(np.log(4 / 3) / PI)
    print(f"1. r_0 = {r0:.6f}, phi(r_0) = {phi(r0):.12f}")
    for d in [0.01, 0.1, 0.5]:
        print(f"   delta={d}: X_0 = {r0 + np.sqrt(np.log(4 / d) / PI):.4f}")
    print("2. union bound of (ii)")
    worst = 0.0
    for d in [0.01, 0.1, 0.3, 0.5]:
        for X in [0.0, 0.5, 1.0, 2.0, 5.0, 20.0, 100.0]:
            dx = 2e-4
            xi = np.arange(-X - 8, 0, dx) + dx / 2
            v = np.abs(phi(xi) + d * phi(xi + X))
            for s in np.geomspace(1e-12, 1.999, 300):
                worst = max(worst, measure_superlevel(v, dx, s) / (3 * np.sqrt(np.log(2 / s) / PI)))
    print(f"   max over the grid of measure / (3 sqrt(log(2/s)/pi)) = {worst:.4f} (must be <= 1)")
    print("3. lower bound on J in (iii)")
    for d in [0.01, 0.1, 0.5]:
        X = r0 + np.sqrt(np.log(4 / d) / PI)
        xi = np.linspace(-X - r0, -X + r0, 20001)
        print(f"   delta={d}: min_J |fhat_X| / (delta/2) = {np.min(np.abs(phi(xi) + d * phi(xi + X))) / (d / 2):.4f}")
    print("4. far bumps X_j = 2^j with amplitudes phi(X_j/2)")
    worst_end = worst_meas = 0.0
    for T in [4, 5, 7, 10, 20, 50, 100, 300, 1000]:
        s = np.exp(-PI * T * T)
        # exact superlevel intervals: main part and bumps, as unions of intervals (no grid)
        ivs = [(-T, 0.0)]                                    # phi(xi) > s  <=>  |xi| < T (main term alone)
        j = 1
        while 2 ** j < 2 * T:
            Xj = 2.0 ** j
            h = np.sqrt(T * T - Xj * Xj / 4)                 # phi(Xj/2) phi(xi + Xj) > s  <=>  |xi + Xj| < h
            ivs.append((-Xj - h, min(-Xj + h, 0.0)))
            j += 1
        far_end = -min(a for a, b in ivs)
        ivs.sort()
        meas, cur = 0.0, None
        for a, b in ivs:                                     # measure of the union
            if cur is None or a > cur[1]:
                if cur is not None:
                    meas += cur[1] - cur[0]
                cur = [a, b]
            else:
                cur[1] = max(cur[1], b)
        meas += cur[1] - cur[0]
        worst_end = max(worst_end, far_end / T)
        worst_meas = max(worst_meas, meas / T)
    print(f"   (single-term superlevel sets, the sum only adds cross terms of lower order)")
    print(f"   max far end / T = {worst_end:.4f}, max measure / T = {worst_meas:.4f}; sqrt(5) = {np.sqrt(5):.4f}")
    # grid check with the full sum at moderate T
    for T in [4.0, 8.0, 16.0]:
        s = np.exp(-PI * T * T)
        dx = 1e-3
        xi = np.arange(-3 * T, 0, dx) + dx / 2
        tot = phi(xi).astype(float)
        for jj in range(1, 40):
            Xj = 2.0 ** jj
            if Xj > 6 * T:
                break
            tot = tot + phi(Xj / 2) * phi(xi + Xj)
        sel = xi[tot > s]
        print(f"   full sum, T={T}: far end / T = {-sel.min() / T:.4f}, measure / T = {len(sel) * dx / T:.4f}")


if __name__ == "__main__":
    main()
