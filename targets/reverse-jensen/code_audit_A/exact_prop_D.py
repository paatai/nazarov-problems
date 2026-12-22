# Curated by Paata Ivanisvili
# Independent exact check (rational arithmetic) of Proposition D of constructor_A.md.
# Chain: x, v_0..v_L, y; conductances c(x,v0)=1, c(v_i,v_{i+1})=2^{i+1}, c(v_L,y)=2^L, c(x,y)=L; killing at y with rate Lambda = 2^{L+1} L.
from fractions import Fraction as F
import math

def solve(A, B):
    """Gauss-Jordan over Q; returns A^{-1} B."""
    n = len(A); M = [list(map(F, A[i])) + list(map(F, B[i])) for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        piv = M[i][i]; M[i] = [a/piv for a in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                m = M[r][i]; M[r] = [a - m*b for a, b in zip(M[r], M[i])]
    return [row[n:] for row in M]

def eye(n): return [[F(int(i == j)) for j in range(n)] for i in range(n)]

def generator(L):
    n = L + 3; Q = [[F(0)]*n for _ in range(n)]           # order: x, v_0..v_L, y
    def edge(i, j, c):
        Q[i][j] += c; Q[j][i] += c; Q[i][i] -= c; Q[j][j] -= c
    edge(0, 1, F(1)); edge(L + 1, n - 1, F(2)**L); edge(0, n - 1, F(L))
    for i in range(L): edge(1 + i, 2 + i, F(2)**(i + 1))
    Lam = F(2)**(L + 1)*L; Q[n - 1][n - 1] -= Lam
    return Q, Lam

def posdef(M):
    """Exact test of positive definiteness of a symmetric rational matrix (pivots of the LDL^T factorization)."""
    M = [r[:] for r in M]; n = len(M)
    for i in range(n):
        if M[i][i] <= 0: return False
        for r in range(i + 1, n):
            m = M[r][i]/M[i][i]
            for c in range(i, n): M[r][c] -= m*M[i][c]
    return True

def check(L, rho, bits=40):
    Q, Lam = generator(L); n = L + 3
    G = solve([[-a for a in r] for r in Q], eye(n))                     # Green function w.r.t. counting measure
    assert all(G[i][j] == G[j][i] for i in range(n) for j in range(n))
    assert all(G[w][n - 1] == 1/Lam for w in range(n))                  # h = G(.,y) is constant
    Qk = [r[:-1] for r in Q[:-1]]                                       # killed when it hits y
    G0 = solve([[-a for a in r] for r in Qk], eye(n - 1)); r = F(L, L + 1)
    for i in range(L + 1):
        for j in range(L + 1):
            assert G0[1 + i][1 + j] == F(1, 2**max(i, j)) - r/(1 + r)*F(1, 2**i)*F(1, 2**j)
            assert G[1 + i][1 + j] == G0[1 + i][1 + j] + 1/Lam
        assert G0[0][1 + i] == G0[1][1 + i]/(L + 1) and G[0][1 + i] == G0[0][1 + i] + 1/Lam
    # ||T|| < s for the weights b 2^i  <=>  s*diag(1/(b 2^i)) - G is positive definite on {v_i}
    def less(b, s): return posdef([[(s/(b*2**i) if i == j else F(0)) - G[1 + i][1 + j] for j in range(L + 1)] for i in range(L + 1)])
    lo, hi = rho/7, 2*rho                                               # claimed: ||T|| = rho for some b in [rho/7, 2 rho]
    assert less(lo*F(999999, 1000000), rho) and not less(hi, rho)
    for _ in range(bits):
        mid = (lo + hi)/2
        mid = F(int(mid*2**60), 2**60)
        if less(mid, rho): lo = mid
        else: hi = mid
    b = lo                                                              # ||T|| < rho exactly, and ||T|| = rho up to 2^-bits
    om = [F(0)] + [b*2**i for i in range(L + 1)] + [F(0)]
    mean = sum(G[0][j]*om[j] for j in range(n))
    # gauge N = E_w exp(A): solves (-Q - diag(q)) N = killing vector
    A = [[-Q[i][j] - (om[i] if i == j else 0) for j in range(n)] for i in range(n)]
    N = [v[0] for v in solve(A, [[Lam if i == n - 1 else F(0)] for i in range(n)])]
    assert all(v >= 1 for v in N)
    # the same number from the Neumann series equation N = 1 + G(q N)
    assert all(N[i] == 1 + sum(G[i][j]*om[j]*N[j] for j in range(n)) for i in range(n))
    assert mean <= 4*rho and float(N[0]) >= math.exp(float(rho)*(L + 1)/14)/(L + 1)
    return float(b), float(mean), float(N[0]), math.log(float(N[0]))/float(mean)

if __name__ == "__main__":
    for L, rho in [(1, F(1, 2)), (2, F(1, 2)), (3, F(1, 2)), (6, F(1, 2)), (12, F(1, 2)), (24, F(1, 2)), (12, F(9, 10)), (24, F(9, 10)), (36, F(9, 10)), (30, F(1, 5)), (45, F(1, 5))]:
        print("L=%2d rho=%.1f:  b=%.6f  E A=%.6f  E e^A=%.6g   log(E e^A)/E A = %.3f" % ((L, float(rho)) + check(L, rho)), flush=True)
