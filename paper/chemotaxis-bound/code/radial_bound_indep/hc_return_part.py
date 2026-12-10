"""Hostile audit C: independent test of the failure of Conjecture conj:L(ii) (constructor_C.md, Section 6.4).

Method (independent of code_B/code_C): finite-volume birth-death chain for the radial diffusion R on a piecewise-uniform
grid with nodes at r1, 1, a', a (cell masses w_i = int r e^{H(r)-H(0)} dr, conductances c = 1/int dr/(r e^{H-H(0)}),
Gauss-Legendre), evolved by UNIFORMIZATION, with a flag recording whether the chain has visited the node a'.
  layer 0 at node a  ->  transit part   D^tr_u  = e^{H(a)-H(0)} P(X_u=a, no visit to a') / w_a
  layer 1 at node a  ->  return part    D^ret_u = e^{H(a)-H(0)} P(X_u=a, visited a')   / w_a
Every operation is a convex combination of nonnegative numbers, so D^ret is computed with small RELATIVE error even when
it is ~1e-30 (no subtraction D - D^tr).  Discretization error is checked by halving h.

Output: S(a) = sup_u D^ret_u/(1+u^{-1/2}) on a log grid of u, with Delta_a = H(0)-H(a), delta_a = H(a')-H(a),
and the scaling test a^2 S(a) (exact scaling of the region r >= 1 predicts a^2 S(a) -> c_gamma > 0 as a -> infinity).

Usage: OMP_NUM_THREADS=1 nice -n 10 python3 hc_return_part.py > hc_return_part_out.txt
"""
import sys
import numpy as np
from numba import njit

R1 = 2 ** -0.5


def Hrel(r, g):
    r = np.asarray(r, dtype=float)
    h0 = g / 8 * (1 - np.log(2))
    out = np.zeros_like(r)
    m = (r >= R1) & (r < 1)
    out[m] = g / 4 * (np.log(r[m]) + 1 - r[m] ** 2) - h0
    m = r >= 1
    out[m] = -g / 4 * np.log(r[m]) - h0
    return out


XG, WG = np.polynomial.legendre.leggauss(12)


def integ(f, lo, hi):
    """Gauss-Legendre on [lo,hi] for arrays lo, hi (no breakpoints inside)."""
    mid, half = 0.5 * (lo + hi), 0.5 * (hi - lo)
    pts = mid[:, None] + half[:, None] * XG[None, :]
    return half * (f(pts) * WG[None, :]).sum(axis=1)


def build(g, special, h, rmin=0.05, rmax=10.0):
    brk = sorted(set([rmin, rmax] + [s for s in special if rmin < s < rmax]))
    nodes = [rmin]
    for lo, hi in zip(brk[:-1], brk[1:]):
        n = max(2, int(np.ceil((hi - lo) / h)))
        nodes.extend(list(np.linspace(lo, hi, n + 1)[1:]))
    r = np.array(nodes)
    mt = lambda x: x * np.exp(Hrel(x.ravel(), g).reshape(x.shape))
    res = integ(lambda x: 1.0 / mt(x), r[:-1], r[1:])     # resistances between neighbours
    c = 1.0 / res
    # cell boundaries at midpoints; split cells at breakpoints (r1, 1) which are nodes, so midpoints never straddle them
    edges = np.concatenate([[r[0]], 0.5 * (r[:-1] + r[1:]), [r[-1]]])
    # integrate cell masses on [edge_i, r_i] and [r_i, edge_{i+1}] separately (H is smooth on each)
    w = integ(mt, edges[:-1], r) + integ(mt, r, edges[1:])
    kp = np.zeros(len(r)); km = np.zeros(len(r))
    kp[:-1] = c / w[:-1]
    km[1:] = c / w[1:]
    return r, w, kp, km


