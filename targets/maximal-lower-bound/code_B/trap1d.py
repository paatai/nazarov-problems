"""Diagonal stripes f(x,y) = g(x+y): the strong maximal function reduces to a 1D operator.

On the pixel grid, f[i,j] = g[i+j].  The average of f over the grid rectangle
[i0, i0+w) x [j0, j0+h) is the discrete trapezoid average
    T_{w,h}g(s0) = (1/(wh)) sum_{i<w, j<h} g[s0+i+j],   s0 = i0 + j0,
supported on cells s0 .. s0+w+h-2, and the rectangle contains pixel (i, j) with i+j = u
iff s0 <= u <= s0+w+h-2.  Hence the discrete strong maximal function of f at any pixel
on the anti-diagonal u is
    M_T g(u) = max_{w,h} max_{s0 in [u-w-h+2, u]} T_{w,h}g(s0)        (h = 1: box operator).
This file computes e(t) = t |{M g > t}| / |{g = 1}| for the discretized hierarchical sets
(box operator vs trapezoid operator) and the truncated p-integrals
    R_p(t0) = int_{t0}^1 p t^(p-2) e(t) dt   (ideal value with e = 1: p (1 - t0^(p-1))/(p-1)).
"""
import sys
import numpy as np
import numba as nb


def hier_int(m, delta, K, q):
    """Integer hierarchical set: level-0 interval of q cells, gap_k = max(1, round(delta*ell_{k-1}))."""
    blocks = [(0, q)]
    ell = q
    gaps = []
    for k in range(1, K + 1):
        g = max(1, int(round(delta * ell)))
        gaps.append(g)
        new = []
        for i in range(m):
            off = i * (ell + g)
            new += [(a + off, b + off) for (a, b) in blocks]
        blocks = new
        ell = m * ell + (m - 1) * g
    return blocks, ell, gaps


@nb.njit(parallel=True, cache=True)
def trap_max(g, W, boxonly):
    N = g.shape[0]
    P = np.zeros(N + 1)
    for k in range(N):
        P[k + 1] = P[k] + g[k]
    Q = np.zeros(N + 2)
    for k in range(N + 1):
        Q[k + 1] = Q[k] + P[k]
    nth = nb.get_num_threads()
    out = np.zeros((nth, N))
    Hmax = 1 if boxonly else W
    for w in nb.prange(1, W + 1):
        tid = nb.np.ufunc.parallel._get_thread_id()
        loc = out[tid]
        for h in range(1, min(w, Hmax) + 1):
            span = w + h - 1
            nS = N - span + 1          # s0 in [0, N - span]
            if nS <= 0:
                continue
            A = np.empty(nS)
            inv = 1.0 / (w * h)
            for s0 in range(nS):
                A[s0] = (Q[s0 + w + h] - Q[s0 + h] - Q[s0 + w] + Q[s0]) * inv
            # sliding max over windows of length span: M[u] = max A[s0], s0 in [u-span+1, u]
            dq = np.empty(nS, np.int64)
            head = 0
            tail = 0
            for u in range(N):
                if u < nS:
                    while tail > head and A[dq[tail - 1]] <= A[u]:
                        tail -= 1
                    dq[tail] = u
                    tail += 1
                while tail > head and dq[head] < u - span + 1:
                    head += 1
                if tail > head:
                    v = A[dq[head]]
                    if v > loc[u]:
                        loc[u] = v
    res = np.zeros(N)
    for t in range(nth):
        for u in range(N):
            if out[t, u] > res[u]:
                res[u] = out[t, u]
    return res


def e_curve(Mv, Emeas, ts):
    return np.array([t * np.count_nonzero(Mv > t) / Emeas for t in ts])


def Rp(ts, e, p):
    """trapezoid rule for int p t^(p-2) e(t) dt on the grid ts (increasing)."""
    y = p * ts ** (p - 2) * e
    return np.trapezoid(y, ts)


if __name__ == "__main__":
    import time
    from oned import level_data
    cases = [(2, 0.5, 4, 6), (2, 0.25, 5, 6), (2, 0.125, 6, 8), (2, 0.0625, 7, 16)]
    if len(sys.argv) > 1:
        cases = cases[: int(sys.argv[1])]
    for (m, d, K, q) in cases:
        blocks, ell, gaps = hier_int(m, d, K, q)
        Emeas = m ** K * q
        rho = Emeas / ell
        margin = ell
        N = ell + 2 * margin
        g = np.zeros(N)
        for (a, b) in blocks:
            g[margin + a: margin + b] = 1.0
        W = ell + 2          # kernels with w > |E|/t (w >= h) have average < t for t > rho_K
        t0 = time.time()
        Mb = trap_max(g, W, True)
        Mt = trap_max(g, W, False)
        s = np.array([a for a, b in blocks], float)
        e_ = np.array([b for a, b in blocks], float)
        ts = np.linspace(rho * 1.02, 0.999, 300)
        eb = e_curve(Mb, Emeas, ts)
        et = e_curve(Mt, Emeas, ts)
        ec = np.array([t * level_data(s, e_, t)[2] / Emeas for t in ts])
        touch = (Mt[0] > ts[0]) or (Mt[-1] > ts[0])
        print(f"m={m} delta={d} K={K} q={q}: ell_K={ell} |E|={Emeas} rho_K={rho:.3f} gaps={gaps} "
              f"N={N} [{time.time()-t0:.1f}s] boundary_touch={touch}")
        for tt in (0.95, 0.9, 0.8, 0.7, 0.6):
            if tt > ts[0]:
                i = np.argmin(abs(ts - tt))
                print(f"   t={ts[i]:.3f}: e_cont_box={ec[i]:.4f}  e_disc_box={eb[i]:.4f}  e_disc_trap={et[i]:.4f}")
        for p in (1.5, 2.0, 3.0):
            ideal = p * (1 - ts[0] ** (p - 1)) / (p - 1)
            print(f"   p={p}: R_p(t0={ts[0]:.3f})/ideal: cont_box={Rp(ts, ec, p)/ideal:.4f} "
                  f"disc_box={Rp(ts, eb, p)/ideal:.4f} disc_trap={Rp(ts, et, p)/ideal:.4f}")
        print("   max over t of e:  cont_box %.4f  disc_box %.4f  disc_trap %.4f" % (ec.max(), eb.max(), et.max()),
              flush=True)
