# Curated by Paata Ivanisvili
"""Restriction of the long rays by spherical isoperimetry (idea of Section 26.9 of the text, own version).
Balanced position, t=rho_K, z=c/h_K, <z>=1, <(z-1)^2><=V a/n^2, p/a<=u.  Then c<=c_+=exp((u-1)Q/n) (P for Q if u>1), and a direction at distance
d<pi/2 from E_r={t>=r} has z<=c_+/(r cos d).  Hence int (1-c_+/(r cos d))_+^2 dsigma <= V a/n^2, and Levy's inequality gives sigma(E_r)<C(beta).
Because log C is concave, the same bound multiplied by a/P holds for every a<=P.  Layer integration bounds mu(t>=r)/a.
All sums have positive terms and are taken in double precision with a relative allowance GF; cap measures come from ball arithmetic."""
from hi_ind import *
import hi_ind
from scipy.optimize import linprog
GF = 1 + 1e-9
STEP = 400            # angles k/STEP


class Caps:
    def __init__(s, n):
        s.n = n
        K = int(3.1415 * STEP)
        a, b = Q(Fraction(n - 1, 2)), Q(HF)
        s.lo, s.hi = np.zeros(K + 1), np.zeros(K + 1)
        for k in range(1, K + 1):
            x = Q(Fraction(k, STEP))
            v = (x.sin() ** 2).beta_lower(a, b, regularized=True) / 2
            if k * 2 > 3.1415926 * STEP:
                v = 1 - v
            s.lo[k], s.hi[k] = lo(v) * (1 - 1e-15), up(v) * (1 + 1e-15)
        assert np.all(np.diff(s.hi) >= 0)
        rs = [1 + Fraction(i, 400) for i in range(0, 161)] + [Fraction(14, 10) + Fraction(i, 100) for i in range(1, 91)]
        s.r = np.array([float(x) for x in rs]); assert rs[-1] == TMAX
        s.lr = np.array([up(Q(x).log()) for x in rs])
        s.ang = np.arange(K + 1) / STEP

    def sigma(s, cp, V):
        """upper bounds of sigma(t>=r) on the grid"""
        out = np.ones(len(s.r)); best = 1.0; prev = None
        for i, r in enumerate(s.r):
            if r > cp:
                m = int(np.arccos(cp / r) * STEP) + 1
                cs = np.cos(s.ang[:m + 1]) * (1 - 1e-15)
                psi = np.maximum(1 - cp / (r * np.maximum(cs, 1e-9)) * (1 + 4e-15), 0) ** 2 * (1 - 1e-14)
                d = np.append(psi[:-1] - psi[1:], psi[-1]); d = np.maximum(d, 0)
                top = len(s.lo) - 1 - len(d)
                ok = lambda k: float(np.dot(d, s.lo[k:k + len(d)])) / GF > V          # then sigma(E_r)<C(k/STEP)
                a = b = None
                if prev is not None and prev <= top and ok(prev):          # search downwards from the last successful angle
                    b = prev; st = 1
                    while b > 1:
                        a = max(b - st, 1)
                        if not ok(a):
                            break
                        b = a; st *= 2
                    if b == 1:
                        a = 1
                elif ok(top):
                    a, b = 1, top
                    if ok(a):
                        b = a
                if b is not None:
                    while b - a > 1:
                        q = (a + b) // 2
                        if ok(q):
                            b = q
                        else:
                            a = q
                    prev = b; best = min(best, s.hi[b])
            out[i] = best
        return out

    def radial(s, D, rm, rp, hp, L, V0, u):
        """dict with bounds: M_i/a, ds=E phi(t)(t-1)^2, Vt=E t(t^2-1)^2, J(eta)/a"""
        n = s.n; Qa, Pa = Fraction(rm) * n, Fraction(rp) * n
        uu = Q(u) if not isinstance(u, arb) else u
        cp = up(((uu - 1) * Q(rm)).exp()) if uu < 1 else up((amax(uu - 1, ZERO_) * Q(rp)).exp())
        cp *= 1 + 1e-14
        V = up(Q(V0) * Q(Pa) / n ** 2) if not isinstance(V0, arb) else up(V0 * Q(Pa) / n ** 2)
        sig = s.sigma(cp, V * GF)
        lL = lo(L.log()) * n                       # log f <= (n-1) log t - lL
        F = np.exp((n - 1) * s.lr - lL) * (1 + 1e-12)          # upper bound of f at t=r_i
        M = np.zeros(len(F)); acc = 0.0
        for i in range(len(F) - 1, -1, -1):
            if i < len(F) - 1:
                acc += sig[i] * (F[i + 1] - F[i])
            M[i] = (F[i] * sig[i] + acc) * GF
        Ma = np.minimum(M / float(Pa) * GF, (GF / float(Qa)) if Qa > 0 else np.inf)
        if not Qa > 0:
            Ma[sig >= 1.0] = np.inf            # the scaling with a/P is proved only where the cap bound is nontrivial
        M = np.minimum(M, 1.0)
        n1 = n - 1
        # lower tail: mu(t<=l) <= l^{n-1}/L^n
        ls = 1 - np.arange(0, 101) * .0025; ml = np.minimum(np.exp(n1 * np.log(ls) - lL) * (1 + 1e-12), 1.0); m0 = ml[-1]
        phi_ = lambda t: (t + 2) / 2 + 3 / (4 * t + 2)
        r = s.r

        def E(Fn, low):
            """E_mu F for F>=0, F(1)=0, F increasing on [1,T], decreasing on [.75,1]; low = sup of F below .75;
            the part below 1 is also bounded with the balance E(t-t^3)_+=E(t^3-t)_+"""
            v = Fn(r)
            upp = (v[1] * M[0] + np.dot(np.diff(v)[1:], M[1:-1])) * GF
            g = r ** 3 - r
            bal = (g[1] * M[0] + np.dot(np.diff(g)[1:], M[1:-1])) * GF
            w = Fn(ls)
            tail_from = lambda i: np.dot(np.diff(w)[i:], ml[i:-1]) + (w[i] * ml[i] if i > 0 else 0)      # E F 1_{t<=l_i}
            low_ = [tail_from(0)]
            rat = np.maximum.accumulate(np.append(0, w[1:] / (ls[1:] - ls[1:] ** 3)))       # sup of F/(t-t^3) on [l_i,1): increasing in 1-t (checked on the grid cells below)
            for i in range(1, len(ls)):
                low_.append(rat[i] * RATIO * bal + tail_from(i))
            return (upp + min(low_)) * GF + low * m0
        ds = E(lambda t: phi_(t) * (t - 1) ** 2, 2.6)
        Vt = E(lambda t: t * (t * t - 1) ** 2, 0.29)
        # J(eta)/a
        J = []
        ff = np.exp(np.arange(-60, 400) * .05)            # grid for f in (0,e^20)
        ph = lambda f: f * np.log(f) - f + 1
        for eta in [Fraction(x) for x in ("3", "10", "30", "100", "300", "1000", "3000", "10000", "30000", "100000", "1000000", "10000000", "100000000")]:
            et = float(eta)
            G = (1 - 1 / F) ** 2 / (1 + et / F) * (F > 1)
            G = np.maximum.accumulate(G)
            tail = np.zeros(len(F))
            acc = 0.0
            for i in range(len(F) - 2, -1, -1):
                if not np.isfinite(Ma[i]):
                    tail[:i + 1] = np.inf; break
                tail[i] = G[i + 1] * Ma[i] + acc                # part t>=r_i
                acc += (G[i + 1] - G[i]) * Ma[i]
            # C*(F0)=sup_{f<=F0} (f-1)^2/((f+eta) phi(f)); (f-1)^2/phi increasing in f
            q = np.where(np.abs(ff - 1) > 1e-3, (ff - 1) ** 2 / np.where(np.abs(ff - 1) > 1e-3, ph(ff), 1), 2.002)
            cs = np.maximum.accumulate(np.append(1.2 / et, q[1:] / (ff[:-1] + et))) * (1 + 1e-6)          # cs[i]: sup on (0, ff[i]]
            best = np.inf
            for i in range(len(F) - 1):
                k = int(np.searchsorted(ff, F[i]))
                if k >= len(ff):
                    break
                best = min(best, cs[k] * float(hp) + tail[i])
            if Qa > 0:
                # all mass: G is increasing for f>=1; for f<1 (1-f)^2/(f+eta)<=phi*2/eta
                best = min(best, (G[1] / float(Qa) + acc_all(G, Ma)) + 2.0 / et * float(hp))
            J.append((Q(eta), Q(Fraction(best * GF))))
        return dict(ds=Q(Fraction(ds)), Vt=Q(Fraction(Vt)), J=J, M=M, Ma=Ma, F=F, cp=cp, sig=sig)


