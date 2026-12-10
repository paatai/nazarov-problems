"""Hostile audit E: independent recomputation of one entry of the table in constructor_E.md, section 6.

Period 1, heavy atom W0 at 0, N light atoms of weight M/N at 0 < x_1 < ... < x_N < 1.
Balance at each light atom: W0*Phi(x_i) + (M/N) * sum_{j != i} Phi(x_i - x_j) = 0, with
Phi(y) = zeta(beta, y mod 1) - zeta(beta, 1 - y mod 1)  (paper, lem:periodic, up to the factor P^(-beta) = 1).
Solved with mpmath.findroot (Newton), Hurwitz zeta from mpmath; no code shared with code_E.
"""
import mpmath as mp

mp.mp.dps = 30


def Phi(beta, y):
    y0 = y - mp.floor(y)
    if y0 == 0:
        return mp.mpf(0)
    return mp.zeta(beta, y0) - mp.zeta(beta, 1 - y0)


def solve(beta, W0, N, M=1):
    w = mp.mpf(M) / N

    def eqs(*x):
        out = []
        for i in range(N):
            s = W0 * Phi(beta, x[i])
            for j in range(N):
                if j != i:
                    s += w * Phi(beta, x[i] - x[j])
            out.append(s)
        return out

    x0 = [mp.mpf(0.25) + mp.mpf(0.5) * i / (N - 1) for i in range(N)]
    x = mp.findroot(eqs, x0)
    x = [x[i] for i in range(N)]
    res = max(abs(e) for e in eqs(*x))
    sym = max(abs(x[i] + x[N - 1 - i] - 1) for i in range(N))
    heavy = W0 * 0 + sum(w * Phi(beta, -xi) for xi in x)
    return x, res, sym, heavy


if __name__ == "__main__":
    for beta, W0, table in [(0.5, 1.0, "0.26119"), (0.3, 0.2, "0.13441"), (0.8, 1.0, "0.24934")]:
        x, res, sym, heavy = solve(beta, W0, 8)
        print(f"beta={beta}, W0={W0}, N=8: x_1 = {mp.nstr(x[0], 10)} (table {table}); residual {mp.nstr(res, 3)}; "
              f"symmetry {mp.nstr(sym, 3)}; field at the heavy atom {mp.nstr(heavy, 3)}")
