"""Simulator for asynchronous l^p-relaxation on a star with n leaves whose hub
carries a path of length L (L = 0 gives the plain star K_{1,n}).

Vertices: hub, leaves 1..n, path p_1..p_L (p_1 ~ hub, p_j ~ p_{j+1}).
Initial profile: m leaves at 1, all other vertices (hub, remaining leaves,
path) at 0.  Discrete time exactly as in the source paper: at each step a
uniformly random vertex among the N = n + 1 + L vertices is updated to the
minimiser of sum_{w ~ v} |f(w) - y|^p.

Leaves store a label; label e has value ev[e].  Label 0 = value 0 (initial),
label 1 = value 1 (initial); every hub update creates a new label.
"""
import sys
import numpy as np
from numba import njit


@njit(cache=True)
def lp_center(vals, cn, k, b, wb, p):
    """Minimiser of sum_i cn[i] |vals[i]-y|^p + wb |b-y|^p."""
    if p == 2.0:
        s = wb * b
        c = wb
        for i in range(k):
            s += cn[i] * vals[i]
            c += cn[i]
        return s / c
    lo = 1e300
    hi = -1e300
    if wb > 0:
        lo = b
        hi = b
    for i in range(k):
        if vals[i] < lo:
            lo = vals[i]
        if vals[i] > hi:
            hi = vals[i]
    q = p - 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        F = 0.0
        if wb > 0:
            d = b - mid
            if d > 0:
                F += wb * d ** q
            elif d < 0:
                F -= wb * (-d) ** q
        for i in range(k):
            d = vals[i] - mid
            if d > 0:
                F += cn[i] * d ** q
            elif d < 0:
                F -= cn[i] * (-d) ** q
        if F > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < 1e-16:
            break
    return 0.5 * (lo + hi)


@njit(cache=True)
def run(n, m, L, p, eps, seed, tmax, chk):
    """Return (tau, osc at return) for one run; tau is exact if chk == 1,
    otherwise it is the first multiple of chk at which osc <= eps."""
    np.random.seed(seed)
    N = n + 1 + L
    cap = 4000000
    ev = np.zeros(cap)
    cnt = np.zeros(cap, np.int64)
    lab = np.zeros(n, np.int64)
    ev[0] = 0.0
    ev[1] = 1.0
    for i in range(n):
        lab[i] = 1 if i < m else 0
    cnt[1] = m
    cnt[0] = n - m
    hub = 0
    cur = 1
    lo = 0
    pv = np.zeros(max(L, 1))
    vals = np.empty(cap)
    cn = np.empty(cap)
    t = 0
    while t < tmax:
        t += 1
        v = np.random.randint(N)
        if v == 0:
            k = 0
            for e in range(lo, cur + 1):
                if cnt[e] > 0:
                    vals[k] = ev[e]
                    cn[k] = cnt[e]
                    k += 1
            if L > 0:
                y = lp_center(vals, cn, k, pv[0], 1.0, p)
            else:
                y = lp_center(vals, cn, k, 0.0, 0.0, p)
            cur += 1
            if cur >= cap:
                return -1, -1.0
            ev[cur] = y
            hub = cur
        elif v <= n:
            i = v - 1
            cnt[lab[i]] -= 1
            lab[i] = hub
            cnt[hub] += 1
        else:
            j = v - n - 1
            left = pv[j - 1] if j >= 1 else ev[hub]
            if j == L - 1:
                pv[j] = left
            else:
                pv[j] = 0.5 * (left + pv[j + 1])
        while lo < cur and cnt[lo] == 0:
            lo += 1
        if t % chk == 0:
            mx = ev[hub]
            mn = ev[hub]
            for e in range(lo, cur + 1):
                if cnt[e] > 0:
                    if ev[e] > mx:
                        mx = ev[e]
                    if ev[e] < mn:
                        mn = ev[e]
            for j in range(L):
                if pv[j] > mx:
                    mx = pv[j]
                if pv[j] < mn:
                    mn = pv[j]
            if mx - mn <= eps:
                return t, mx - mn
    return t, -2.0


def mean_tau(n, m, L, p, eps, runs, seed0=1, tmax=10**10, chk=1):
    out = np.empty(runs)
    for r in range(runs):
        t, o = run(n, m, L, p, eps, seed0 + r, tmax, chk)
        out[r] = t
    return out.mean(), out.std() / np.sqrt(runs), out


if __name__ == "__main__":
    print(mean_tau(100, 1, 0, 2.0, 0.25, 10))
