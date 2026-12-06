"""Strong maximal function of a pixel image f (constant on unit pixels, zero outside the N x N grid),
with a rigorous bracket for the CONTINUOUS operator M_S at every point x of pixel (c, r):

  Low(c,r) <= M_S f(x) <= Up(c,r),

  Low(c,r) = max over grid row-intervals J containing row r of max(ML_J(c), MR_J(c)),
  Up(c,r)  = max of U_J(c) over grid J with  J contains r,  J = [r+1, y2],  or  J = [y1, r-1],
  U_J(c)   = max(g_J(c), MR_J(c+1), ML_J(c-1)),

where g_J(c) = mean of f over the cells (c, rows of J), MR_J(c) = max_{b>=c} mean g_J[c..b],
ML_J(c) = max_{a<=c} mean g_J[a..c]  (proof of the bracket: constructor_B.md, Section 6.2).
Cost O(N^3): for each row interval J the 1D right/left maxima are computed by a monotone stack.
"""
import numpy as np
import numba as nb


@nb.njit(cache=True)
def _mr_ml(g, MR, ML, ss, sl):
    N = g.shape[0]
    top = 0
    for c in range(N - 1, -1, -1):
        s = g[c]
        l = 1.0
        while top > 0 and ss[top - 1] * l > s * sl[top - 1]:
            s += ss[top - 1]
            l += sl[top - 1]
            top -= 1
        MR[c] = s / l
        ss[top] = s
        sl[top] = l
        top += 1
    top = 0
    for c in range(N):
        s = g[c]
        l = 1.0
        while top > 0 and ss[top - 1] * l > s * sl[top - 1]:
            s += ss[top - 1]
            l += sl[top - 1]
            top -= 1
        ML[c] = s / l
        ss[top] = s
        sl[top] = l
        top += 1


@nb.njit(parallel=True, cache=True)
def strong_bracket(f):
    N = f.shape[0]                    # rows r = first index, columns c = second index
    P = np.zeros((N + 1, N))
    for r in range(N):
        for c in range(N):
            P[r + 1, c] = P[r, c] + f[r, c]
    nth = nb.get_num_threads()
    LOW = np.zeros((nth, N, N))
    UP = np.zeros((nth, N, N))
    for j1 in nb.prange(N):
        tid = nb.np.ufunc.parallel._get_thread_id()
        low = LOW[tid]
        up = UP[tid]
        g = np.empty(N)
        MR = np.empty(N)
        ML = np.empty(N)
        ss = np.empty(N)
        sl = np.empty(N)
        SL = np.zeros(N)
        SU = np.zeros(N)
        for j2 in range(N - 1, j1 - 1, -1):
            h = j2 - j1 + 1
            nz = False
            for c in range(N):
                g[c] = (P[j2 + 1, c] - P[j1, c]) / h
                if g[c] != 0.0:
                    nz = True
            if nz:
                _mr_ml(g, MR, ML, ss, sl)
                for c in range(N):
                    lv = MR[c] if MR[c] > ML[c] else ML[c]
                    uv = g[c]
                    if c + 1 < N and MR[c + 1] > uv:
                        uv = MR[c + 1]
                    if c >= 1 and ML[c - 1] > uv:
                        uv = ML[c - 1]
                    if lv > SL[c]:
                        SL[c] = lv
                    if uv > SU[c]:
                        SU[c] = uv
                    if j2 + 1 < N and uv > up[j2 + 1, c]:      # J = [j1, j2] ends at row (j2+1)-1
                        up[j2 + 1, c] = uv
            # rows r = j2: all J = [j1, j2'] with j2' >= j2 contain r
            for c in range(N):
                if SL[c] > low[j2, c]:
                    low[j2, c] = SL[c]
                if SU[c] > up[j2, c]:
                    up[j2, c] = SU[c]
        if j1 >= 1:                                            # J = [j1, *] starts at row (j1-1)+1
            for c in range(N):
                if SU[c] > up[j1 - 1, c]:
                    up[j1 - 1, c] = SU[c]
    lo = np.zeros((N, N))
    hi = np.zeros((N, N))
    for t in range(nth):
        for r in range(N):
            for c in range(N):
                if LOW[t, r, c] > lo[r, c]:
                    lo[r, c] = LOW[t, r, c]
                if UP[t, r, c] > hi[r, c]:
                    hi[r, c] = UP[t, r, c]
    return lo, hi


def e_bracket(lo, hi, Emeas, ts):
    """t |{M_S f > t}| / |E| bracket (valid if the level set stays inside the grid)."""
    elo = np.array([t * np.count_nonzero(lo > t) / Emeas for t in ts])
    ehi = np.array([t * np.count_nonzero(hi > t) / Emeas for t in ts])
    return elo, ehi


def touches(hi, t):
    return (hi[0, :] > t).any() or (hi[-1, :] > t).any() or (hi[:, 0] > t).any() or (hi[:, -1] > t).any()


def square_exact_e(n, t):
    """Exact continuous e(t) for an n x n square: {phi(x) phi(y) > t}, phi = min(1, n/(n+d))."""
    # in units of n: area of {(x,y): phi(x)phi(y) > t}, phi(x) = 1 on [0,1], 1/(1+d) outside
    # = int over x of |{y: phi(y) > t/phi(x)}|; |{phi > s}| = 1 + 2(1/s - 1) for s<1, else 1 (s<=1)
    from scipy.integrate import quad
    def meas(s):
        return 0.0 if s >= 1 else 1 + 2 * (1 / s - 1)
    # x in [0,1]: phi=1 -> meas(t); outside: d in (0, 1/t - 1), phi = 1/(1+d)
    inner = meas(t)
    outer = 2 * quad(lambda d: meas(t * (1 + d)), 0, 1 / t - 1, limit=200)[0]
    return t * (inner + outer)
