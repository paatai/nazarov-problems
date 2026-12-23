# Curated by Paata Ivanisvili
"""Independent implementation (hostile audit A) of the construction in constructor_A.md, Section 3.

Written from the definitions only.  All quantities are Taylor series in x at a centre t0 (t = t0 + x),
with coefficients in ball arithmetic (python-flint, arb_series), so that identities between functions
can be checked together with all derivatives up to a given order, with rigorous error balls.

The step function h is the one of Lemma A of the report: h = int_{-oo}^x g / int g,
g(x) = exp(-x^{-a} - (1-x)^{-a}) on (0,1), a = 1/(s'-1).
"""
from flint import arb, arb_series, acb, ctx, fmpq
import math
import numpy as np


class Block:
    pass


class Model:
    def __init__(self, gamma=fmpq(1, 4), s=fmpq(2), k0=None, nblocks=4, dmin=8, order=12, prec=400, last_off=False, custom=None):
        """custom: optional function k -> (d_k, T_k) with T_{k+1} in [T_k/q, T_k] and c mu_k T_k >= 64 d_k (Theorem 7 of the second file)"""
        ctx.prec = prec
        ctx.cap = order + 1
        self.order = order
        self.gamma, self.s = arb(gamma), arb(s)
        self.c = self.gamma / 2
        self.alpha = 2 / (1 + self.s)
        self.sp = (1 + self.s) / 2
        self.a = 1 / (self.sp - 1)
        self.q = 1 + self.c / 8
        if k0 is None:
            k0 = max(1, math.ceil(math.log(dmin) / (float(self.alpha) * math.log(float(self.q)))))
        self.k0 = k0
        self.last_off = last_off
        self.ks = list(range(k0, k0 + nblocks))
        self.B = {}
        for k in range(k0 - 1, k0 + nblocks + 1):
            b = Block()
            b.mu = self.q ** k
            if custom is None:
                b.d = int((b.mu ** self.alpha).ceil().unique_fmpz())
                b.L = 64 * b.d
                b.T = b.L / (self.c * b.mu)
            else:
                b.d, b.T = custom(k)
                b.L = self.c * b.mu * b.T
                assert b.L >= 64 * b.d
            self.B[k] = b
        for k in range(k0 - 1, k0 + nblocks):
            t1, t2 = self.B[k].T, self.B[k + 1].T
            self.B[k].theta = t1.min(t2) / 8
        self.B[k0].tau = arb(0)
        self.B[k0 - 1].sigma = -arb(3) / 8 * self.B[k0].T
        for k in range(k0, k0 + nblocks):
            self.B[k].sigma = self.B[k].tau + arb(3) / 8 * self.B[k].T
            self.B[k + 1].tau = self.B[k].tau + arb(3) / 8 * (self.B[k].T + self.B[k + 1].T)
        # logarithms of the amplitudes a_k (kept as logarithms: they are astronomically large)
        self.B[k0].loga = arb(0)
        for k in range(k0, k0 + nblocks):
            sg = self.B[k].sigma
            self.B[k + 1].loga = self.B[k].loga + self.logell(k, sg) - self.logell(k + 1, sg)
        self._I1 = self._Ig(arb(1))

    # ---- the step function -------------------------------------------------------------------
    def _g(self, z):
        return (-(z ** (-self.a)) - ((1 - z) ** (-self.a))).exp()

    def _Ig(self, x):
        """int_0^x g, x in (0,1], by the midpoint rule and interpolation (non rigorous; only the VALUE h(x0) uses it,
        and every identity that is tested holds for an arbitrary value of h(x0) as long as h' = g/I)."""
        x = min(float(x), 1.0)
        n = 4000
        if not hasattr(self, "_tab"):
            a = float(self.a)
            y = (np.arange(n) + 0.5) / n
            g = np.exp(-np.minimum(700, y ** (-a)) - np.minimum(700, (1 - y) ** (-a)))
            self._tab = np.concatenate([[0.0], np.cumsum(g) / n])
        pos = x * n
        i = min(int(pos), n - 1)
        return arb(float(self._tab[i] + (pos - i) * (self._tab[i + 1] - self._tab[i])))

    def h(self, S):
        """series of h(S), S an arb_series"""
        x0 = S[0]
        if x0 <= 0:
            return arb_series([0])
        if x0 >= 1:
            return arb_series([1])
        if not (x0 > 0 and x0 < 1):
            raise ValueError("centre too close to a switching end point")
        val = self._Ig(x0) / self._I1
        g = self._gser(S)
        dh = g * S.derivative() / self._I1           # length one shorter
        return arb_series([val]) + dh.integral()

    def _pow(self, S):
        return (-self.a * S.log()).exp()

    def _gser(self, S):
        return (-(self._pow(S)) - self._pow(1 - S)).exp()

    def dh(self, S):
        """series of h'(S) (not of the derivative of the composition)"""
        x0 = S[0]
        if x0 <= 0 or x0 >= 1:
            return arb_series([0])
        return self._gser(S) / self._I1

    # ---- the blocks --------------------------------------------------------------------------
    def T(self, t0):
        return arb_series([t0, 1])

    def logell(self, k, t):
        b = self.B[k]
        y = self.c * b.mu * (t - b.tau)
        return -b.mu * (t - b.tau) - y * y / (2 * b.L)

    def Q(self, k, t):
        """Q_i = F^{(i)}/F, i = 0..d, from F' = -(s/L) F differentiated i times: Q_{i+1} = -(s Q_i + i Q_{i-1})/L"""
        b = self.B[k]
        sg = self.c * b.mu * (t - b.tau)
        out = [arb_series([1])]
        out.append(-sg / b.L)
        for i in range(1, b.d):
            out.append(-(sg * out[i] + i * out[i - 1]) / b.L)
        return out[: b.d + 1]

    def vhat(self, k, t):
        Q = self.Q(k, t)
        d = self.B[k].d
        return [Q[d - j] for j in range(1, d + 1)]

    # ---- cut-offs ----------------------------------------------------------------------------
    def on(self, k, t):
        if k == self.k0:
            return arb_series([1])
        b = self.B[k - 1]
        return self.h((t - b.sigma + b.theta / 2) / (b.theta / 4))

    def off(self, k, t):
        if k == self.ks[-1] and not self.last_off:
            return arb_series([1])
        b = self.B[k]
        return self.h((b.sigma + b.theta / 2 - t) / (b.theta / 4))

    def don(self, k, t):
        if k == self.k0:
            return arb_series([0])
        b = self.B[k - 1]
        return self.dh((t - b.sigma + b.theta / 2) / (b.theta / 4)) / (b.theta / 4)

    def doff(self, k, t):
        if k == self.ks[-1] and not self.last_off:
            return arb_series([0])
        b = self.B[k]
        return -self.dh((b.sigma + b.theta / 2 - t) / (b.theta / 4)) / (b.theta / 4)

    def eta(self, k, t):
        b, p = self.B[k], self.B[k - 1]
        first = self.h((t - p.sigma + p.theta) / (p.theta / 2))
        if k == self.ks[-1] and not self.last_off:
            return first
        return first * self.h((b.sigma + b.theta - t) / (b.theta / 2))

    # ---- R as a list of rank one terms (k_col, vector on block k_row): u (x) phi_{k_col, d}
    def R_terms(self, t0):
        t = self.T(t0)
        out = []
        for k in self.ks:
            b = self.B[k]
            et = self.eta(k, t)
            if not iszero(et):
                Q = self.Q(k, t)
                vec = [arb_series([0])] * b.d
                vec[0] = self.c * et * Q[b.d]
                out.append(("R0", k, k, vec))
        for k in self.ks[:-1]:
            don = self.don(k + 1, t)
            doff = self.doff(k, t)
            if iszero(don) and iszero(doff):
                continue
            D = self.D(k, t)
            if not iszero(don):
                f = don * D.exp() / self.B[k + 1].mu
                out.append(("R+", k + 1, k, [f * x for x in self.vhat(k + 1, t)]))
            if not iszero(doff):
                f = doff * (-D).exp() / self.B[k].mu
                out.append(("R-", k, k + 1, [f * x for x in self.vhat(k, t)]))
        return out

    def D(self, k, t):
        return (self.B[k + 1].loga - self.B[k].loga) + self.logell(k + 1, t) - self.logell(k, t)

    def e(self, t0, logref=None):
        """dict k -> list of series; divided by exp(logref)"""
        t = self.T(t0)
        out = {}
        for k in self.ks:
            chi = self.on(k, t) * self.off(k, t)
            if iszero(chi):
                continue
            le = self.B[k].loga + self.logell(k, t)
            if logref is not None:
                le = le - logref
            f = chi * le.exp()
            out[k] = [f * x for x in self.vhat(k, t)]
        return out

    def residual(self, t0, logref):
        """series coefficients of (Ae)' + (I - cS - R) e, block by block, and of e"""
        e = self.e(t0, logref)
        R = self.R_terms(t0)
        res = {}
        for k, v in e.items():
            b = self.B[k]
            r = []
            for j in range(b.d):
                x = v[j].derivative() / b.mu + v[j]
                if j > 0:
                    x = x - self.c * v[j - 1]
                r.append(x)
            res[k] = r
        for (_, krow, kcol, vec) in R:
            if kcol not in e:
                continue
            last = e[kcol][-1]
            if krow not in res:
                res[krow] = [arb_series([0])] * self.B[krow].d
            res[krow] = [x - y * last for x, y in zip(res[krow], vec)]
        return res, e


def iszero(S):
    return all(S[i] == 0 for i in range(len(S)))


def length(S):
    return len(S)


def l2_upper(series_list, m):
    """rigorous upper bound of the l2 norm of the m-th Taylor coefficients"""
    tot = arb(0)
    for S in series_list:
        u = S[m].abs_upper()
        tot += u * u
    return tot.abs_upper().sqrt().abs_upper()


def l2_lower(series_list, m):
    tot = arb(0)
    for S in series_list:
        u = S[m].abs_lower()
        tot += u * u
    return tot.abs_lower().sqrt().abs_lower()
