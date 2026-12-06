"""Monte Carlo for the asynchronous l^p-relaxation on stars and brooms (constructor A).

Discrete time: at each step one vertex, uniform among all N vertices, is replaced by the p-mean
argmin_y sum_{w~v} |y - f(w)|^p of its neighbours.  tau = first t with max f_t - min f_t <= eps.

Bristles/leaves are stored as "value ids" with multiplicities, so a hub update costs O(#distinct values).
"""
import sys
import numpy as np
from numba import njit


@njit(cache=True)
def pmean_w(xs, ws, m, extra, has_extra, p):
    """p-mean of the weighted multiset {xs[i] (weight ws[i]), i<m} plus optionally one extra point."""
    lo = 1e300
    hi = -1e300
    for i in range(m):
        if ws[i] > 0:
            if xs[i] < lo:
                lo = xs[i]
            if xs[i] > hi:
                hi = xs[i]
    if has_extra:
        lo = min(lo, extra)
        hi = max(hi, extra)
    if hi - lo <= 0.0:
        return lo
    a = lo
    b = hi
    for _ in range(200):
        y = 0.5 * (a + b)
        g = 0.0
        for i in range(m):
            if ws[i] > 0:
                d = y - xs[i]
                if d > 0:
                    g += ws[i] * d ** (p - 1.0)
                elif d < 0:
                    g -= ws[i] * (-d) ** (p - 1.0)
        if has_extra:
            d = y - extra
            if d > 0:
                g += d ** (p - 1.0)
            elif d < 0:
                g -= (-d) ** (p - 1.0)
        if g > 0:
            b = y
        else:
            a = y
        if b - a < 1e-15 * (hi - lo):
            break
    return 0.5 * (a + b)


@njit(cache=True)
def star_run(n, p, eps, seed, max_steps):
    """Star K_{1,n}; f0 = 1 at leaf 0, 0 elsewhere.  Returns tau (or -1 if > max_steps)."""
    np.random.seed(seed)
    N = n + 1
    cap = 100000
    vals = np.zeros(cap)
    cnt = np.zeros(cap, np.int64)
    vals[0] = 0.0
    vals[1] = 1.0
    cnt[0] = n - 1
    cnt[1] = 1
    nids = 2
    leaf = np.zeros(n, np.int64)
    leaf[0] = 1
    cval = 0.0
    cid = 0  # id whose value equals the centre value (centre itself not counted in cnt)
    t = 0
    while t <= max_steps:
        mx = cval
        mn = cval
        for i in range(nids):
            if cnt[i] > 0:
                if vals[i] > mx:
                    mx = vals[i]
                if vals[i] < mn:
                    mn = vals[i]
        if mx - mn <= eps:
            return t
        t += 1
        v = np.random.randint(0, N)
        if v == n:
            y = pmean_w(vals, cnt, nids, 0.0, False, p)
            if nids >= cap:
                return -2
            vals[nids] = y
            cid = nids
            nids += 1
            cval = y
        else:
            cnt[leaf[v]] -= 1
            leaf[v] = cid
            cnt[cid] += 1
    return -1


