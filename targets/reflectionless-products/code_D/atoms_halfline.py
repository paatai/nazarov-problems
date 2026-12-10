"""Configurations {p_0 < ... < p_{n-1}} u [1, inf) (Theorem G, all bounded components degenerate), section 5.3.
Shifted coordinates u = x - 1: atoms at y_j = p_j - 1 < 0, half-line (0, inf).
  omega_y = delta_y + P(u, y) du on (0, inf),  P(u, y) = c (u/|y|)^sigma / (u + |y|),  c = sin(pi sigma)/pi.
  Q(r) = c int_0^inf (u + r)^-beta u^sigma (1 + u)^-1 du,   A = Q(1),
  psi(r) = k(1 - r) - Q(r) (r != 1),  psi(1) = -A;   Psi_y(t) = |y|^-beta psi(t/y);   Psi_inf(t) = K |t|^(1-sigma),
  K = int_0^inf [u^-beta - (1+u)^-beta] u^sigma du.
Reflectionless iff sum_j w_j Psi_{y_j}(y_i) + b Psi_inf(y_i) = 0 for all i, with w_j, b > 0.
Two atoms (p_0 = 0, p_1 = p): exists iff F(1/(1-p)) > 0, F(r) = A r^(1-sigma) + psi(r).
"""
import sys
import mpmath as mp

mp.mp.dps = 20


class Model:
    def __init__(self, beta):
        self.beta = mp.mpf(beta)
        self.s = self.beta / 2
        self.c = mp.sin(mp.pi * self.s) / mp.pi
        self.A = self.Q(1)
        s = self.s
        self.K = mp.quad(lambda u: (u ** (-self.beta) - (1 + u) ** (-self.beta)) * u ** s, [0, 1]) + \
            mp.quad(lambda v: self._Kt(v), [0, 1])
        self.A_closed = self.c * mp.beta(1 + s, s)
        self.K_closed = mp.gamma(1 + s) * mp.gamma(s) / ((1 - s) * mp.gamma(2 * s))

    def _Kt(self, v):
        # tail of K with u = v^(-1/sigma)
        s, b = self.s, self.beta
        u = v ** (-1 / s)
        d = -u ** (-b) * mp.expm1(-b * mp.log1p(1 / u))
        return d * u ** s * u / (s * v)

    def Q(self, r):
        s, b, c = self.s, self.beta, self.c
        f = lambda u: (u + r) ** (-b) * u ** s / (1 + u)
        I0 = mp.quad(f, [0, 1])
        # u = v^(-1/sigma) on [1, inf): du = (1/sigma) v^(-1/sigma - 1) dv
        I1 = mp.quad(lambda v: f(v ** (-1 / s)) * v ** (-1 / s - 1) / s, [0, 1])
        return c * (I0 + I1)

    def k(self, t):
        return mp.sign(t) * abs(t) ** (-self.beta) if t != 0 else mp.mpf(0)

    def psi(self, r):
        if r == 1:
            return -self.A
        return self.k(1 - r) - self.Q(r)

    def Psi(self, y, t):
        return abs(y) ** (-self.beta) * self.psi(t / y)

    def Psi_inf(self, t):
        return self.K * abs(t) ** (1 - self.s)

    def F(self, r):
        return self.A * r ** (1 - self.s) + self.psi(r)

    def matrix(self, ps):
        ys = [mp.mpf(p) - 1 for p in ps]
        n = len(ys)
        M = mp.matrix(n, n + 1)
        for i in range(n):
            for j in range(n):
                M[i, j] = self.Psi(ys[j], ys[i]) if i != j else -self.A * abs(ys[i]) ** (-self.beta)
            M[i, n] = self.Psi_inf(ys[i])
        return M

    def solve(self, ps):
        """weights (w_0..w_{n-1}, b) with b = 1"""
        M = self.matrix(ps)
        n = M.rows
        Mw = M[:, :n]
        rhs = -M[:, n]
        w = mp.lu_solve(Mw, rhs)
        return [w[i] for i in range(n)] + [mp.mpf(1)]

    def density(self, ps, wts, x):
        u = x - 1
        tot = wts[-1] * u ** self.s
        for p, w in zip(ps, wts[:-1]):
            a = 1 - mp.mpf(p)
            tot += w * self.c * (u / a) ** self.s / (u + a)
        return tot

    def field_diff(self, ps, wts, t):
        """W(t) - W(1) by direct quadrature of the definition"""
        b = self.beta
        tot = mp.mpf(0)
        for p, w in zip(ps, wts[:-1]):
            tot += w * (self.k(t - mp.mpf(p)) - self.k(1 - mp.mpf(p)))
        t = mp.mpf(t)
        tb = max(t, mp.mpf(1)) + 1

        def kdiff(x):
            if x > tb:
                # (x-1)^-beta - (x-t)^-beta without cancellation
                return -(x - 1) ** (-b) * mp.expm1(-b * mp.log1p((1 - t) / (x - 1)))
            return self.k(t - x) - self.k(1 - x)

        g = lambda x: kdiff(x) * self.density(ps, wts, x)
        s = self.s

        def left(a, bb, al):
            # int_a^bb g, g ~ (x-a)^(-al): x = a + w^(1/(1-al))
            e = 1 / (1 - al)
            return mp.quad(lambda w: g(a + w ** e) * e * w ** (e - 1), [0, (bb - a) ** (1 / e)])

        def right(a, bb, al):
            e = 1 / (1 - al)
            return mp.quad(lambda w: g(bb - w ** e) * e * w ** (e - 1), [0, (bb - a) ** (1 / e)])

        t = mp.mpf(t)
        if t <= 1:
            T = mp.mpf(3)
            I = left(mp.mpf(1), mp.mpf(2), s) + mp.quad(g, [2, T])
        else:
            T = t + 2
            I = left(mp.mpf(1), (1 + t) / 2, s) + right((1 + t) / 2, t, self.beta) + left(t, t + 1, self.beta) + mp.quad(g, [t + 1, T])
        # tail [T, inf): integrand ~ x^(-1-sigma); x = T v^(-1/sigma)
        I += mp.quad(lambda v: g(T * v ** (-1 / s)) * T * v ** (-1 / s - 1) / s, [0, 1])
        return tot + I


