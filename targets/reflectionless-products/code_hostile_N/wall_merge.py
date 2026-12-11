"""Hostile audit N: independent test of Theorem N.6' (merging never shrinks other gaps) WITH wall contact,
and of the a.e.-sign / Lipschitz mechanism of step (L), (f'), (g').

Window [a,b]=[0,1]. Exterior: Lebesgue densities dL on (-inf,0), dR on (1,inf) (walls of finite upper density; this is the
borderline case |W'(s)| ~ dist(s,{a,b})^{-beta} of step (L)), plus optional exterior atoms. The uniform force cf is random
with large modulus, so that particles are pressed against a wall. Minimizers over K_N (or over the slice A_t) are computed by
an active-set Newton method in which only q_1 >= 0 and q_N <= 1 can be active (strict order is automatic by (b')); the KKT
signs of the active constraints are checked at the end.
Usage: python3 wall_merge.py SEED TRIALS_PER_BETA
"""
import sys
import numpy as np

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 7
NTR = int(sys.argv[2]) if len(sys.argv) > 2 else 10
CRIT = len(sys.argv) > 3 and sys.argv[3] == 'crit'
rng = np.random.default_rng(SEED)


class Ext:
    def __init__(self, beta, dL, dR, atoms):
        self.b, self.dL, self.dR, self.atoms = beta, dL, dR, atoms

    def W(self, t):
        b = self.b
        w = self.dL * (1 - t ** (1 - b)) / (1 - b) + self.dR * ((1 - t) ** (1 - b) - 1) / (1 - b)
        for (e, tau) in self.atoms:
            d = t - tau
            w = w + e * np.sign(d) * np.abs(d) ** (-b)
        return w

    def w(self, t):  # = -W'(t) > 0 ; +inf-like at a wall with Lebesgue density (only used in Hessians)
        b = self.b
        t = np.clip(t, 1e-14, 1 - 1e-14)
        v = self.dL * t ** (-b) + self.dR * (1 - t) ** (-b)
        for (e, tau) in self.atoms:
            v = v + e * b * np.abs(t - tau) ** (-1 - b)
        return v

    def intW(self, s):
        b = self.b
        v = self.dL * (s - s ** (2 - b) / (2 - b)) / (1 - b)
        v = v + self.dR * ((1 - (1 - s) ** (2 - b)) / (2 - b) - s) / (1 - b)
        for (e, tau) in self.atoms:
            V = lambda z: -np.abs(z) ** (1 - b) / (1 - b)
            v = v - e * (V(s - tau) - V(-tau))
        return v


def energy(q, c, ext, cf):
    b = ext.b
    D = np.abs(q[:, None] - q[None, :])
    np.fill_diagonal(D, 1.0)
    P = -(D ** (1 - b)) / (1 - b)
    np.fill_diagonal(P, 0.0)
    return 0.5 * c @ P @ c + np.sum(c * (cf * q - ext.intW(q)))


def grad_hess(q, c, ext, cf):
    b = ext.b
    d = q[:, None] - q[None, :]
    A = np.abs(d)
    np.fill_diagonal(A, 1.0)
    K = np.sign(d) * A ** (-b)
    np.fill_diagonal(K, 0.0)
    F = K @ c + ext.W(q)
    g = -c * (F - cf)
    S = b * A ** (-1 - b)
    np.fill_diagonal(S, 0.0)
    H = -(c[:, None] * c[None, :]) * S
    np.fill_diagonal(H, c * (S @ c + ext.w(q)))
    return g, H


def minimize(c, ext, cf, y0, M, off, lo_idx, up_idx, up_val, tol=1e-13):
    """Minimize E(M y + off) subject to y[lo_idx] >= 0, y[up_idx] <= up_val, strict order. Active-set Newton."""
    n = len(y0)
    y = y0.astype(float).copy()
    q = M @ y + off
    assert np.all(np.diff(q) > 0) and q[0] >= 0 and q[-1] <= 1
    E = energy(q, c, ext, cf)
    active = set()
    for it in range(1000):
        g, H = grad_hess(q, c, ext, cf)
        gy, Hy = M.T @ g, M.T @ H @ M
        free = [j for j in range(n) if j not in active]
        scale = max(1.0, np.max(np.abs(g)) if it == 0 else scale0)
        if it == 0:
            scale0 = scale
        if np.max(np.abs(gy[free])) < tol * scale or (it > 60 and np.max(np.abs(gy[free])) < 1e-10 * scale):
            rel = None
            for j in active:
                if j == lo_idx and gy[j] < -tol * scale:
                    rel = j
                if j == up_idx and gy[j] > tol * scale:
                    rel = j
            if rel is None:
                return q, np.max(np.abs(gy[free])), sorted(active), gy
            active.discard(rel)
            continue
        d = np.zeros(n)
        d[free] = -np.linalg.solve(Hy[np.ix_(free, free)], gy[free])
        alpha, hit = 1.0, None
        if lo_idx not in active and d[lo_idx] < 0 and -y[lo_idx] / d[lo_idx] < alpha:
            alpha, hit = -y[lo_idx] / d[lo_idx], lo_idx
        if up_idx not in active and d[up_idx] > 0 and (up_val - y[up_idx]) / d[up_idx] < alpha:
            alpha, hit = (up_val - y[up_idx]) / d[up_idx], up_idx
        s = alpha
        while True:
            yn = y + s * d
            if hit is not None and s == alpha:
                yn[hit] = 0.0 if hit == lo_idx else up_val
            qn = M @ yn + off
            if np.all(np.diff(qn) > 0) and qn[0] >= 0 and qn[-1] <= 1:
                En = energy(qn, c, ext, cf)
                if En <= E + 1e-8 * s * (gy @ d) + 1e-15 * abs(E):
                    break
            s *= 0.5
            if s < 1e-18:
                g, H = grad_hess(q, c, ext, cf)
                gy = M.T @ g
                return q, np.max(np.abs(gy[free])), sorted(active), gy
        if hit is not None and s == alpha:
            active.add(hit)
        y, q, E = yn, qn, En
    raise RuntimeError("no convergence")


