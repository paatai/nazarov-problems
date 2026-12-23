"""
Numerical test of Lemma L and of the iteration in Section 6 of constructor_A.md (evidence only, double precision).

Part 1.  The operator of Lemma L for the loops of varphi_0 (tau, sigma = +-, frequencies k, j <= J):
         G_k^sigma(g) = e^{2 pi k h_sigma} int V_1(y_sigma(x)) e^{-2 pi i k x} dx  must be  -2 pi i (1 + O + S) g.
         Printed: the l^1 norms of the two blocks "own loop" (minus identity) and "other loop" (+ -> -, - -> +),
         the norm of O + S, and the prediction exp(-2 pi m_1), exp(-2 pi m_2) with m_i from (4.2).
Part 2.  The Newton iteration: varphi^{j+1} = varphi^j + V_1', V_1 with poles on the two arcs, one function for both signs;
         only the frequencies k <= 4 are corrected; the arcs (on the loops of varphi_0) are lowered in each step.
         Printed: max |splitting of the connection sigma| for sigma = + and -, before and after each step.
         Finally the body: R from (3.1), chords from the geometry (root finding), for K and its rotation by varpi.
         (R is computed from the curves of orbits that tend to y = 0; the splitting measures the jump of R at u = varpi and u = 0.)
"""
import numpy as np
from scipy.optimize import brentq


class Sys:
    def __init__(s, N, p, delta):
        s.N, s.be = N, np.pi * p / N
        s.per, s.tb, s.c2, s.d = 2 * np.pi / N, np.tan(s.be), 2 * np.cos(s.be) ** 2, delta
        s.kap = 2 * np.arcsinh(delta); s.om = np.zeros(0, complex); s.c = np.zeros(0, complex)

    # Gamma_+ and its inverse, written without cancellation for small arguments
    def Gp(s, t): return 2 * np.cos(s.be) * np.sin(t / 2) / np.cos(t / 2 + s.be)
    def gp(s, q): return 2 * np.arctan(q / s.c2 / (1 + s.tb * (s.tb + q / s.c2)))
    def Gam(s, sg, t): return s.Gp(t) if sg > 0 else -s.Gp(-t)
    def gam(s, sg, q): return s.gp(q) if sg > 0 else -s.gp(-q)

    def V1(s, u, om, c, der=0):
        """sum_q om_q K(u,c_q) + conj(om_q) K(u,conj c_q), or its derivative"""
        u = np.asarray(u)[..., None]; k = s.N / 2; S, C = np.sin(k * u), np.cos(k * u); r = 0
        for o, b in ((om, c), (om.conj(), c.conj())):
            a = k * (u - b); w = o * k / np.sin(k * b) ** 4
            r = r + (w * (S ** 4 / np.tan(a) if der == 0 else k * S ** 3 * (4 * C / np.tan(a) - S / np.sin(a) ** 2))).sum(-1)
        return r if np.iscomplexobj(u) else r.real

    def phi(s, u):
        r = 4 * s.d ** 2 / s.N * np.sin(s.N * u)
        return r + s.V1(u, s.om, s.c, 1) if len(s.c) else r

    def stable(s, sg, x, back):
        """y_sigma(x), ..., y_sigma(x-back) on the stable curve of (0,0);  y ~ (4/N) e^{-kap x} for x -> oo"""
        n = int(np.ceil((22 + s.kap * np.max(-np.real(x))) / s.kap)); z = 4 / s.N * np.exp(-s.kap * (x + n))
        y1, y = z * np.exp(-s.kap), z; out = [y]
        for i in range(n + back):
            y1, y = y, y - s.gam(sg, s.Gam(sg, y1 - y) - s.phi(y)); out.append(y)
        return np.array(out[n:]), np.array(out[::-1])                     # (from x to the left), whole orbit

    def unstable(s, sg, x):
        """v = varpi - y on the unstable curve of (varpi,0), v ~ (4/N) e^{kap x} for x -> -oo; all v(x-n0), ..., v(x-1), v(x)"""
        n = int(np.ceil((22 + s.kap * np.max(np.real(x))) / s.kap)); v = 4 / s.N * np.exp(s.kap * (x - n)); vm = v * np.exp(-s.kap); out = [v]
        for i in range(n): vm, v = v, v - s.gam(sg, s.Gam(sg, vm - v) + s.phi(-v)); out.append(v)
        return np.array(out)

    def match(s, sg, x):
        """stable orbit y(x+n), n >= 0, and the unstable orbit y(x+n), n < 0, through the same y(x); splitting E = (w^s-w^u)(y(x)) y'(x)"""
        h = 1e-5; (y, ym), orb = s.stable(sg, x, 1); dy = (s.stable(sg, x + h, 0)[0][0] - s.stable(sg, x - h, 0)[0][0]) / (2 * h)
        w = s.per - y; t0 = np.log(np.tan(s.N * w / 4)) / s.kap; t1 = t0 + 0.05; f0, f1 = s.unstable(sg, t0)[-1] - w, s.unstable(sg, t1)[-1] - w
        for _ in range(9):
            st = np.where(f1 == f0, 0.0, -f1 * (t1 - t0) / np.where(f1 == f0, 1.0, f1 - f0)); t0, f0, t1 = t1, f1, t1 + np.clip(st, -.5, .5)
            V = s.unstable(sg, t1); f1 = V[-1] - w
        E = (s.Gam(sg, y - ym) - s.Gam(sg, V[-2] - V[-1])) * dy
        return np.concatenate([s.per - V[:-1], orb[1:]]), E             # orb[0] = y(x-1) is dropped