if __name__ == "__main__":
    betas = [float(x) for x in sys.argv[1:]] or [0.3, 0.5, 0.8]
    for beta in betas:
        m = Model(beta)
        print(f"beta={beta}: A={mp.nstr(m.A, 12)} (closed {mp.nstr(m.A_closed, 12)}), K={mp.nstr(m.K, 12)} "
              f"(closed {mp.nstr(m.K_closed, 12)}), A/(c K)={mp.nstr(m.A / (m.c * m.K), 12)} vs C_*={mp.nstr((2 - m.beta) / (2 * m.beta), 12)}")
        print("  psi on (0,1) and (1,inf): " + ", ".join(f"psi({r})={mp.nstr(m.psi(mp.mpf(r)), 6)}"
                                                        for r in ['0.01', '0.3', '0.7', '0.99', '1.01', '2', '10', '1000']))
        rstar = mp.findroot(m.F, (mp.mpf('1.05'), mp.mpf(50)), solver='anderson')
        pstar = 1 - 1 / rstar
        print(f"  r_*={mp.nstr(rstar, 12)}, p_*={mp.nstr(pstar, 12)}; F(r_*/1.01)={mp.nstr(m.F(rstar / 1.01), 4)}, F(1.01 r_*)={mp.nstr(m.F(rstar * 1.01), 4)}")
        # two-atom example and direct field check
        p = pstar + (1 - pstar) / 2
        ps = [0, p]
        wts = m.solve(ps)
        print(f"  two atoms p={mp.nstr(p, 8)}: (w0, wp, b) = {[mp.nstr(x, 8) for x in wts]}")
        for t in [0, p, mp.mpf('1.3'), mp.mpf(2), mp.mpf(5)]:
            print(f"    W({mp.nstr(t, 6)}) - W(1) = {mp.nstr(m.field_diff(ps, wts, t), 6)}")
        # below the threshold: a negative weight
        p2 = pstar / 2
        print(f"  two atoms p={mp.nstr(p2, 8)} < p_*: weights {[mp.nstr(x, 6) for x in m.solve([0, p2])]}")
        # three and four atoms
        for ps in ([0, '0.7', '0.95'], [0, '0.8', '0.97', '0.995'], [0, '0.5', '0.9']):
            wts = m.solve(ps)
            ok = all(x > 0 for x in wts)
            print(f"  atoms {ps}: weights {[mp.nstr(x, 6) for x in wts]} all positive: {ok}")
            if ok and len(ps) == 3:
                for t in [mp.mpf(q) for q in ps] + [mp.mpf('1.5'), mp.mpf(3)]:
                    print(f"    W({mp.nstr(t, 6)}) - W(1) = {mp.nstr(m.field_diff([mp.mpf(q) for q in ps], wts, t), 6)}")
        sys.stdout.flush()
