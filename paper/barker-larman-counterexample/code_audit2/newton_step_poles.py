"""
Audit 2, part 6 (for the optional section on real-analytic bodies): one Newton step with two arcs of poles.

For varphi and sigma=+-: w^s = local stable curve of (0,0), w^u = unstable curve of (varpi,0) under F_{sigma,varphi}, both followed to
the middle of the loop.  The splitting is E_sigma(x) = (w^s-w^u)(y(x)) y'(x), a function of period 1 (up to quadratic errors), where
y(x) is the stable curve.  We look for V_1 = 2 Re sum_q omega_q K(.,c_q) with poles c_q on the two arcs of the section (heights h_+ and
h_- = h_+ + d), densities D_tau(s) = chi(s-s_tau) sum_{j<=J} g_j^tau e^{2 pi i j s}, such that sum_n V_1(y_sigma(x+n)) = int E_sigma for BOTH signs.
Then varphi is replaced by varphi_0+V_1' and the splittings are computed again from the exact nonlinear maps.
"""
import mpmath as mp
from geometry_and_curves import Par
from one_correction import chi

mp.mp.dps = 34


class Sys:
    def __init__(s, N, p, delta):
        s.P = Par(N, p, delta, K=8); s.poles = []

    def V1(s, u, d=0):
        N = s.P.N; k = mp.mpf(N) / 2; S, Cc = mp.sin(k * u), mp.cos(k * u); t = mp.mpf(0)
        for om, c, s4 in s.poles:
            a = k * (u - c)
            if d == 0: t += (om * k * mp.cot(a) / s4).real
            else: t += (om * k * k * (4 * Cc * mp.cot(a) - S / mp.sin(a) ** 2) / s4).real
        return 2 * t * (S ** 4 if d == 0 else S ** 3)

    def phi(s, y): return s.P.phi0(y) + (s.V1(y, 1) if s.poles else 0)

    def stable(s, sg, x, nmax=None):
        """orbit on the stable curve: position at real time x (x=0: e^{-kappa x}=(4/N)); returns y(x), y(x-1)"""
        P = s.P; n = int(mp.ceil(60 / P.kap)); z = mp.exp(-P.kap * (x + n)) * 4 / P.N
        y1, y = P.lam * z, z
        for _ in range(n + 1): y1, y, yo = y, y - P.gam(sg, P.Gam(sg, y1 - y) - s.phi(y)), y1
        return y1, y                                                   # y(x), y(x-1)

    def unstable(s, sg, ytarget):
        """w^u at ytarget: Gamma(y-y_-) on the unstable curve of (varpi,0); variable v = varpi-y, varphi(varpi-v) = varphi(-v)"""
        P = s.P; n = int(mp.ceil(60 / P.kap)); vt = P.per - ytarget

        def end(t):
            v = mp.exp(P.kap * (t - n)) * 4 / P.N; vm = P.lam * v
            for _ in range(n): vm, v = v, v - P.gam(sg, P.Gam(sg, vm - v) + s.phi(-v))
            return v, vm
        t0, t1 = mp.mpf('0.0'), mp.mpf('0.1'); f0, f1 = end(t0)[0] - vt, end(t1)[0] - vt
        for _ in range(12):
            t0, f0, t1 = t1, f1, t1 - f1 * (t1 - t0) / (f1 - f0)
            v, vm = end(t1); f1 = v - vt
            if abs(f1) < mp.mpf(10) ** -27 or f1 == f0: break
        return P.Gam(sg, vm - v)

    def splitting(s, sg, M):
        P = s.P; out = []
        for m in range(M):
            x = mp.mpf(m) / M; y, yb = s.stable(sg, x)
            h = mp.mpf(10) ** -9; dy = (s.stable(sg, x + h)[0] - s.stable(sg, x - h)[0]) / (2 * h)
            out.append((P.Gam(sg, y - yb) - s.unstable(sg, y)) * dy)
        return out


