"""Hostile audit N: N.6' across wall-contact switching times.

Robust solver: for each of the four wall-contact patterns (none, left, right, both) solve the equality-constrained strictly
convex problem by damped Newton keeping the other bounds strict; keep the pattern whose solution is feasible and satisfies the
KKT sign conditions. The uniform force cf is tuned (bisection) so that particle 1 is just stuck at the left wall in q**, and the
merging pair sits next to it; merging then pulls particle 1 off the wall (N.5: left particles move right as t decreases), so the
contact pattern switches along the path. We check: all gaps between consecutive particles outside the pair are nondecreasing
along the path (t decreasing), at every step, and the path is Lipschitz-like across the switching time.
Usage: python3 wall_switch.py SEED NTRIALS
"""
import sys
import numpy as np
from wall_merge import Ext, energy, grad_hess

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 11
NTR = int(sys.argv[2]) if len(sys.argv) > 2 else 20
rng = np.random.default_rng(SEED)


def newton_fixed(c, ext, cf, q0, fix_lo, fix_hi, pair=None, t=None, tol=1e-13):
    """Minimize E with q_0 fixed at 0 if fix_lo, q_{N-1} fixed at 1 if fix_hi, pair gap fixed if pair is not None.
    Returns (q, ok). ok=False if the iteration is blocked by a bound that should be free."""
    N = len(c)
    # parametrization q = M y + off
    cols = []
    off = np.zeros(N)
    idx_map = []
    for j in range(N):
        if fix_lo and j == 0:
            continue
        if fix_hi and j == N - 1:
            continue
        if pair is not None and j == pair + 1:
            continue
        idx_map.append(j)
    M = np.zeros((N, len(idx_map)))
    for k, j in enumerate(idx_map):
        M[j, k] = 1.0
    if pair is not None:
        r = pair
        if r in idx_map:
            M[r + 1, idx_map.index(r)] = 1.0
            off[r + 1] = t
        else:  # r = 0 fixed at 0
            off[r + 1] = t
        if fix_hi and r + 1 == N - 1:  # q_r = 1 - t fixed too
            if r in idx_map:
                k = idx_map.index(r)
                M = np.delete(M, k, axis=1)
                idx_map.remove(r)
            off[r] = 1.0 - t
            off[r + 1] = 1.0
    if fix_hi:
        off[N - 1] = 1.0
    if fix_lo:
        off[0] = 0.0
        if pair == 0:
            off[1] = t
    q = q0.copy()
    if fix_lo:
        q[0] = 0.0
        if pair == 0:
            q[1] = t
    if fix_hi:
        q[N - 1] = 1.0
        if pair is not None and pair + 1 == N - 1:
            q[N - 2] = 1.0 - t
    if pair is not None:
        q[pair + 1] = q[pair] + t
    if not (np.all(np.diff(q) > 0) and q[0] >= 0 and q[-1] <= 1):
        return q, False
    y = np.linalg.lstsq(M, q - off, rcond=None)[0] if M.shape[1] else np.zeros(0)
    q = M @ y + off
    E = energy(q, c, ext, cf)
    for it in range(400):
        g, H = grad_hess(q, c, ext, cf)
        gy = M.T @ g
        if M.shape[1] == 0 or np.max(np.abs(gy)) < tol * max(1.0, np.max(np.abs(g))):
            return q, True
        d = -np.linalg.solve(M.T @ H @ M, gy)
        s = 1.0
        while True:
            qn = M @ (y + s * d) + off
            ok = np.all(np.diff(qn) > 0) and (qn[0] > 0 or fix_lo) and (qn[-1] < 1 or fix_hi)
            if ok:
                En = energy(qn, c, ext, cf)
                if En <= E + 1e-8 * s * (gy @ d) + 1e-15 * abs(E):
                    break
            s *= 0.5
            if s < 1e-14:
                # blocked by a bound (pattern infeasible) unless already stationary up to rounding
                return q, bool(np.max(np.abs(gy)) < 1e-9 * max(1.0, np.max(np.abs(g))))
        y, q, E = y + s * d, qn, En
    g, _ = grad_hess(q, c, ext, cf)
    return q, bool(np.max(np.abs(M.T @ g)) < 1e-9 * max(1.0, np.max(np.abs(g))))


def solve(c, ext, cf, q0, pair=None, t=None):
    best = None
    for fl in (False, True):
        for fh in (False, True):
            q, ok = newton_fixed(c, ext, cf, q0, fl, fh, pair, t)
            if not ok:
                continue
            g, _ = grad_hess(q, c, ext, cf)
            sc = max(1.0, np.max(np.abs(g)))
            # KKT: derivative of E along feasible directions must be >= 0
            if fl:
                gl = g[0] + (g[1] if pair == 0 else 0.0)
                if gl < -1e-10 * sc:
                    continue
            if fh:
                gh = g[-1] + (g[-2] if pair is not None and pair + 1 == len(c) - 1 else 0.0)
                if gh > 1e-10 * sc:
                    continue
            E = energy(q, c, ext, cf)
            if best is None or E < best[1] - 1e-14 * abs(E):
                best = (q, E, (fl, fh))
    if best is None:
        raise RuntimeError("no KKT pattern")
    return best[0], best[2]


