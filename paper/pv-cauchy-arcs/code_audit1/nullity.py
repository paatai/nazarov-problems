# Curated by Paata Ivanisvili
# Test of Theorem 1.3 (paper audit 1, Section 3.1 of the report): dim V(E) for E = p^{-1}(I_1 u ... u I_m).
# V(E) = {Q : deg Q < k, (i/pi) Q tau/rho_+ real on E}.  The k complex functions z^j tau i/rho_+ |rho|^{1/2} are
# orthonormalized (QR); then dim V(E) is the number of singular values 0 of the real matrix (Im q_j, Re q_j).
# The preimages are traced by continuation in t = p(z); no critical value of p lies in the intervals.
import numpy as np

def arcs(p, I, n=80):
    """components of p^{-1}(I_i) with their tangents 1/p' (up to a positive factor)"""
    out = []; x = (1 - np.cos(np.linspace(0, np.pi, n))) / 2; dp = np.polyder(p)
    for a, b in I:
        t = a + (b - a) * x; P = [np.roots(np.polysub(p, [t[0]]))]
        for s in t[1:]:
            new = list(np.roots(np.polysub(p, [s]))); o = []
            for c in P[-1]:
                o.append(new.pop(int(np.argmin(np.abs(np.array(new) - c)))))
            P.append(np.array(o))
        P = np.array(P)
        out += [(P[:, j], 1 / np.polyval(dp, P[:, j])) for j in range(P.shape[1])]
    return out

def singular_values(B):
    k = len(B); ends = np.array([e for w, _ in B for e in (w[0], w[-1])]); rows = []
    for w, tau in B:
        z = w[2:-2]; t = tau[2:-2] / np.abs(tau[2:-2])
        rho = np.sqrt(np.prod(z[:, None] - ends[None, :], axis=1) + 0j)
        for i in range(1, len(rho)):                       # one continuous branch on the arc (its sign does not matter)
            if abs(rho[i] - rho[i - 1]) > abs(rho[i] + rho[i - 1]): rho[i] = -rho[i]
        rows.append((1j * t / rho * np.abs(rho)**.5)[:, None] * z[:, None]**np.arange(k))
    q, _ = np.linalg.qr(np.vstack(rows))
    return k, np.linalg.svd(np.hstack([q.imag, q.real]), compute_uv=False)

def show(name, B, expected):
    k, s = singular_values(B); d = int((s < 1e-11).sum())
    print(f"{name:48s} arcs {k}  dim V(E) = {d} (expected {expected});  singular values around the gap:", ' '.join('%.1e' % x for x in s[-d - 1:]))

show('z^2, intervals (-2,-1), (1,2)', arcs([1, 0, 0], [(-2, -1), (1, 2)]), 2)
show('z^3, intervals (-2,-1), (1,2), (3,4)', arcs([1, 0, 0, 0], [(-2, -1), (1, 2), (3, 4)]), 3)
show('z^3-3z+1, intervals (4,5), (7,9)', arcs([1, 0, -3, 1], [(4, 5), (7, 9)]), 2)
show('z^3+z, intervals (-1,1), (2,3)', arcs([1, 0, 1, 0], [(-1, 1), (2, 3)]), 2)
show('z^4+0.3z, intervals (1,2), (3,5)', arcs([1, 0, 0, .3, 0], [(1, 2), (3, 5)]), 2)
show('z^4+0.3z, intervals (-3,-0.2), (0.2,5)', arcs([1, 0, 0, .3, 0], [(-3, -.2), (.2, 5)]), 2)
show('z^2, intervals (1,2), (3,4): the example in 1.3', arcs([1, 0, 0], [(1, 2), (3, 4)]), 4)
B = arcs([1, 0, 0], [(-2, -1), (1, 2)]); z, tau = B[0]; c = z.mean()
B[0] = (c + np.exp(.1j) * (z - c), tau * np.exp(.1j))
show('first set, one segment turned by the angle 0.1', B, 0)