@njit(cache=False)
def uniformize(kp, km, lam, i0, jflag, jobs, nmax):
    N = kp.shape[0]
    p0 = np.zeros(N); p1 = np.zeros(N)
    q0 = np.zeros(N); q1 = np.zeros(N)
    p0[i0] = 1.0
    stay = 1.0 - (kp + km) / lam
    up = kp / lam
    dn = km / lam
    out0 = np.zeros(nmax + 1); out1 = np.zeros(nmax + 1)
    out0[0] = p0[jobs]; out1[0] = p1[jobs]
    for n in range(1, nmax + 1):
        for j in range(N):
            v0 = p0[j] * stay[j]
            v1 = p1[j] * stay[j]
            if j > 0:
                v0 += p0[j - 1] * up[j - 1]
                v1 += p1[j - 1] * up[j - 1]
            if j < N - 1:
                v0 += p0[j + 1] * dn[j + 1]
                v1 += p1[j + 1] * dn[j + 1]
            q0[j] = v0; q1[j] = v1
        q1[jflag] += q0[jflag]
        q0[jflag] = 0.0
        for j in range(N):
            p0[j] = q0[j]; p1[j] = q1[j]
        out0[n] = p0[jobs]; out1[n] = p1[jobs]
    return out0, out1


def poisson_mix(seq, lam, us):
    from scipy.special import gammaln
    n = np.arange(len(seq))
    res = []
    for u in us:
        mu = lam * u
        lo = max(0, int(mu - 12 * np.sqrt(mu) - 20)); hi = min(len(seq) - 1, int(mu + 12 * np.sqrt(mu) + 20))
        nn = n[lo:hi + 1]
        lw = -mu + nn * np.log(mu) - gammaln(nn + 1)
        res.append(np.sum(np.exp(lw) * seq[lo:hi + 1]))
    return np.array(res)


def run(g, a, h, us, rmax=None):
    ap = 0.5 * (R1 + a)
    if rmax is None:
        rmax = max(3.0, 2.5 * a)
    r, w, kp, km = build(g, [R1, 1.0, ap, a], h, rmax=rmax)
    ia = int(np.argmin(np.abs(r - a))); jp = int(np.argmin(np.abs(r - ap)))
    assert abs(r[ia] - a) < 1e-12 and abs(r[jp] - ap) < 1e-12
    lam = 1.0001 * np.max(kp + km)
    nmax = int(lam * us.max() + 12 * np.sqrt(lam * us.max()) + 50)
    o0, o1 = uniformize(kp, km, lam, ia, jp, ia, nmax)
    fac = np.exp(Hrel(np.array([a]), g)[0]) / w[ia]
    Dtr = fac * poisson_mix(o0, lam, us)
    Dret = fac * poisson_mix(o1, lam, us)
    Delta = -Hrel(np.array([a]), g)[0]
    delta = Hrel(np.array([ap]), g)[0] - Hrel(np.array([a]), g)[0]
    return Dtr, Dret, Delta, delta, len(r), nmax


if __name__ == "__main__":
    us = np.logspace(-3.5, np.log10(20.0), 52)
    nrm = 1 + us ** -0.5
    jobs = [(100.0, [1.0, 1.25, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0], 0.01),
            (100.0, [1.0, 2.0, 4.0], 0.005),
            (200.0, [1.0, 1.5, 2.0, 3.0, 4.0], 0.005),
            (400.0, [1.0, 1.5, 2.0, 3.0, 4.0], 0.004)]
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        jobs = [(100.0, [1.0, 2.0], 0.02)]
    for g, alist, h in jobs:
        print(f"gamma = {g:g}, h = {h}")
        print("     a   Delta_a  delta_a     S(a)        u*     -logS/Delta  -logS/delta   a^2 S(a)    D^tr(u*)    N     nsteps")
        for a in alist:
            us_a = us
            Dtr, Dret, Delta, delta, N, nmax = run(g, a, h, us_a)
            nr = 1 + us_a ** -0.5
            k = int(np.argmax(Dret / nr))
            S = Dret[k] / nr[k]
            edge = " (sup at end of u-grid)" if k == len(us_a) - 1 else ""
            print(f"  {a:5.2f}  {Delta:7.3f}  {delta:7.3f}  {S:10.4e}  {us_a[k]:8.2e}   {-np.log(S) / Delta:8.4f}    "
                  f"{-np.log(S) / delta:8.4f}    {a * a * S:9.3e}   {Dtr[k]:9.3e}  {N:5d}  {nmax}{edge}", flush=True)
