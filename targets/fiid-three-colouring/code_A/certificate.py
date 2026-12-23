# Curated by Paata Ivanisvili
"""Rigorous certificate for the hypothesis (H) of Proposition 7 in constructor_A.md, for (d,k) = (4,3), (5,4), (6,4).

Only Python integers and fractions are used (no floating point enters any decision).

Setting. Types are pairs (a,c), 0 <= a <= d, 2 <= c <= k.  For z in R^types put
  (E z)_(a,c) = -a z_(a,c) + ((c+1)/k)(a+1) z_(a+1,c+1) + ((k-c)/k)(a+1) z_(a+1,c),
  S(z) = sum a z_(a,c),   h(z) = S(z) - (2/k) sum_a a(a-1) z_(a,2),   B(z) = sum a(a-2) z_(a,c).
In a phase with activated type T = (a_T, c_T) the density vector solves the LINEAR system
  z' = E z - (h(z)/a_T) e_T =: M z      (prime = d/ds).
Start: z = e_(d,k).  To be verified: S > 0, h > 0 and z_T > 0 on the whole (closed) phase interval, and B < 0 at the end.

Method. On a step of length delta the exact solution is exp(M delta) z.  exp(M delta) is replaced by its Taylor polynomial of
degree J, rounded to multiples of 2^-PREC; all errors are bounded in the l^1 norm:
  ||z_true - z_hat||_1 <= err.
On the step [s, s+delta] a linear functional phi satisfies
  phi(z(s+u)) >= min(phi(z(s)), phi(z(s+delta))) - (delta^2/8) sup|phi''|,   |phi''| <= |phi|_inf ||M||_1^2 sup||z||_1,
and sup||z||_1 <= 2 ||z(s)||_1 because exp(||M||_1 delta) <= 2 is checked."""
from fractions import Fraction as Fr
from math import factorial

PHASES = {
    (4, 3): [((4, 3), Fr(1, 100)), ((3, 2), Fr(180, 100))],
    (5, 4): [((5, 4), Fr(1, 100)), ((4, 3), Fr(105, 100)), ((3, 2), Fr(38, 100))],
    (6, 4): [((6, 4), Fr(1, 100)), ((5, 3), Fr(107, 100)), ((4, 2), Fr(33, 100)), ((3, 2), Fr(42, 100))],
}
DELTA, J, PREC = Fr(1, 1000), 12, 200
Q = 1 << PREC

def rnd(x):                       # multiple of 2^-PREC below x, error <= 2^-PREC
    return Fr((x.numerator * Q) // x.denominator, Q)
def up(x):                        # multiple of 2^-PREC above x (used for error bounds only)
    return Fr(-((-x.numerator * Q) // x.denominator), Q)

def matvec(A, v): return [sum(a * b for a, b in zip(row, v) if a and b) for row in A]
def matmul(A, B):
    n = len(A); Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col) if a and b) for col in Bt] for row in A]
def norm1(A): return max(sum(abs(A[i][j]) for i in range(len(A))) for j in range(len(A)))

def system(d, k):
    T = [(a, c) for a in range(d, -1, -1) for c in range(k, 1, -1)]
    ix = {t: i for i, t in enumerate(T)}; n = len(T)
    E = [[Fr(0)] * n for _ in range(n)]
    for (a, c), i in ix.items():
        E[i][i] -= a
        if (a + 1, c + 1) in ix: E[i][ix[(a + 1, c + 1)]] += Fr((c + 1) * (a + 1), k)
        if (a + 1, c) in ix:     E[i][ix[(a + 1, c)]]     += Fr((k - c) * (a + 1), k)
    S = [Fr(a) for a, c in T]
    h = [Fr(a) - (Fr(2 * a * (a - 1), k) if c == 2 else 0) for a, c in T]
    B = [Fr(a * (a - 2)) for a, c in T]
    return T, ix, E, S, h, B

def dot(c, v): return sum(a * b for a, b in zip(c, v))

def certify(d, k, phases, verbose=True):
    T, ix, E, S, h, B = system(d, k); n = len(T)
    z = [Fr(0)] * n; z[ix[(d, k)]] = Fr(1); err = Fr(0); report = []
    for t, length in phases:
        i0 = ix[t]; aT = t[0]
        M = [[E[i][j] - (h[j] / aT if i == i0 else 0) for j in range(n)] for i in range(n)]
        m = norm1(M); steps = length / DELTA; assert steps.denominator == 1
        x = m * DELTA; assert x <= Fr(1, 2)                        # so exp(x) <= 2
        P = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]; term = [r[:] for r in P]
        for j in range(1, J + 1):
            term = [[v * DELTA / j for v in row] for row in matmul(term, M)]
            P = [[p + q for p, q in zip(r1, r2)] for r1, r2 in zip(P, term)]
        P = [[rnd(v) for v in row] for row in P]
        tau = up(2 * x ** (J + 1) / factorial(J + 1) + Fr(n, Q))    # || exp(M delta) - P ||_1 <= tau
        nP = norm1(P); eT = [Fr(int(i == i0)) for i in range(n)]
        funcs = {"S": S, "h": h, "z_T": eT}; low = {f: None for f in funcs}
        for _ in range(int(steps)):
            size = sum(abs(v) for v in z) + err
            z1 = [rnd(v) for v in matvec(P, z)]
            err1 = up(nP * err + tau * size + Fr(n, Q))
            for f, c in funcs.items():
                cmax = max(abs(v) for v in c)
                lb = min(dot(c, z), dot(c, z1)) - max(err, err1) * cmax - DELTA ** 2 / 8 * cmax * m * m * 2 * size
                low[f] = lb if low[f] is None else min(low[f], lb)
            z, err = z1, err1
        for f in funcs: assert low[f] > 0, (d, k, t, f, float(low[f]))
        report.append((t, length, {f: float(low[f]) for f in funcs}))
    Bend = dot(B, z) + err * max(abs(v) for v in B)
    assert Bend < 0, (d, k, float(Bend))
    if verbose:
        print(f"(d,k) = ({d},{k}): CERTIFIED.  B(end) <= {float(Bend):.6f},  l1 error bound {float(err):.1e}")
        for t, L, lo in report:
            print(f"   phase: activate type {t} for s-length {str(L):7s} lower bounds: S >= {lo['S']:.5f}, h >= {lo['h']:.5f}, z_T >= {lo['z_T']:.5f}")
        print("   densities at the end (rounded):", {t: round(float(v), 6) for t, v in zip(T, z) if v != 0})
    return True

if __name__ == "__main__":
    for (d, k), ph in PHASES.items(): certify(d, k, ph)
    # the elementary inequalities used in Theorem 2: k (1-1/k)^(d/2) < 1, i.e. k^2 (1-1/k)^d < 1
    for k, d in ((2, 3), (3, 6), (4, 10), (5, 15)):
        assert k * k * Fr(k - 1, k) ** d < 1; print(f"k = {k}, d = {d}: k^2 (1-1/k)^d = {float(k*k*Fr(k-1,k)**d):.4f} < 1")