def polish(c, ext, cf, q, M, off, active, n):
    y = np.linalg.lstsq(M, q - off, rcond=None)[0]
    for _ in range(8):
        g, H = grad_hess(q, c, ext, cf)
        gy, Hy = M.T @ g, M.T @ H @ M
        free = [j for j in range(n) if j not in active]
        d = np.zeros(n)
        d[free] = -np.linalg.solve(Hy[np.ix_(free, free)], gy[free])
        yn = y + d
        qn = M @ yn + off
        if not (np.all(np.diff(qn) > 0) and qn[0] >= 0 and qn[-1] <= 1):
            break
        gn, _ = grad_hess(qn, c, ext, cf)
        if np.max(np.abs((M.T @ gn)[free])) >= np.max(np.abs(gy[free])):
            break
        y, q = yn, qn
    g, H = grad_hess(q, c, ext, cf)
    gy = M.T @ g
    free = [j for j in range(n) if j not in active]
    return q, np.max(np.abs(gy[free])) / max(1.0, np.max(np.abs(g)))


def solve_full(c, ext, cf):
    N = len(c)
    M, off = np.eye(N), np.zeros(N)
    y0 = np.linspace(0.05, 0.95, N)
    q, res, act, gy = minimize(c, ext, cf, y0, M, off, 0, N - 1, 1.0)
    q, res = polish(c, ext, cf, q, M, off, act, N)
    return q, res, act, gy


def solve_slice(c, ext, cf, r, t, qstart):
    """Minimize over A_t (0-based pair r, r+1). qstart: a feasible configuration with gap t."""
    N = len(c)
    M = np.zeros((N, N - 1))
    for j in range(N - 1):
        M[j if j <= r else j + 1, j] = 1.0
    M[r + 1, r] = 1.0
    off = np.zeros(N)
    off[r + 1] = t
    y0 = np.delete(qstart, r + 1)
    up_idx, up_val = (N - 2, 1.0) if r + 1 < N - 1 else (r, 1.0 - t)
    q, res, act, gy = minimize(c, ext, cf, y0, M, off, 0, up_idx, up_val)
    q, res = polish(c, ext, cf, q, M, off, act, N - 1)
    return q, res, act, gy


def squeeze(q, r, t):
    """Feasible start with pair gap t from a configuration q (strictly ordered, in [0,1])."""
    N = len(q)
    qq = q.copy()
    mid = 0.5 * (q[r] + q[r + 1])
    x = mid - t / 2
    x = min(max(x, 0.0 if r == 0 else 1e-12), 1.0 - t)
    qq[r], qq[r + 1] = x, x + t
    if r > 0:
        lo = 0.0
        qq[:r] = lo + (q[:r] - q[0]) / max(q[r] - q[0], 1e-300) * (x - lo) * 0.999 if q[r] > q[0] else qq[:r]
        qq[:r] = np.minimum(qq[:r], x * (1 - 1e-9))
        if r > 1:
            qq[:r] = np.linspace(q[0] * (x / max(q[r], 1e-300)), x, r + 1)[:-1] if not np.all(np.diff(qq[:r + 1]) > 0) else qq[:r]
    if r + 1 < N - 1:
        hi = 1.0
        qq[r + 2:] = x + t + (q[r + 2:] - q[r + 1]) / max(q[-1] - q[r + 1], 1e-300) * (hi - x - t) if q[-1] > q[r + 1] else qq[r + 2:]
        if not np.all(np.diff(qq[r + 1:]) > 0):
            qq[r + 2:] = np.linspace(x + t, x + t + (1 - x - t) * 0.999, N - r - 1)[1:]
    if not (np.all(np.diff(qq) > 0) and qq[0] >= 0 and qq[-1] <= 1):
        base = np.linspace(0.0, 1.0 - t, N - 1)
        qq = np.concatenate([base[:r + 1], base[r:] + t])
        qq[r + 1:] = base[r:] + t
    return qq


