"""Independent Monte Carlo for the audit (hostile auditor), written without reusing constructor code.

Model (source eq:pdef): at each step t>=1 a vertex v_t uniform on V (i.i.d.) is replaced by
argmin_y sum_{w~v} |f(w)-y|^p.  tau_p(eps) = min{t>=0 : max f_t - min f_t <= eps}.

Three simulators:
  general_run : arbitrary graph (CSR adjacency), exact osc check every step -- used only to validate the
                specialised simulators on small instances.
  star_run    : star K_{1,n}, leaves stored as (value-id, count) classes, exact osc every step.
  broom_run   : broom (hub, n bristles, handle z_1..z_L), bristles as value classes, handle as array;
                returns rich diagnostics (s_1, k', T_1, hub minimum on [s_1,T], f_T(hub), f_T(z_L), osc at checkpoints).
"""
import numpy as np
from numba import njit


@njit(cache=True)
def pmean(xs, ws, m, p):
    """p-mean (unique zero of sum_i ws[i] psi_p(y - xs[i])) of a weighted multiset, by bisection."""
    lo = 1e300
    hi = -1e300
    for i in range(m):
        if ws[i] > 0:
            if xs[i] < lo:
                lo = xs[i]
            if xs[i] > hi:
                hi = xs[i]
    if hi <= lo:
        return lo
    a = lo
    b = hi
    for _ in range(300):
        y = 0.5 * (a + b)
        g = 0.0
        for i in range(m):
            w = ws[i]
            if w > 0:
                d = y - xs[i]
                if d > 0:
                    g += w * d ** (p - 1.0)
                elif d < 0:
                    g -= w * (-d) ** (p - 1.0)
        if g > 0:
            b = y
        else:
            a = y
        if b - a <= 1e-16 * (hi - lo) + 1e-300:
            break
    return 0.5 * (a + b)


@njit(cache=True)
def general_run(indptr, indices, f0, p, eps, seed, max_steps):
    np.random.seed(seed)
    f = f0.copy()
    N = f.shape[0]
    xs = np.zeros(N)
    ws = np.ones(N)
    t = 0
    while t <= max_steps:
        if f.max() - f.min() <= eps:
            return t
        t += 1
        v = np.random.randint(0, N)
        d = indptr[v + 1] - indptr[v]
        for i in range(d):
            xs[i] = f[indices[indptr[v] + i]]
        f[v] = pmean(xs, ws, d, p)
    return -1


@njit(cache=True)
def star_run(n, p, eps, seed, max_steps):
    """Star K_{1,n}; leaf 0 starts at 1, everything else at 0.  Exact osc every step.
    Returns (tau, sigma_o, sigma_ell)."""
    np.random.seed(seed)
    N = n + 1
    cap = 4096
    vals = np.zeros(cap)
    cnt = np.zeros(cap, np.int64)
    vals[0] = 0.0
    cnt[0] = n - 1
    vals[1] = 1.0
    cnt[1] = 1
    nid = 2
    lid = np.zeros(n, np.int64)
    lid[0] = 1
    cv = 0.0   # centre value
    cidx = 0   # id holding the current centre value (for copies)
    s_o = -1
    s_l = -1
    t = 0
    while t <= max_steps:
        mx = cv
        mn = cv
        for i in range(nid):
            if cnt[i] > 0:
                if vals[i] > mx:
                    mx = vals[i]
                if vals[i] < mn:
                    mn = vals[i]
        if mx - mn <= eps:
            return t, s_o, s_l
        t += 1
        v = np.random.randint(0, N)
        if v == n:
            if s_o < 0:
                s_o = t
            cv = pmean(vals, cnt, nid, p)
            # compact if needed
            if nid >= cap:
                m = 0
                remap = -np.ones(cap, np.int64)
                for i in range(nid):
                    if cnt[i] > 0:
                        remap[i] = m
                        vals[m] = vals[i]
                        cnt[m] = cnt[i]
                        m += 1
                for i in range(m, cap):
                    cnt[i] = 0
                for u in range(n):
                    lid[u] = remap[lid[u]]
                nid = m
                if nid >= cap:
                    return -2, s_o, s_l
            vals[nid] = cv
            cnt[nid] = 0
            cidx = nid
            nid += 1
        else:
            if v == 0 and s_l < 0:
                s_l = t
            cnt[lid[v]] -= 1
            lid[v] = cidx
            cnt[cidx] += 1
    return -1, s_o, s_l