def chi(t):
    h = lambda t: np.where(t > 0, np.exp(-1 / np.where(t > 0, t, 1)), 0.0)
    S = lambda t: h(.2 + t) / (h(.2 + t) + h(.2 - t))
    return S(t + .5) - S(t - .5)


def basis(P, tau, J, Q=16):
    """pole densities on the two arcs, heights h_+ = tau/delta, h_- = h_+ + b_0 tau/2"""
    b0 = 8 * P.tb / (3 * P.N); h = {1: tau / P.d, -1: tau / P.d + b0 * tau / 2}; B = []
    t = -0.7 + 1.4 * (np.arange(Q) + .5) / Q
    mid = {sg: brentq(lambda x: P.stable(sg, np.array([x]), 0)[0][0][0] - P.per / 2, -2, 2, xtol=1e-14) for sg in (1, -1)}
    for ta, s0 in ((1, 0.0), (-1, 1 / P.d)):
        xi = s0 + t - 1j * h[ta]; e = 1e-5
        c = P.stable(ta, mid[ta] + xi, 0)[0][0]; dc = (P.stable(ta, mid[ta] + xi + e, 0)[0][0] - P.stable(ta, mid[ta] + xi - e, 0)[0][0]) / (2 * e)
        for j in range(1, J + 1): B.append((ta, j, chi(t) * np.exp(2j * np.pi * j * (s0 + t)) * dc * 1.4 / Q, c))
    return B, h, mid, b0


def moments(P, B, h, mid, J, M=16):
    """real-linear map g -> G: arrays A, Bbar with G_k^sigma = sum_j A g_j + Bbar conj(g_j)"""
    A = np.zeros((2 * J, 2 * J), complex); D = A.copy()
    for a, sg in enumerate((1, -1)):
        x = np.arange(M) / M; orb = P.match(sg, mid[sg] + x)[0]                     # all y_sigma(x+n)
        for i, (ta, j, om, c) in enumerate(B):
            F1 = P.V1(orb, om, c).sum(0); F2 = P.V1(orb, 1j * om, c).sum(0)
            for k in range(1, J + 1):
                e = np.exp(-2j * np.pi * k * x) * np.exp(2 * np.pi * k * h[sg]) / M
                g1, g2 = (F1 * e).sum(), (F2 * e).sum()
                A[a * J + k - 1, i] = (g1 - 1j * g2) / 2; D[a * J + k - 1, i] = (g1 + 1j * g2) / 2
    return A, D


def part1(N, p, delta, tau, J=3):
    P = Sys(N, p, delta); B, h, mid, b0 = basis(P, tau, J); A, D = moments(P, B, h, mid, J)
    Z = A / (-2j * np.pi) - np.eye(2 * J); W = np.abs(D) / (2 * np.pi)
    own = max((np.abs(Z[:J, :J]) + W[:J, :J]).sum(0).max(), (np.abs(Z[J:, J:]) + W[J:, J:]).sum(0).max())
    o1, o2 = (np.abs(Z[J:, :J]) + W[J:, :J]).sum(0).max(), (np.abs(Z[:J, J:]) + W[:J, J:]).sum(0).max()
    im = lambda t: 4 / N * np.imag(np.arctan(np.exp(-2 * (t - 1j * tau))))                     # Im p(t - i tau)
    m1, m2 = 2 / 3 * P.tb * im(0) - b0 * tau / 2, b0 * tau / 2 - 2 / 3 * P.tb * im(1)
    print(f"N={N:2d} p={p} delta={delta:<5} tau={tau}: own loop minus 1: {own:.3f};  + -> -: {o1:.3f} (pred. {np.exp(-2 * np.pi * m1):.3f});"
          f"  - -> +: {o2:.3f} (pred. {np.exp(-2 * np.pi * m2):.3f});  cond = {np.linalg.cond(np.block([[Z + np.eye(2 * J), D], [D.conj(), Z.conj() + np.eye(2 * J)]])):.1f}")