class RadLP:
    """sup of E_mu F(t) over all laws of t with: total mass 1, E(t^3-t)=0, E t(t^2-1)^2<=Vt, E phi(t)(t-1)^2<=ds, mu(t<=l)<=l^{n-1}/L^n,
    mu(t>=r_i)<=M_i.  Discretized in cells; the solver proposes multipliers, the bound is recomputed from them (weak duality)."""
    def __init__(s, n, L, Vt, ds, rg=None, M=None):
        s.n = n; lL = lo(L.log()) * n
        nodes = [0.0] + [round(.70 + .005 * i, 4) for i in range(0, 141)] + [round(1.42 + .02 * i, 4) for i in range(0, 45)]
        s.l, s.h = np.array(nodes[:-1]), np.array(nodes[1:]); assert abs(nodes[-1] - 2.3) < 1e-9
        s.h[-1] = float(TMAX)
        l, h = s.l, s.h
        s.f_h = lambda t: np.exp((n - 1) * np.log(np.maximum(t, 1e-300)) - lL)          # t^{n-1}/L^n
        far = lambda F: np.where(l >= 1, F(l), np.where(h <= 1, F(h), 0.0))      # lower bound of F on a cell, F>=0 minimal at 1 and monotone on both sides
        g1 = far(lambda t: t * (t * t - 1) ** 2); g1[0] = 0.0
        g2 = far(lambda t: ((t + 2) / 2 + 3 / (4 * t + 2)) * (t - 1) ** 2)
        s.g3l, s.g3h = l ** 3 - l, h ** 3 - h; s.g3l[0], s.g3h[0] = -.3850, 0.0        # range of t^3-t on a cell
        A, b = [g1, g2], [up(Vt) * (1 + 1e-12), up(ds) * (1 + 1e-12)]
        for i in range(0, len(h)):
            v = s.f_h(h[i]) * GF
            if v < 1:
                A.append((np.arange(len(h)) <= i) * 1.0); b.append(v)
        if M is not None:
            for r, m in zip(rg, M):
                if m < 1:
                    A.append((l >= r - 1e-15) * 1.0); b.append(m * GF)
        s.A, s.b = np.array(A), np.array(b)

    def sup(s, F):
        """F: array of upper bounds on the cells"""
        F = np.asarray(F, float); sc = max(np.abs(F).max(), 1e-300)
        use = s.b > 1e-13
        bad = (s.A[~use].sum(axis=0) > 0) if (~use).any() else np.zeros(len(F), bool)      # cells of total mass < 1e-13 are paid separately
        k = np.where(~bad)[0]
        A = np.vstack([s.A[use][:, k] / s.b[use][:, None], -s.g3h[k], s.g3l[k]])
        b = np.append(np.ones(use.sum()), [0.0, 0.0])
        for meth in ("highs-ds", "highs-ipm"):
            r = linprog(-F[k] / sc, A_ub=A, b_ub=b, A_eq=np.ones((1, len(k))), b_eq=[1.0], bounds=(0, None), method=meth)
            if r.status == 0:
                break
        if r.status != 0:
            return float(np.max(F)) * GF
        y = np.maximum(-r.ineqlin.marginals, 0) * sc
        m = len(y) - 2
        # E F <= sum y_c b_c + max_cell (F - sum y_c g_c - (y3p-y3m) (t^3-t))
        lin3 = np.minimum(-y[m] * s.g3l - 0 * s.g3h, 0) * 0
        d = y[m + 1] - y[m]                       # multiplier of (t^3-t): F - d (t^3-t)
        low3 = np.minimum(d * s.g3l, d * s.g3h)
        rest = F[k] - (y[:m] / s.b[use]) @ s.A[use][:, k] - low3[k]
        val = y[:m].sum() + max(rest.max(), -1e300)
        val += float(np.maximum(F[bad], 0).sum()) * 1e-13 * 10 if bad.any() else 0.0
        return val + 1e-9 * sc + abs(val) * 1e-9


