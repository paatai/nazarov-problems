"""Numerical check of Remark 8.3, Section 8.3(f).

F_j(x) = int_{-1}^1 k(x-v) (1-v^2)^(beta/2) v^(2j) dv should be an odd polynomial of degree 2j+1 on (-1,1).
An odd polynomial of degree 2j+1 is fitted through j+1 nodes in (0,1) and compared with F_j at six other
points of (-1,1); the leading coefficient is reported (nonzero means exact degree 2j+1).
"""
import mpmath as mp

mp.mp.dps = 30


def F(x, beta, j):
    rho = lambda v: (1 - v * v) ** (beta / 2) * v ** (2 * j) if abs(v) < 1 else mp.mpf(0)
    p = 1 / (1 - beta)
    left = mp.quad(lambda r: rho(x - r ** p), [0, (1 + x) ** (1 - beta)]) * p
    right = mp.quad(lambda r: rho(x + r ** p), [0, (1 - x) ** (1 - beta)]) * p
    return left - right


if __name__ == "__main__":
    for beta in [mp.mpf('0.3'), mp.mpf('0.7')]:
        for j in [0, 1, 2, 3]:
            nodes = [mp.mpf(i + 1) / (j + 2) for i in range(j + 1)]
            A = mp.matrix([[x ** (2 * m + 1) for m in range(j + 1)] for x in nodes])
            b = mp.matrix([F(x, beta, j) for x in nodes])
            c = mp.lu_solve(A, b)
            tests = [mp.mpf(t) for t in ['-0.93', '-0.41', '0.07', '0.29', '0.66', '0.88']]
            err = max(abs(F(t, beta, j) - sum(c[m] * t ** (2 * m + 1) for m in range(j + 1))) for t in tests)
            print(f"beta={float(beta)} j={j}: max deviation from the odd polynomial of degree {2*j+1} = {float(err):.1e};"
                  f"  leading coefficient = {float(c[j]):+.6f}")