def part2(N, p, delta, tau, J=4, M=16, steps=4):
    P = Sys(N, p, delta); P0 = Sys(N, p, delta); line = []; mids = lambda Z: {
        sg: brentq(lambda x: Z.stable(sg, np.array([x]), 0)[0][0][0] - Z.per / 2, -2, 2, xtol=1e-14) for sg in (1, -1)}
    for it in range(steps + 1):
        B, h, _, b0 = basis(P0, tau * (1 - 0.15 * it), J); mid = mids(P); x = np.arange(M) / M     # lower arcs in each step, as in the proof
        E = {sg: P.match(sg, mid[sg] + x)[1] for sg in (1, -1)}; mx = [abs(E[sg]).max() for sg in (1, -1)]
        line.append(f"({mx[0]:.1e}, {mx[1]:.1e})")
        if it == steps or max(mx) < 3e-15: break
        A, D = moments(P, B, h, mid, J, M); rhs = np.zeros(2 * J, complex)
        for a, sg in enumerate((1, -1)):
            for k in range(1, J + 1):
                rhs[a * J + k - 1] = (E[sg] * np.exp(-2j * np.pi * k * x)).sum() / M / (2j * np.pi * k) * np.exp(2 * np.pi * k * h[sg])
        R = np.block([[(A + D).real, (D - A).imag], [(A + D).imag, (A - D).real]])
        g = np.linalg.solve(R, np.concatenate([rhs.real, rhs.imag])); g = g[:2 * J] + 1j * g[2 * J:]
        P.om = np.concatenate([P.om, sum(g[i] * B[i][2] for i in range(J)), sum(g[i] * B[i][2] for i in range(J, 2 * J))])
        P.c = np.concatenate([P.c, B[0][3], B[J][3]])                      # the poles of one arc are the same for all j
    print(f"N={N:2d} p={p} delta={delta} tau={tau}: splittings (+,-): " + " -> ".join(line))
    mid = mids(P)

    def R(u):                                                              # (3.1)
        u = u % (2 * P.per); sg, w = (-1, u) if u < P.per else (1, u - P.per)
        x = -np.log(np.tan(P.N * w / 4)) / P.kap                             # start: the pendulum
        for _ in range(7):
            a, b, c = P.stable(sg, mid[sg] + x + np.array([0, 1e-5, -1e-5]), 0)[0][0]; dx = (a - w) / ((b - c) / 2e-5); x -= dx
            if abs(dx) < 1e-11: break
        o = P.stable(sg, np.array([mid[sg] + x + 1]), 2)[0][:, 0]
        return P.tb - P.Gam(-1, o[1] - o[2]) / P.c2 if sg < 0 else P.tb + P.Gam(1, o[0] - o[1]) / P.c2

    def chord(v):
        F = lambda u: ((1 + 1j * R(u)) * np.exp(1j * (u - v))).real - 1.0
        w = 0.55 * min(P.be, np.pi / 2 - P.be); u2 = brentq(F, v - 2 * P.be - w, v - 2 * P.be + w, xtol=1e-14)
        return R(v) - ((1 + 1j * R(u2)) * np.exp(1j * (u2 - v))).imag
    vs = 0.1234 + np.arange(3) * P.per / 3; l0 = np.array([chord(v) for v in vs]); l1 = np.array([chord(v + P.per) for v in vs])
    im = np.abs(P.c.imag).min(); uu = np.linspace(0, P.per, 400)
    print(f"      body: max|l_K(v+varpi)-l_K(v)| = {abs(l1 - l0).max():.1e}; variation of l_K {np.ptp(l0):.1e}; R(varpi/2)-tan b = {R(P.per / 2) - P.tb:+.3f}, "
          f"R(3varpi/2)-tan b = {R(1.5 * P.per) - P.tb:+.3f}; min|Im pole of f| = {im:.3f}; sup|phi-phi_0| on R = {abs(P.phi(uu) - 4 * delta ** 2 / N * np.sin(N * uu)).max():.1e}")


if __name__ == "__main__":
    print(__doc__)
    # heights h = tau/delta: the k-th moment has the size e^{-2 pi k h}, which must stay above the rounding errors
    for a in ((4, 1, .1, .12), (4, 1, .05, .06), (6, 1, .1, .12), (8, 3, .1, .12), (12, 3, .1, .12)): part1(*a)
    for a in ((4, 1, .3, .2), (4, 1, .25, .16), (6, 1, .3, .2), (8, 1, .3, .2), (8, 3, .2, .13), (10, 3, .25, .16), (12, 3, .3, .2)): part2(*a)