@njit(cache=True)
def broom_run(n, k1, L, p, eps, seed, max_steps, hub0):
    """Broom: hub with n bristles (bristles 0..k1-1 start at 1, others at 0) and a handle path
    z_1..z_L attached to the hub (z_1 ~ hub).  Hub starts at hub0, path at 0.
    Returns (tau, hub value at tau, number of hub updates)."""
    np.random.seed(seed)
    N = n + 1 + L
    cap = 512
    vals = np.zeros(cap)
    cnt = np.zeros(cap, np.int64)
    vals[0] = 0.0
    vals[1] = 1.0
    vals[2] = hub0
    cnt[0] = n - k1
    cnt[1] = k1
    nids = 3
    leaf = np.zeros(n, np.int64)
    for i in range(k1):
        leaf[i] = 1
    cid = 2
    hub = hub0
    z = np.zeros(L + 1)  # z[1..L]; z[0] unused (hub)
    t = 0
    check = max(1, N // 64)
    hubups = 0
    while t <= max_steps:
        if t % check == 0:
            mx = hub
            mn = hub
            for i in range(nids):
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
                return t, hub, hubups
        t += 1
        v = np.random.randint(0, N)
        if v < n:
            cnt[leaf[v]] -= 1
            leaf[v] = cid
            cnt[cid] += 1
        elif v == n:
            hubups += 1
            if L > 0:
                y = pmean_w(vals, cnt, nids, z[1], True, p)
            else:
                y = pmean_w(vals, cnt, nids, 0.0, False, p)
            if nids >= cap:
                # compact ids with zero count
                remap = -np.ones(cap, np.int64)
                m = 0
                for i in range(nids):
                    if cnt[i] > 0:
                        remap[i] = m
                        vals[m] = vals[i]
                        cnt[m] = cnt[i]
                        m += 1
                for i in range(m, cap):
                    cnt[i] = 0
                for u in range(n):
                    leaf[u] = remap[leaf[u]]
                nids = m
                if nids >= cap:
                    return -2, hub, hubups
            vals[nids] = y
            cnt[nids] = 0
            cid = nids
            nids += 1
            hub = y
        else:
            j = v - n  # 1..L
            if j == L:
                z[j] = z[j - 1] if L > 1 else hub
            elif j == 1:
                z[j] = 0.5 * (hub + z[2]) if L > 1 else hub
            else:
                z[j] = 0.5 * (z[j - 1] + z[j + 1])
    return -1, hub, hubups


def star_stats(n, p, eps, runs, seed0=1):
    N = n + 1
    ts = np.array([star_run(n, p, eps, seed0 + r, 10**9) for r in range(runs)], dtype=float)
    return ts.mean() / N, ts.std() / N / np.sqrt(runs), (ts.mean() / (N * np.log(n)))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "star"
    if what == "star":
        runs = int(sys.argv[2]) if len(sys.argv) > 2 else 400
        print("n, version, E tau_2/N, E tau_p2/N, E tau_p2/(N ln n), ratio")
        for n in [100, 1000, 10000, 100000]:
            # version (i): eps = 1/4, p2 = 1 + ln n
            m2, s2, _ = star_stats(n, 2.0, 0.25, runs)
            mp, sp, cp = star_stats(n, 1.0 + np.log(n), 0.25, runs)
            print(f"{n:7d} (i)  {m2:.3f}+-{s2:.3f}  {mp:.3f}+-{sp:.3f}  {cp:.3f}  {mp/m2:.2f}", flush=True)
            eps = 0.5 / np.sqrt(n)
            m2, s2, _ = star_stats(n, 2.0, eps, runs)
            mp, sp, cp = star_stats(n, 3.0, eps, runs)
            print(f"{n:7d} (ii) {m2:.3f}+-{s2:.3f}  {mp:.3f}+-{sp:.3f}  {cp:.3f}  {mp/m2:.2f}", flush=True)
    elif what == "broom":
        n = int(sys.argv[2]); rho = float(sys.argv[4]); runs = int(sys.argv[5])
        L = int(sys.argv[3]) if sys.argv[3] != "sqrt" else int(np.ceil(np.sqrt(n)))
        hub0 = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
        eps = float(sys.argv[7]) if len(sys.argv) > 7 else 0.25
        p2 = float(sys.argv[8]) if len(sys.argv) > 8 else 3.0
        k1 = int(round(rho * n))
        N = n + 1 + L
        for p in [2.0, p2]:
            res = [broom_run(n, k1, L, p, eps, 1000 + r, 10**10, hub0) for r in range(runs)]
            ts = np.array([r[0] for r in res], dtype=float)
            hubs = np.array([r[1] for r in res])
            print(f"n={n} L={L} rho={rho} hub0={hub0} eps={eps} p={p}: E tau/N = {ts.mean()/N:.2f} "
                  f"(sd {ts.std()/N:.2f}, min {ts.min()/N:.2f}, max {ts.max()/N:.2f}); ln n = {np.log(n):.2f}; "
                  f"mean hub at tau {hubs.mean():.3f}", flush=True)
