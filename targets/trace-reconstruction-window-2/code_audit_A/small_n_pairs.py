# Curated by Paata Ivanisvili
# N203, hostile audit A. Proposition S for ALL pairs x != y in {0,1}^n, n <= 10, by exact integer arithmetic.
# q = a/b rational; b^n E_x T_I is an integer; T_I = product of the trace letters at the ranks in I (0 if the trace is too short).
# Output: the smallest value over all pairs of max_I |E_x T_I - E_y T_I| and the constant C that Prop. S would need for this n, q.
import sys, math
import numpy as np

def moments(n, a, b):
    """integer matrix M[x][I] = b^n E_x T_I (I = nonempty set of ranks as a bit mask, rank r = bit r-1)."""
    qn, pn = a, b - a
    X = 1 << n
    # N[m][x][t]: number of ways to obtain the trace t (length m, first letter = bit 0) from x (first letter = bit 0)
    # DP over the letters of x; cur[x-prefix] is handled by direct recursion on the last letter.
    N = {0: {0: np.array([1], dtype=object)}}
    tables = [[np.ones((1, 1), dtype=object)]]            # tables[l][m] : array (2^l, 2^m) for words of length l
    for l in range(1, n + 1):
        prev = tables[-1]; new = []
        for m in range(l + 1):
            A = np.zeros((1 << l, 1 << m), dtype=object)
            for last in (0, 1):
                rows = np.arange(1 << (l - 1)) + (last << (l - 1))
                if m <= l - 1: A[rows] += prev[m]          # last letter deleted
                if m >= 1:                                   # last letter kept: trace = t' + last
                    cols = np.arange(1 << (m - 1)) + (last << (m - 1))
                    A[np.ix_(rows, cols)] += prev[m - 1]
            new.append(A)
        tables.append(new)
    M = np.zeros((X, X), dtype=object)
    for m in range(n + 1):
        V = tables[n][m] * (pn**m * qn**(n - m))
        V = V.copy()
        for i in range(m):                                   # superset sums: I subset of ones(t)
            lowb = np.array([s for s in range(1 << m) if not (s >> i) & 1])
            V[:, lowb] = V[:, lowb] + V[:, lowb | (1 << i)]
        M[:, :1 << m] += V
    assert all(M[x, 0] == b**n for x in range(X))
    return M

def worst_pair(M, b, n):
    """min over pairs of max over I of |difference| (exact); floats only pre-select, integers decide."""
    X = M.shape[0]; Mf = M.astype(float) / float(b**n)
    best = None
    cand = []
    for x in range(X - 1):
        d = np.abs(Mf[x + 1:, 1:] - Mf[x, 1:]).max(axis=1)
        j = int(d.argmin()); cand.append((d[j], x, x + 1 + j))
    cand.sort()
    for _, x, y in cand[:20]:
        g = max(abs(M[x, I] - M[y, I]) for I in range(1, X))
        if best is None or g < best[0]:
            I = max(range(1, X), key=lambda I: abs(M[x, I] - M[y, I])); best = (g, x, y, I)
    return best

def Xq(n, q): return 1 + math.log(n) / (1 + math.log(1 / q))

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    qs = [(1, 1000000), (1, 1000), (1, 100), (1, 10), (1, 4), (1, 2), (3, 4), (9, 10), (99, 100), (999, 1000)]
    print("   n        q    min_pairs max_I |gap|   log(1/gap)   p^-1 log n X^1.55   ratio C   |I|   pair (letters 1..n)")
    top = 0
    for n in range(2, nmax + 1):
        for a, b in qs:
            M = moments(n, a, b)
            g, x, y, I = worst_pair(M, b, n)
            assert g > 0
            q = a / b; lg = n * math.log(b) - math.log(g)
            rhs = math.log(n) * Xq(n, q)**1.55 / (1 - q)
            top = max(top, lg / rhs)
            s = lambda w: "".join(str((w >> i) & 1) for i in range(n))
            if n in (2, 4, 7, nmax) : print("%4d %8.6g   %.6e   %9.4f   %12.4f   %9.5f   %3d   %s %s" % (n, q, math.exp(-lg), lg, rhs, lg / rhs, bin(I).count("1"), s(x), s(y)))
    print("largest ratio (= constant C needed for all these n and q): %.4f" % top)