def feasible(q, r, t):
    N = len(q)
    qq = q.copy()
    x = min(max(0.5 * (q[r] + q[r + 1]) - t / 2, q[r - 1] + 1e-9 if r > 0 else 0.0), 1.0 - t)
    if r + 2 < N:
        x = min(x, q[r + 2] - t - 1e-9) if q[r + 2] - t - 1e-9 > (q[r - 1] if r > 0 else 0.0) else x
    qq[r], qq[r + 1] = x, x + t
    if not np.all(np.diff(qq) > 0):
        base = np.linspace(0.0, 1.0 - t, N - 1)
        qq = np.concatenate([base[:r + 1], base[r:] + t])
    return qq


def trial(beta):
    N = int(rng.integers(5, 22))
    c = 10.0 ** rng.uniform(-1.2, 1.2, N)
    c /= c.sum()
    dL, dR = rng.uniform(0.0, 2.0), rng.uniform(0.0, 2.0)
    atoms = []
    if rng.random() < 0.5:
        atoms.append((10.0 ** rng.uniform(-2, 0), -10.0 ** rng.uniform(-2, 0)))
    if rng.random() < 0.5:
        atoms.append((10.0 ** rng.uniform(-2, 0), 1 + 10.0 ** rng.uniform(-2, 0)))
    if dL + dR == 0:
        dL = 1.0
    ext = Ext(beta, dL, dR, atoms)
    r = int(rng.integers(1, min(4, N - 2)))  # pair (r, r+1) next to particle 0
    q0 = np.linspace(0.05, 0.95, N)
    lo, hi = -1.5, 6.0
    try:
        qa, pa = solve(c, ext, lo, q0)
        qb, pb = solve(c, ext, hi, q0)
    except RuntimeError:
        return None
    if pa[0] or not pb[0]:
        return None
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        try:
            qm, pm = solve(c, ext, mid, q0)
        except RuntimeError:
            return None
        if pm[0]:
            hi = mid
        else:
            lo = mid
    cf = hi + 10.0 ** rng.uniform(-5, -2) * max(1.0, abs(hi))
    q2, p2 = solve(c, ext, cf, q0)
    gam = q2[r + 1] - q2[r]
    ts = gam * np.concatenate([np.linspace(1, 0.02, 80), np.geomspace(0.02, 1e-6, 12)[1:]])
    path, pats = [q2], [p2]
    qprev = q2
    for t in ts[1:]:
        q_, p_ = solve(c, ext, cf, feasible(qprev, r, t), pair=r, t=t)
        path.append(q_)
        pats.append(p_)
        qprev = q_
    path = np.array(path)
    gaps = np.diff(path, axis=1)
    other = [s for s in range(N - 1) if s not in (r - 1, r, r + 1)]
    worst = min(np.min(np.diff(gaps[:, s])) / gaps[0, s] for s in other) if other else np.inf
    sw = [k for k in range(1, len(pats)) if pats[k] != pats[k - 1]]
    lip = np.max(np.max(np.abs(np.diff(path[:80], axis=0)), axis=1) / np.abs(np.diff(ts[:80])))
    return dict(N=N, r=r, worst=worst, switches=[(round(ts[k] / gam, 3), pats[k - 1], pats[k]) for k in sw],
                lip=lip, start=p2, end=pats[-1])


def main():
    out, tot, nsw, worst_sw, worst_all = [], 0, 0, np.inf, np.inf
    for beta in (0.3, 0.5, 0.8):
        for k in range(NTR):
            try:
                R = trial(beta)
            except (RuntimeError, np.linalg.LinAlgError) as e:
                out.append(f"beta={beta} trial {k}: failure {e!r}")
                continue
            if R is None:
                continue
            tot += 1
            worst_all = min(worst_all, R["worst"])
            if R["switches"]:
                nsw += 1
                worst_sw = min(worst_sw, R["worst"])
            out.append(f"beta={beta} N={R['N']} r={R['r']} start={R['start']} end={R['end']} switches(t/gamma)={R['switches']} "
                       f"min step change of other gaps={R['worst']:.2e} max|dq/dt|={R['lip']:.2e}")
    out.append(f"SEED={SEED} trials={tot} with contact switches along the path={nsw}; min relative step change of other "
               f"gaps: all={worst_all:.3e}, switching trials={worst_sw:.3e}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
