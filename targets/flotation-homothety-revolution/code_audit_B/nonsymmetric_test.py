# Curated by Paata Ivanisvili
# Test (a): a NON-symmetric solution of K_delta = lambda K (5-fold rotational symmetry), and the proof of Theorem 3 run on it.
# It shows which step fails.  Period of everything: 2 pi.
import numpy as np
from common import Body

M = 400
KS = 5.0 * np.arange(1, 9)
PHI = 2 * np.pi / 5 * np.arange(M) / M


def solve(eps, lam0=0.1486):
    """h = 1 + eps cos 5p + sum_{j>=2} c_j cos 5jp; unknowns lam, c_2, ..., c_8."""
    x = np.zeros(len(KS))
    x[0] = lam0

    def res(x):
        a = np.concatenate([[eps], x[1:]])
        B = Body(KS, a, 0 * a)
        A, *_ = B.cap(PHI, x[0] * B.h(PHI))
        return A - A.mean()
    for it in range(60):
        r = res(x)
        if np.abs(r).max() < 1e-13:
            break
        J = np.stack([(res(x + 1e-6 * e) - res(x - 1e-6 * e)) / 2e-6 for e in np.eye(len(x))], 1)
        x = x - np.linalg.lstsq(J, r, rcond=None)[0]
    a = np.concatenate([[eps], x[1:]])
    return Body(KS, a, 0 * a), x[0], np.abs(res(x)).max()


def signs(f):
    s = np.sign(f)
    return int(np.sum(s != np.roll(s, 1)))


for eps in (0.005, 0.02):
    B, lam, r = solve(eps)
    q = 2 * np.pi * np.arange(4000) / 4000
    A, *_ = B.cap(q[::10], lam * B.h(q[::10]))
    D = A.mean() / B.area()
    print(f"eps={eps}: lambda={lam:.6f}, residual {r:.1e}, D=delta/|K|={D:.6f}, min R={B.R(q).min():.4f}, cap area spread {np.ptp(A):.1e}")

    for om in (0.0, 0.07, 0.15, 0.25):
        U = np.array([[np.cos(om), -np.sin(om)], [np.sin(om), np.cos(om)]])

        def data(mu, phi):
            T = U @ np.diag([mu ** -0.5, mu ** 0.5]) @ U.T
            th = np.stack([np.cos(phi), np.sin(phi)], -1)
            tp = np.stack([-np.sin(phi), np.cos(phi)], -1)
            v = th @ T            # T^t theta
            psi = np.arctan2(v[..., 1], v[..., 0])
            X = B.X(psi) @ T.T
            return T, psi, X, np.sum(X * th, -1), np.sum(X * tp, -1)

        p = 2 * np.pi * np.arange(20000) / 20000
        cnt = lambda mu: signs(data(mu, p)[4])
        mus = 1 + np.geomspace(1e-3, 3, 400)
        c = np.array([cnt(m) for m in mus])
        last = np.max(np.nonzero(c >= 6)[0])
        lo, hi = mus[last], mus[last + 1]          # >=6 at lo, <=4 at hi
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if cnt(mid) >= 6:
                lo = mid
            else:
                hi = mid
        mu = hi
        T, psi, X, h, dh = data(mu, p)
        # degenerate critical point: smallest |h'| among points where h' has no sign change nearby
        d2 = np.gradient(dh, p)
        s = np.sign(dh)
        zeros = np.nonzero(s != np.roll(s, -1))[0]
        dist = np.min(np.abs((p[:, None] - p[zeros] + np.pi) % (2 * np.pi) - np.pi), 1)
        cand = np.where(dist > 1e-3, np.abs(dh) + 1e-3 * np.abs(d2), 1e9)
        i0 = int(np.argmin(cand))
        # ends of the chord of TK with normal theta_{phi0} at the level lam*h
        lev_scale = np.linalg.norm(np.array([np.cos(p[i0]), np.sin(p[i0])]) @ T)
        pm, pp = B.ends(np.array([psi[i0]]), lam * h[i0] / lev_scale)
        Em, Ep = (B.X(pm) @ T.T)[0], (B.X(pp) @ T.T)[0]
        al = [np.arctan2(E[1], E[0]) % (2 * np.pi) for E in (Em, Ep)]
        beta = np.unwrap(np.arctan2(X[:, 1], X[:, 0]))
        Q = np.sum(X ** 2, 1)
        dQ = np.gradient(Q, beta)
        crit = np.sort(beta[zeros] % (2 * np.pi))
        arc = [int(np.searchsorted(crit, a)) % len(crit) for a in al]
        inter = lambda a, f: np.interp(a, np.sort(beta % (2 * np.pi)), f[np.argsort(beta % (2 * np.pi))])
        print(f"   axis {om:.2f}: border mu={mu:.6f}, sign changes {cnt(lo)} -> {cnt(hi)}; phi0={p[i0]:.4f}, h'={dh[i0]:.1e}, h''={d2[i0]:.1e}; "
              f"Q(a+)-Q(a-)={inter(al[1],Q)-inter(al[0],Q):.1e}; Q'(a-)={inter(al[0],dQ):+.4f}, Q'(a+)={inter(al[1],dQ):+.4f}; "
              f"monotone arcs of a-,a+: {arc[0]},{arc[1]} of {len(crit)}")