class NodeLP:
    """as RadLP, but a law on the cell [l,h] is replaced by its two end masses; F<=chord+err with err>=w^2/8 sup|F''|.  First order exact, so it is
    used for the means of the weights.  F is given by (values at l, values at h, err); on the first cell (0,.70] by its upper bound."""
    def __init__(s, R):
        s.R = R; n = R.n; l, h = R.l, R.h; w = h - l; s.w2 = w * w / 8 * (1 + 1e-9)
        ph = lambda t: ((t + 2) / 2 + 3 / (4 * t + 2)) * (t - 1) ** 2
        g1 = lambda t: t * (t * t - 1) ** 2
        g3 = lambda t: t ** 3 - t
        e1 = s.w2 * (20 * h ** 3 + 12 * h); e2 = s.w2 * 10; s.e3 = s.w2 * 6 * h
        def vert(f, e, first):
            a, b = f(l) - e, f(h) - e; a[0] = b[0] = first
            return np.concatenate([a, b])
        rows = [vert(g1, e1, 0.0), vert(ph, e2, 0.0)]; b = [R.b[0], R.b[1]]
        for r, v in zip(R.A[2:], R.b[2:]):
            rows.append(np.concatenate([r, r])); b.append(v)
        s.A, s.b = np.array(rows), np.array(b)
        a3, b3 = g3(l), g3(h)
        s.gl = np.concatenate([a3 - s.e3, b3 - s.e3]); s.gh = np.concatenate([a3 + s.e3, b3 + s.e3])
        m = len(l); s.gl[0] = s.gl[m] = -.3850; s.gh[0] = s.gh[m] = 0.0

    def sup(s, Fl, Fh, err, first):
        F = np.concatenate([Fl + err, Fh + err]); m = len(Fl); F[0] = F[m] = first
        sc = max(np.abs(F).max(), 1e-300)
        use = s.b > 1e-13
        bad = (s.A[~use].sum(axis=0) > 0) if (~use).any() else np.zeros(len(F), bool)
        k = np.where(~bad)[0]
        A = np.vstack([s.A[use][:, k] / s.b[use][:, None], -s.gh[k], s.gl[k]]); b = np.append(np.ones(use.sum()), [0.0, 0.0])
        for meth in ("highs-ds", "highs-ipm"):
            r = linprog(-F[k] / sc, A_ub=A, b_ub=b, A_eq=np.ones((1, len(k))), b_eq=[1.0], bounds=(0, None), method=meth)
            if r.status == 0:
                break
        if r.status != 0:
            return float(np.max(F)) * (1 + 1e-9)
        y = np.maximum(-r.ineqlin.marginals, 0) * sc; q = len(y) - 2
        d = y[q + 1] - y[q]
        low3 = np.minimum(d * s.gl, d * s.gh)                      # lower bound of d*(t^3-t) at the vertices (chord error included)
        rest = F[k] - (y[:q] / s.b[use]) @ s.A[use][:, k] - low3[k]
        val = y[:q].sum() + rest.max() + (float(np.maximum(F[bad], 0).sum()) * 1e-13 if bad.any() else 0.0)
        return val + 1e-10 * sc + abs(val) * 1e-10


