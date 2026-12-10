"""R6 checks (blind reconstruction A).

q(xi) = 1 + sum_j c_j exp(-2 pi i s_j xi),  s_1 >= L,  s_{j+1}-s_j >= L,  J an interval.
Exact minimum over the coefficients:  min_c int_J |q|^2 = 1/(M^{-1})_{00},  M = Gram matrix of {1, e_{s_1}, ...} in L^2(J).
Ingham-type bound proved in the report:  int_J |q|^2 >= (1/L) cot( pi/(2 L |J|) )  for L|J| > 1,
equivalently (1/|J|) int_J |q|^2 >= c0(L|J|),  c0(k) = cot(pi/(2k))/k.
Also: the literal claim 'int_J |q|^2 >= c(L|J|)' with c depending only on the product fails by scaling (q == 1).
"""
import numpy as np
import mpmath as mp


def gram(freqs, a, b):
    """Gram matrix of exp(-2 pi i s xi) on [a,b] (exact formula), computed in mpmath for conditioning."""
    n = len(freqs)
    M = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            d = freqs[k] - freqs[j]  # <e_j, e_k> = int e^{-2pi i s_j xi} conj(e^{-2 pi i s_k xi}) = int e^{2 pi i (s_k - s_j) xi}
            if d == 0:
                M[j, k] = b - a
            else:
                M[j, k] = (mp.e ** (2j * mp.pi * d * b) - mp.e ** (2j * mp.pi * d * a)) / (2j * mp.pi * d)
    return M


def min_energy(freqs, a, b):
    mp.mp.dps = 50
    M = gram([mp.mpf(0)] + [mp.mpf(s) for s in freqs], mp.mpf(a), mp.mpf(b))
    Minv = M ** -1
    return float(1 / Minv[0, 0].real)


def ingham(L, J):
    return (1.0 / L) * (1.0 / np.tan(np.pi / (2 * L * J)))


def main():
    rng = np.random.default_rng(7)
    print("== R6: exact minimum of int_J |q|^2 vs Ingham-type bound (1/L) cot(pi/(2 L |J|)) ==")
    for kappa in [1.05, 1.2, 1.5, 2.0, 4.0]:
        L, J = 1.0, kappa
        worst_ratio = np.inf
        for trial in range(40):
            n = rng.integers(1, 14)
            gaps = L * (1 + rng.exponential(0.3, size=n) * (rng.random(n) < 0.7))
            s = np.cumsum(gaps)
            a = rng.uniform(-3, 3)
            m = min_energy(list(s), a, a + J)
            worst_ratio = min(worst_ratio, m / ingham(L, J))
        # equally spaced (lattice) frequencies, many terms
        m_lat = min_energy([L * j for j in range(1, 25)], 0.0, J)
        print(f"  L|J|={kappa:4.2f}: bound={ingham(L, J):.5f}; min over random tests of (exact min)/bound = {worst_ratio:.4f}; "
              f"lattice s_j=jL, n=24: exact min={m_lat:.5f}")
    print("== below the threshold L|J|<1 the obstruction disappears (lattice frequencies) ==")
    for kappa in [0.95, 0.8, 0.5]:
        vals = [min_energy([1.0 * j for j in range(1, n + 1)], 0.0, kappa) for n in [4, 8, 16, 24]]
        print(f"  L|J|={kappa}: exact min for n=4,8,16,24: " + ", ".join(f"{v:.2e}" for v in vals))
    print("== scaling: q == 1 has int_J |q|^2 = |J| -> 0 while L|J| stays fixed ==")
    for J in [1.0, 0.1, 0.01]:
        L = 2.0 / J
        print(f"  |J|={J}, L={L}, L|J|=2: int_J |1|^2 = {J};  normalized bound c0(2) * |J| = {np.cos(np.pi/4)/np.sin(np.pi/4)/2*J:.4f}")


if __name__ == "__main__":
    main()