@njit(cache=True)
def broom_run(n, k, L, p, eps, seed, T_end, check_every, force_s1):
    """Broom: hub o, bristles 0..n-1 (0..k-1 start at 1), handle z_1..z_L (z_1 ~ o).  All else 0.
    Runs until osc <= eps (checked every `check_every` steps and at T_end) or until T_end.
    If force_s1 > 0, the step number force_s1 is forced to choose the hub (conditioning device; NOT the model).
    Returns array:
      [0] tau_upper (first checkpoint with osc<=eps, or -1 if none by T_end)
      [1] s1  [2] k' (1-bristles still at 1 at s1)  [3] T1 (all bristles chosen after s1; -1 if not by stop)
      [4] min hub value over hub updates in [s1, stop]  [5] hub value at stop  [6] z_L at stop
      [7] osc at stop  [8] number of hub updates  [9] max hub value over [s1, stop]  [10] stop time
      [11] number of hub updates in (s1, T1] with 1 <= K < 15540 (diagnostic)  [12] hub value at T1
      [13] osc at T1 (exact, -1 if T1 not reached)
    """
    np.random.seed(seed)
    N = n + L + 1
    cap = 8192
    vals = np.zeros(cap)
    cnt = np.zeros(cap, np.int64)
    vals[0] = 0.0
    cnt[0] = n - k
    vals[1] = 1.0
    cnt[1] = k
    nid = 2
    bid = np.zeros(n, np.int64)
    for i in range(k):
        bid[i] = 1
    hub = 0.0
    hid = 0
    z = np.zeros(L + 2)  # z[0] unused; z[1..L]
    orig = np.ones(n, np.uint8)  # original since s1 (only meaningful after s1)
    K = n
    s1 = -1
    kprime = -1
    T1 = -1
    hubmin = 1e9
    hubmax = -1e9
    hubups = 0
    tailups = 0
    hubT1 = -1.0
    oscT1 = -1.0
    xs = np.zeros(cap + 1)
    ws = np.zeros(cap + 1)
    t = 0
    tau = -1
    while True:
        if (t % check_every == 0) or (t == T_end):
            mx = hub
            mn = hub
            for i in range(nid):
                if cnt[i] > 0:
                    if vals[i] > mx:
                        mx = vals[i]
                    if vals[i] < mn:
                        mn = vals[i]
            for j in range(1, L + 1):
                if z[j] > mx:
                    mx = z[j]
                if z[j] < mn:
                    mn = z[j]
            if mx - mn <= eps:
                tau = t
                break
            if t >= T_end:
                break
        t += 1
        if force_s1 > 0 and t == force_s1:
            v = n
        else:
            v = np.random.randint(0, N)
        if v < n:
            cnt[bid[v]] -= 1
            bid[v] = hid
            cnt[hid] += 1
            if s1 > 0 and orig[v] == 1:
                orig[v] = 0
                K -= 1
                if K == 0:
                    T1 = t
                    hubT1 = hub
                    mx1 = hub
                    mn1 = hub
                    for i in range(nid):
                        if cnt[i] > 0:
                            if vals[i] > mx1:
                                mx1 = vals[i]
                            if vals[i] < mn1:
                                mn1 = vals[i]
                    for jj in range(1, L + 1):
                        if z[jj] > mx1:
                            mx1 = z[jj]
                        if z[jj] < mn1:
                            mn1 = z[jj]
                    oscT1 = mx1 - mn1
        elif v == n:
            hubups += 1
            if s1 < 0:
                s1 = t
                kprime = cnt[1]
            elif K >= 1 and K < 15540:
                tailups += 1
            m = 0
            for i in range(nid):
                if cnt[i] > 0:
                    xs[m] = vals[i]
                    ws[m] = cnt[i]
                    m += 1
            if L > 0:
                xs[m] = z[1]
                ws[m] = 1.0
                m += 1
            y = pmean(xs, ws, m, p)
            if nid >= cap:
                mm = 0
                remap = -np.ones(cap, np.int64)
                for i in range(nid):
                    if cnt[i] > 0:
                        remap[i] = mm
                        vals[mm] = vals[i]
                        cnt[mm] = cnt[i]
                        mm += 1
                for i in range(mm, cap):
                    cnt[i] = 0
                for u in range(n):
                    bid[u] = remap[bid[u]]
                nid = mm
            vals[nid] = y
            cnt[nid] = 0
            hid = nid
            nid += 1
            hub = y
            if y < hubmin:
                hubmin = y
            if y > hubmax:
                hubmax = y
        else:
            j = v - n
            if j == L:
                z[j] = z[j - 1] if L > 1 else hub
            elif j == 1:
                z[1] = 0.5 * (hub + z[2])
            else:
                z[j] = 0.5 * (z[j - 1] + z[j + 1])
    # osc at stop
    mx = hub
    mn = hub
    for i in range(nid):
        if cnt[i] > 0:
            if vals[i] > mx:
                mx = vals[i]
            if vals[i] < mn:
                mn = vals[i]
    for j in range(1, L + 1):
        if z[j] > mx:
            mx = z[j]
        if z[j] < mn:
            mn = z[j]
    out = np.zeros(14)
    out[13] = oscT1
    out[0] = tau
    out[1] = s1
    out[2] = kprime
    out[3] = T1
    out[4] = hubmin
    out[5] = hub
    out[6] = z[L] if L > 0 else hub
    out[7] = mx - mn
    out[8] = hubups
    out[9] = hubmax
    out[10] = t
    out[11] = tailups
    out[12] = hubT1
    return out


def star_csr(n):
    """CSR adjacency of K_{1,n}; centre = index n."""
    indptr = [0]
    indices = []
    for u in range(n):
        indices.append(n)
        indptr.append(len(indices))
    indices.extend(range(n))
    indptr.append(len(indices))
    return np.array(indptr, np.int64), np.array(indices, np.int64)


def broom_csr(n, L):
    """CSR of broom; bristles 0..n-1, hub n, handle n+1..n+L (z_j = n+j)."""
    nb = [[] for _ in range(n + L + 1)]
    for u in range(n):
        nb[u].append(n)
        nb[n].append(u)
    prev = n
    for j in range(1, L + 1):
        v = n + j
        nb[v].append(prev)
        nb[prev].append(v)
        prev = v
    indptr = [0]
    indices = []
    for v in range(n + L + 1):
        indices.extend(nb[v])
        indptr.append(len(indices))
    return np.array(indptr, np.int64), np.array(indices, np.int64)