def U_nodes(n, kap, j, l, h, w2):
    """values of U_j at the ends of the cells and w^2/8 sup|U_j''|; first cell: bound of U_j on (0,.70]"""
    c = kap / (n + 2)
    U = lambda t: np.exp((j + 1) * np.log(np.maximum(t, 1e-300)) - (n + j) * np.log1p(c * (t - 1)))
    lt = np.maximum(l, .5)
    d1 = np.maximum(np.abs((j + 1) / lt - (n + j) * c / (1 + c * (lt - 1))), np.abs((j + 1) / h - (n + j) * c / (1 + c * (h - 1))))      # |(log U)'|, decreasing function
    d2 = (j + 1) / lt ** 2 + (n + j) * c * c / (1 + c * (lt - 1)) ** 2
    _, hi = U_range(n, kap, j, l, h)
    return U(l), U(h), w2 * hi * (d1 * d1 + d2) * (1 + 1e-9), float(hi[0])


def lin_nodes(parts):
    """sum of coefficient*(Fl,Fh,err,first sup, first inf): parts=[(c,(Fl,Fh,err,sup0,inf0))]"""
    Fl = sum(c * p[0] for c, p in parts); Fh = sum(c * p[1] for c, p in parts); e = sum(abs(c) * p[2] for c, p in parts)
    return Fl, Fh, e, sum(max(c * p[3], c * p[4]) for c, p in parts)