def run(N, p, delta, hp, J=3, M=10, Q=10):
    A = Sys(N, p, delta); P = A.P; d = P.d; b0 = 8 * P.tb / (3 * N); hp = mp.mpf(hp); hm = hp + b0 * hp * d / 2
    E0 = {sg: A.splitting(sg, M) for sg in (1, -1)}
    # orbits y_sigma(x_m+n), all n, on the stable curve (it runs from varpi to 0 up to the tiny splitting)
    X = int(12 / P.kap)
    orb = {}
    for sg in (1, -1):
        orb[sg] = []
        for m in range(M):
            y1, y = A.stable(sg, mp.mpf(m) / M + X); L = [y1]
            for _ in range(2 * X): L.append(y); y1, y = y, y - P.gam(sg, P.Gam(sg, y1 - y) - A.phi(y))
            orb[sg].append(L)

    def loop(sg, xi):                                                  # complex time, normalization y(0)=varpi/2 is not needed
        y1, y = A.stable(sg, xi); return y1
    # arcs: middle of the loop +, and delta*Re(xi)=1 on the loop -
    mid = {sg: mp.findroot(lambda x: loop(sg, x) - P.per / 2, 0) for sg in (1, -1)}
    basis = []
    for tau, h, s0 in ((1, hp, mp.mpf(0)), (-1, hm, 1 / d)):
        nodes = [mp.mpf('-0.68') + mp.mpf('1.36') * (q + mp.mpf(1) / 2) / Q for q in range(Q)]
        dat = []
        for q in nodes:
            xi = mid[tau] + s0 + q - 1j * h; c = loop(tau, xi); e = mp.mpf(10) ** -9
            dc = (loop(tau, xi + e) - loop(tau, xi - e)) / (2 * e); dat.append((q, c, dc))
        for j in range(1, J + 1):
            for un in (1, 1j):
                basis.append([(un * chi(q + mp.mpf(1) / 2) * mp.expjpi(2 * j * (mid[tau] + s0 + q)) * dc * mp.mpf('1.36') / Q,
                               c, mp.sin(mp.mpf(N) * c / 2) ** 4) for q, c, dc in dat])
    rows = []
    B = Sys(N, p, delta)
    for b in basis:
        B.poles = b; col = []
        for sg in (1, -1):
            F = [mp.fsum(B.V1(y) for y in L) for L in orb[sg]]; mean = mp.fsum(F) / M; col += [f - mean for f in F]
        rows.append(col)
    rhs = []
    for sg in (1, -1):                                                 # S = int E dx, mean zero
        Ek = [mp.fsum(E0[sg][m] * mp.expjpi(-2 * k * mp.mpf(m) / M) for m in range(M)) / M for k in range(M)]
        rhs += [mp.fsum(2 * (Ek[k] / (2j * mp.pi * k) * mp.expjpi(2 * k * mp.mpf(m) / M)).real for k in range(1, M // 2)) for m in range(M)]
    n = len(basis); sc = [mp.sqrt(mp.fsum(v * v for v in r)) for r in rows]
    G = mp.matrix(n, n); v = mp.matrix(n, 1)
    for i in range(n):
        for k in range(n): G[i, k] = mp.fsum(a * b for a, b in zip(rows[i], rows[k])) / sc[i] / sc[k]
        v[i] = mp.fsum(a * b for a, b in zip(rows[i], rhs)) / sc[i]
    g = mp.lu_solve(G, v)
    A.poles = [(g[i] / sc[i] * om, c, s4) for i in range(n) for om, c, s4 in basis[i]]
    size = max(abs(A.V1(P.per * k / 40, 1)) for k in range(1, 40))
    # merge equal poles
    D = {}
    for om, c, s4 in A.poles:
        key = mp.nstr(c, 25); D[key] = (D[key][0] + om, c, s4) if key in D else (om, c, s4)
    A.poles = list(D.values())
    E1 = {sg: A.splitting(sg, M) for sg in (1, -1)}
    mx = lambda L: mp.nstr(max(abs(e) for e in L), 3)
    print(f"N={N:2d} p={p} delta={delta} h_+={mp.nstr(hp, 3)} h_-={mp.nstr(hm, 4)}: max|E_+|, max|E_-| before {mx(E0[1])} {mx(E0[-1])}, "
          f"after one step {mx(E1[1])} {mx(E1[-1])};  sup|V_1'| on R {mp.nstr(size, 3)}; min|Im pole| {mp.nstr(min(abs(mp.im(c)) for _, c, _ in A.poles), 3)}", flush=True)


if __name__ == "__main__":
    print(__doc__)
    run(4, 1, '0.3', '0.5')
    run(6, 1, '0.3', '0.5')
    run(8, 3, '0.3', '0.5')
