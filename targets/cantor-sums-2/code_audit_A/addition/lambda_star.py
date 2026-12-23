# Curated by Paata Ivanisvili
"""Consistency test.  Remark (1) of the sheet: if L*(1/a)+L*(1/b) < 1, L*(theta)=inf_{c>0} sum_n ||c theta^n||, then C_a+lambda C_b is a null set for a dense
G_delta set of lambda.  For a pair whose sums contain intervals for every lambda we must therefore have L*(1/a)+L*(1/b) >= 1.  Lower bound for L* by branch and
bound over c in [1,theta): c-intervals are bisected; on an interval the sum over -30<=n<=n1 is bounded below term by term.
Floating point: numerical evidence, not a proof."""
import heapq
def lower(theta, target, n0=-30, nmax=60, maxnodes=2000000):
    """best-first search: returns (lower bound of the infimum, best value found, c)"""
    import math
    P = [theta ** n for n in range(n0, nmax + 1)]
    def lb(lo, hi):
        s = 0.0
        for p in P:
            x, y = lo * p, hi * p
            if y - x >= 1: break
            fx, fy = math.floor(x + 0.5), math.floor(y + 0.5)
            if fx != fy: 
                # a half-integer lies inside; the minimum of ||.|| on [x,y] is at an end point (or 0 if an integer lies inside)
                s += 0.0 if math.floor(y) >= math.ceil(x) else min(abs(x - round(x)), abs(y - round(y)))
            else: s += 0.0 if x <= fx <= y else min(abs(x - fx), abs(y - fy))
        return s
    def val(c):
        s = 0.0; best = None
        for p in P:
            x = c * p
            if x > 1e13: break
            s += abs(x - round(x))
            if s > 5: break
        return s
    h = [(lb(1.0, theta), 1.0, theta)]; best = (9, None); k = 0
    while h and k < maxnodes:
        l, lo, hi = heapq.heappop(h); k += 1
        if l >= min(target, best[0]): return l, best, k
        if hi - lo < 1e-13: return l, best, k
        m = (lo + hi) / 2
        for u, v in ((lo, m), (m, hi)): heapq.heappush(h, (lb(u, v), u, v))
    return (h[0][0] if h else target), best, k
th = (3 + 17 ** .5) / 2; rh = 2.658967081916994; r2 = 1 + 2 ** .5
for name, t in (("3", 3.0), ("4", 4.0), ("5", 5.0), ("6", 6.0), ("7", 7.0), ("theta=(3+sqrt17)/2", th), ("rho", rh), ("1+sqrt2", r2)):
    l, b, k = lower(t, 3.0, maxnodes=300000); print("%-20s L* >= %.5f   (nodes %d)" % (name, l, k), flush=True)
