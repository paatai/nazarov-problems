"""Exact level-set computation of ||M chi_E||_p^p for a finite union of intervals E in R.

M = uncentered Hardy-Littlewood maximal operator on R.  For f = chi_E and 0 < t < 1,
    {M f > t} = U_t  u  V_t,   U_t = {M_R f > t},  V_t = {M_L f > t},
and with G(x) = |E cap (-inf, x)| - t x:
    U_t = {x : G(x) < sup_{y>x} G(y)},   V_t = {x : G(x) > inf_{y<x} G(y)}.
G is piecewise linear, so |U_t|, |V_t|, |U_t u V_t| are computed exactly for each t;
the t-integral  ||Mf||_p^p = int_0^1 p t^(p-1) |{Mf>t}| dt  is done by quadrature in s = log t.
"""
import numpy as np


def hier_set(m, delta, K, ell0=1.0):
    """Level-K cluster: level-0 = interval of length ell0; level-k cluster = m level-(k-1)
    clusters separated by gaps d_k = delta * ell_{k-1}.  Returns sorted (starts, ends)."""
    starts = np.array([0.0])
    ell = ell0
    for k in range(1, K + 1):
        d = delta * ell
        offs = np.arange(m) * (ell + d)
        starts = (starts[None, :] + offs[:, None]).ravel()
        ell = m * ell + (m - 1) * d
    starts.sort()
    return starts, starts + ell0


def level_data(s, e, t):
    """Return (|U_t|, |V_t|, |U_t u V_t|, |V_t minus U_t|) exactly, for 0<t<1."""
    lens = e - s
    P_s = np.concatenate(([0.0], np.cumsum(lens)[:-1]))
    P_e = P_s + lens
    GS = P_s - t * s
    GE = P_e - t * e
    E = lens.sum()
    # S_j = max_{i>=j} GE_i  (sup of G to the right of s_j);  I_j = min_{i<=j} GS_i
    S = np.maximum.accumulate(GE[::-1])[::-1]
    I = np.minimum.accumulate(GS)
    g = s[1:] - e[:-1]                       # gaps
    u = (S[1:] - GS[1:]) / t                 # U-part at right end of gap j (uncapped)
    v = (GE[:-1] - I[:-1]) / t               # V-part at left end of gap j (uncapped)
    left = (S[0] - GS[0]) / t                # U-part of (-inf, s_0)
    right = (GE[-1] - I[-1]) / t             # V-part of (e_last, inf)
    U = E + np.minimum(g, u).sum() + left
    V = E + np.minimum(g, v).sum() + right
    UV = E + np.minimum(g, u + v).sum() + left + right
    loss = UV - U
    return U, V, UV, loss


def norm_p(s, e, p, n_t=6000, t_lo=1e-14):
    """||M chi_E||_p^p.  Quadrature on s=log t over [log t_lo, 0] (composite Simpson) +
    analytic tail for t<t_lo where |{M>t}| <= 2|E|/t."""
    E = (e - s).sum()
    xs = np.linspace(np.log(t_lo), 0.0, 2 * n_t + 1)
    ts = np.exp(xs)
    vals = np.empty_like(ts)
    for i, t in enumerate(ts):
        if t >= 1.0:
            vals[i] = E  # |{M>=1}| = |E| (limit), weight finite; harmless at endpoint
        else:
            vals[i] = level_data(s, e, t)[2]
    integrand = p * ts ** p * vals           # p t^(p-1) F(t) dt = p t^p F(t) ds
    h = xs[1] - xs[0]
    simpson = h / 3 * (integrand[0] + integrand[-1] + 4 * integrand[1:-1:2].sum()
                       + 2 * integrand[2:-1:2].sum())
    tail = 2 * E * p * t_lo ** (p - 1) / (p - 1)
    return simpson + tail, E


def tau_K(m, delta, K):
    rho_Km1 = (1 + (1 - 1 / m) * delta) ** (-(K - 1))
    return rho_Km1 / (1 + delta)


if __name__ == "__main__":
    import sys
    # sanity: single interval -> (p+1)/(p-1)
    for p in (1.5, 2.0, 3.0):
        val, E = norm_p(np.array([0.0]), np.array([1.0]), p)
        print(f"interval p={p}: ratio={val/E:.6f}  exact (p+1)/(p-1)={(p+1)/(p-1):.6f}")
    # rising sun check |U_t| = |E|/t on a random union of intervals
    rng = np.random.default_rng(0)
    pts = np.sort(rng.uniform(0, 50, 40))
    s, e = pts[0::2], pts[1::2]
    E = (e - s).sum()
    for t in (0.05, 0.3, 0.7, 0.95):
        U, V, UV, loss = level_data(s, e, t)
        print(f"t={t}: |U|t/|E|={U*t/E:.12f} |V|t/|E|={V*t/E:.12f}")
