"""Hausdorff dimension of E_K = {[0; c_1, c_2, ...] : 1 <= c_i <= K} (check of the values used in constructor_C 2.2).

delta_K is the s at which the transfer operator L_s f(x) = sum_{c<=K} (c+x)^(-2s) f(1/(c+x)) on [0,1] has spectral
radius 1.  L_s is discretised by Chebyshev collocation (N nodes); its leading eigenvalue is found by power iteration
and s by bisection.  Standard library only.
"""
import math

N = 30


def cheb_nodes(n):
    return [0.5 + 0.5 * math.cos(math.pi * (2 * k + 1) / (2 * n)) for k in range(n)]


def lagrange_row(nodes, y):
    row = []
    for j, xj in enumerate(nodes):
        p = 1.0
        for m, xm in enumerate(nodes):
            if m != j:
                p *= (y - xm) / (xj - xm)
        row.append(p)
    return row


def collocation_parts(K):
    """For each digit c and node x_i: the factor (c+x_i) and the Lagrange row at 1/(c+x_i)."""
    x = cheb_nodes(N)
    return [[(c + xi, lagrange_row(x, 1.0 / (c + xi))) for c in range(1, K + 1)] for xi in x]


def leading_eigenvalue(s, parts):
    M = [[0.0] * N for _ in range(N)]
    for i, row_parts in enumerate(parts):
        for base, lag in row_parts:
            f = base ** (-2 * s)
            Mi = M[i]
            for j in range(N):
                Mi[j] += f * lag[j]
    v = [1.0] * N
    lam = 0.0
    for _ in range(200):
        w = [sum(Mi[j] * v[j] for j in range(N)) for Mi in M]
        lam = max(abs(t) for t in w)
        v = [t / lam for t in w]
    return lam


def delta(K):
    parts = collocation_parts(K)
    lo, hi = 0.0, 1.0
    for _ in range(45):
        mid = (lo + hi) / 2
        if leading_eigenvalue(mid, parts) > 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


if __name__ == "__main__":
    for K in (2, 3, 4):
        d = delta(K)
        print(f"delta_{K} = {d:.10f}   3*delta_{K} - 1 = {3 * d - 1:.6f}")
