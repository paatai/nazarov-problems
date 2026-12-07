"""Scale-adaptive dyadic martingale beating sqrt(pi/2) in E|g| / E S(g)  (constructor A, two-point-bellman, TP4').

State (x, q): current value x and current square function q.  In ratio state r_i = x/q the next increment is
+- a_i q (fair sign), so q -> q sqrt(1+a_i^2) and r -> (r_i +- a_i)/sqrt(1+a_i^2).  The a_i are chosen so that the
down-child is exactly r_{i-1}; then the up-child is r_{i+1}: a birth-death chain 0 = r_0 < r_1 < ... < r_m, stopped
at r_m (and at time T).  r_1 is tuned so that r_k = 1 exactly; the first increment from (0,0) is +-1, landing at
(+-1, 1), i.e. ratio state r_k (negative side by symmetry).
Value of the rule, per unit first step:  V = E[|g| - lam S(g)] = v_k,  v_i = sqrt(1+a_i^2)/2 (v_{i-1}+v_{i+1}),
v_0 = sqrt(1+a_0^2) v_1, v_m = r_m - lam   (infinite horizon), and the same recursion run T times backward from
v = |r| - lam for the finite martingale truncated at depth T.
"""
import sys
import mpmath as mp

mp.mp.dps = 40


def down_step(ri, rim):
    """a > 0 with (ri - a)/sqrt(1+a^2) = rim, for 0 <= rim < ri."""
    den = 1 - rim ** 2
    if abs(den) < mp.mpf("1e-25"):
        return (ri ** 2 - 1) / (2 * ri)
    return (ri - rim * mp.sqrt(1 + ri ** 2 - rim ** 2)) / den


def up_chain(r1, nmax, rcap):
    r = [mp.mpf(0), mp.mpf(r1)]
    a = [r[1] / mp.sqrt(1 - r[1] ** 2), r[1]]  # a_0 (from 0 to +-r_1), a_1 (down-child 0)
    while len(r) < nmax:
        i = len(r) - 1
        ri, rim = r[i], r[i - 1]
        if i >= 2:
            a.append(down_step(ri, rim))
        rnext = (ri + a[i]) / mp.sqrt(1 + a[i] ** 2)
        r.append(rnext)
        if rnext > rcap:
            break
    return r, a


def tune_r1(k):
    """r_1 with r_k = 1 exactly (bisection; r_k increasing in r_1)."""
    lo, hi = mp.mpf("1e-6"), mp.mpf("0.999")
    for _ in range(200):
        mid = (lo + hi) / 2
        r, _ = up_chain(mid, k + 1, mp.mpf(10))
        if len(r) <= k or r[k] > 1:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def complete(r1, m):
    r, a = up_chain(r1, m + 1, mp.mpf(10))
    if len(r) < m + 1:
        return None
    return r[: m + 1], a[:m]


def value_infinite(r, a, lam):
    m = len(r) - 1
    # unknowns v_0..v_{m-1}; v_m known
    n = m
    A = mp.matrix(n, n)
    b = mp.matrix(n, 1)
    A[0, 0] = 1
    A[0, 1] = -mp.sqrt(1 + a[0] ** 2)
    for i in range(1, n):
        c = mp.sqrt(1 + a[i] ** 2) / 2
        A[i, i] = 1
        A[i, i - 1] = -c
        if i + 1 < n:
            A[i, i + 1] = -c
        else:
            b[i] = c * (r[m] - lam)
    return mp.lu_solve(A, b)


def value_truncated(r, a, lam, T):
    import numpy as np
    rf = np.array([float(x) for x in r])
    af = np.array([float(x) for x in a])
    m = len(rf) - 1
    c = np.sqrt(1 + af ** 2)
    v = np.abs(rf) - lam
    for _ in range(T):
        new = v.copy()
        new[0] = c[0] * v[1]
        new[1:m] = 0.5 * c[1:m] * (v[0:m - 1] + v[2:m + 1])
        new[m] = rf[m] - lam
        v = new
    return v


if __name__ == "__main__":
    lam = mp.sqrt(mp.pi / 2)
    best = None
    for k in [3, 4, 6, 8, 12, 16, 24]:
        r1 = tune_r1(k)
        for m in range(k + 1, 4 * k + 40):
            res = complete(r1, m)
            if res is None:
                break
            r, a = res
            if r[m] > 2:
                break
            vk = value_truncated(r, a, float(lam), 3000)[k]
            if best is None or vk > best[0]:
                best = (vk, k, m, r1)
        print(f"k={k}: r1={mp.nstr(r1, 8)}  best so far v_k={mp.nstr(best[0], 8)} (k={best[1]}, m={best[2]})", flush=True)
    vk, k, m, r1 = best
    r, a = complete(r1, m)
    for i in range(1, m):
        assert abs((r[i] - a[i]) / mp.sqrt(1 + a[i] ** 2) - r[i - 1]) < mp.mpf("1e-30")
        assert abs((r[i] + a[i]) / mp.sqrt(1 + a[i] ** 2) - r[i + 1]) < mp.mpf("1e-30")
    assert abs(a[0] / mp.sqrt(1 + a[0] ** 2) - r[1]) < mp.mpf("1e-30")
    print("chain r:", [mp.nstr(x, 6) for x in r])
    print("steps a:", [mp.nstr(x, 6) for x in a])
    for T in [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]:
        vt = value_truncated(r, a, float(lam), T)
        print(f"truncated at depth T={T}: v_k = {vt[k]:.10f}")