def U_range(n, kap, j, l, h):
    """range of U_j(t)=t^{j+1}(1+c(t-1))^{-n-j}, c=kap/(n+2), on cells: unimodal with peak (j+1)(1-c)/((n-1)c)"""
    c = kap / (n + 2)
    U = lambda t: np.exp((j + 1) * np.log(np.maximum(t, 1e-300)) - (n + j) * np.log1p(c * (t - 1)))
    pk = (j + 1) * (1 - c) / ((n - 1) * c)
    a, b = U(l), U(h)
    hi = np.maximum(a, b); hi = np.where((l <= pk) & (h >= pk), U(np.array([pk]))[0], hi)
    return np.minimum(a, b) * (1 - 1e-12), hi * (1 + 1e-12)


def t4_data(R, L):
    """data for the bound of |T_4| by the fourth cumulant of the auxiliary gauge laws"""
    n = R.n; out = []
    lL = lo(L.log()) * n
    for kap in (3.0, 3.3):
        lo0, _ = U_range(n, kap, 0, R.l, R.h); U0 = -R.sup(-lo0)
        lo2, hi2 = U_range(n, kap, 2, R.l, R.h); lo4, hi4 = U_range(n, kap, 4, R.l, R.h)
        q2 = R.sup(np.maximum((1 - lo2) ** 2, (1 - hi2) ** 2)); w2 = float(hi2.max())
        d4 = np.maximum((1 - lo4) ** 2, (1 - hi4) ** 2)
        J4 = []
        for eta in (0.0, 30.0, 300.0):
            w = 1 + eta * np.exp(-(n - 1) * np.log(R.h) + lL) * (1 - 1e-12)
            J4.append((Q(Fraction(eta)), Q(Fraction(R.sup(d4 / w)))))
        out.append((Q(Fraction(w2)), Q(Fraction(q2)), Q(Fraction(U0)), J4))
    return out


def monotone_sup(R, F):
    """sup E F for F>=0 minimal at 1, monotone on both sides"""
    return R.sup(np.maximum(F(R.l), F(R.h)))


def acc_all(G, Ma):
    return float(np.dot(np.diff(G)[1:], Ma[1:-1]))


ZERO_ = arb(0)
RATIO = 1.02          # allowance for the sup of F/(t-t^3) between grid points


def check_ratio():
    """F/(t-t^3) for F=phi(t)(t-1)^2 and F=t(t^2-1)^2 is decreasing on [.75,1): these are (1-t)phi/(t(1+t)) (phi'/phi<1/11 there) and 1-t^2"""
    for f in (lambda t: (1 - t) * phi(t) / (t * (1 + t)), lambda t: 1 - t * t):
        for i in range(100):
            a, b = 1 - Fraction(i + 1, 400), 1 - Fraction(i, 400)
            assert f(Q(a)) > f(Q(b)), i
    return True