def trial(beta):
    N = int(rng.integers(4, 26))
    c = 10.0 ** rng.uniform(-1.5, 1.5, N)
    c = c / c.sum()
    dL, dR = rng.uniform(0, 2, 2)
    if rng.random() < 0.3:
        dL = 0.0
    elif rng.random() < 0.3:
        dR = 0.0
    atoms = []
    for _ in range(rng.integers(0, 3)):
        dist = 10.0 ** rng.uniform(-2, 0)
        atoms.append((10.0 ** rng.uniform(-2, 0), -dist if rng.random() < 0.5 else 1 + dist))
    if dL == 0 and dR == 0 and not atoms:
        dL = 1.0
    ext = Ext(beta, dL, dR, atoms)
    cf = rng.normal(0, 4.0)
    r = int(rng.integers(0, N - 1))
    if CRIT:
        r = int(rng.integers(0, min(3, N - 2)))
        lo, hi = -60.0, 60.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            qm_, _, _, _ = solve_full(c, ext, mid)
            if qm_[0] == 0.0:
                hi = mid
            else:
                lo = mid
        cf = hi * (1 + rng.uniform(-0.03, 0.03)) if abs(hi) > 1e-9 else rng.uniform(-0.05, 0.05)
    q2, res2, act2, _ = solve_full(c, ext, cf)
    gam = q2[r + 1] - q2[r]
    ts = gam * np.concatenate([np.linspace(1, 0.02, 50), np.geomspace(0.02, 1e-7, 15)[1:]])
    path, acts, ress = [q2], [(q2[0] == 0.0, q2[-1] >= 1.0 - 1e-15)], [res2]
    qprev = q2
    for t in ts[1:]:
        q_, r_, a_, _ = solve_slice(c, ext, cf, r, t, squeeze(qprev, r, t))
        path.append(q_)
        acts.append((q_[0] == 0.0, q_[-1] >= 1.0 - 1e-15))
        ress.append(r_)
        qprev = q_
    path = np.array(path)
    gaps = np.diff(path, axis=1)
    other = [s for s in range(N - 1) if s not in (r - 1, r, r + 1)]
    worst = np.inf
    for s in other:
        worst = min(worst, np.min(np.diff(gaps[:, s])) / gaps[0, s])
    # final merged configuration via the merged partition directly
    cm = np.concatenate([c[:r], [c[r] + c[r + 1]], c[r + 2:]])
    qm, resm, actm, _ = solve_full(cm, ext, cf)
    gm = np.diff(qm)
    # map: gap s (between s,s+1) of q** with s<r-1 -> same index; s>r+1 -> s-1 in merged
    fin = np.inf
    for s in other:
        sm = s if s < r else s - 1
        fin = min(fin, (gm[sm] - gaps[0, s]) / gaps[0, s])
    # consistency of path end with merged solve
    consist = np.max(np.abs(np.delete(path[-1], r + 1) - qm))
    dq = np.max(np.abs(np.diff(path, axis=0)), axis=1) / np.abs(np.diff(ts))
    actm = (qm[0] == 0.0, qm[-1] >= 1.0 - 1e-15)
    anywall = any(a[0] or a[1] for a in acts) or actm[0] or actm[1]
    return dict(N=N, r=r, worst=worst, fin=fin, consist=consist, res=max(ress + [resm]), lip=np.max(dq[:48]),
                acts=sorted(set(acts)), actm=actm, wall=anywall, switch=len(set(acts + [actm])) > 1)


def main():
    out = []
    tot = nwall = nsw = 0
    worst_wall = fin_wall = np.inf
    worst_all = fin_all = np.inf
    maxres = maxcons = 0.0
    for beta in (0.3, 0.5, 0.8):
        for k in range(NTR):
            try:
                R = trial(beta)
            except (RuntimeError, AssertionError, np.linalg.LinAlgError) as e:
                out.append(f"beta={beta} trial {k}: solver failure {e!r}")
                continue
            tot += 1
            nwall += R["wall"]
            nsw += R["switch"]
            worst_all, fin_all = min(worst_all, R["worst"]), min(fin_all, R["fin"])
            if R["wall"]:
                worst_wall, fin_wall = min(worst_wall, R["worst"]), min(fin_wall, R["fin"])
            maxres, maxcons = max(maxres, R["res"]), max(maxcons, R["consist"])
            out.append(f"beta={beta} N={R['N']} r={R['r']} active-sets on path={R['acts']} merged={R['actm']} "
                       f"min step change of other gaps={R['worst']:.2e} final change={R['fin']:.2e} "
                       f"path-end vs merged={R['consist']:.1e} res={R['res']:.1e} |dq/dt|max={R['lip']:.2e}")
    out.append(f"SEED={SEED} trials={tot} with wall contact={nwall} with active-set switches along the path={nsw}")
    out.append(f"min relative change of other gaps: all={fin_all:.3e}, wall cases={fin_wall:.3e}; "
               f"min relative step change along paths: all={worst_all:.3e}, wall cases={worst_wall:.3e}")
    out.append(f"max KKT residual={maxres:.1e}; max |path end - merged minimizer|={maxcons:.1e}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
