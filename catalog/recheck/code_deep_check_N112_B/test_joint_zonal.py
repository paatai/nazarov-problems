# Curated by Paata Ivanisvili
"""End-to-end test of the matrix inequalities of joint.py and joint2.py (floating point).
For smooth convex bodies of revolution K in R^n in the balanced position (E_mu XX^T=Id, tr C_K=n) every variable of the semidefinite program is computed
from its definition: T_i=alpha_i STF(e^i); contractions by exact polynomial algebra, <D^k H_i,D^k H_j>=(Lap/2)^k(H_i H_j) for harmonic H; Fisher
informations as entropy differences along the heat flow of f.  (1) the program's expression of D_ijk is compared with the direct integral; (2) every matrix inequality that does not
contain the support variables, theta or the tail is evaluated at the true values; its least eigenvalue must be >=0."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import sys
import hi_ind
hi_ind.REPAIR = True
from joint2 import *
import caps
import run_caps as RC
from math import lgamma, log, exp, pi, sqrt


# ---- polynomials in s=x.e and r2=|x|^2 : dict (p,q)->Fraction
def half_lap(P, n):
    R = {}
    for (p, q), c in P.items():
        if p >= 2:
            R[p - 2, q] = R.get((p - 2, q), 0) + c * p * (p - 1) / 2
        if q >= 1:
            R[p, q - 1] = R.get((p, q - 1), 0) + c * (4 * p * q + 4 * q * (q - 1) + 2 * n * q) / 2
    return {k: v for k, v in R.items() if v}


def harm(i, n):
    c = Fraction(1); H = {(i, 0): c}
    for l in range(i // 2):
        c = -c * (i - 2 * l) * (i - 2 * l - 1) / (2 * (l + 1) * (n + 2 * i - 2 * l - 4)); H[i - 2 * l - 2, l + 1] = c
    return H


def mul(P, Q_):
    R = {}
    for (a, b), c in P.items():
        for (p, q), d in Q_.items():
            R[a + p, b + q] = R.get((a + p, b + q), 0) + c * d
    return R


def ev(P, s, n):
    d = {}
    for (p, q), c in P.items():
        d[p] = d.get(p, 0) + c * n ** q
    return sum(float(c) * s ** p for p, c in d.items())


class Body:
    def __init__(b, n, g):
        """g(y,al): gauge of (y,1), y=x_1/|x'|, al = width parameter"""
        b.n = n; x, w = np.polynomial.legendre.leggauss(2400)
        s = (x + 1) / 2 * sqrt(n); b.s = s; lw = np.log(w) + (n - 3) / 2 * np.log1p(-s * s / n)
        lw -= np.log(np.exp(lw - lw.max()).sum()) + lw.max()                       # sigma-probability of the nodes (s=sqrt n cos phi >0)
        y = s / np.sqrt(n - s * s); lsin = np.log1p(-s * s / n) / 2

        def mean2(al):
            l = -(n - 1) * (np.log(g(y, al)) + lsin) + lw; q = np.exp(l - l.max()); return (q * s * s).sum() / q.sum()
        lo_, hi_ = 1e-4, 50.0
        for _ in range(200):
            m = sqrt(lo_ * hi_)
            if mean2(m) < 1:
                lo_ = m
            else:
                hi_ = m
        lt = -(np.log(g(y, hi_)) + lsin)
        LM = lambda k, extra=0: (lambda l: np.log(np.exp(l - l.max()).sum()) + l.max())(k * lt + lw + extra)
        lt = lt - (LM(n + 2) - LM(n)) / 2
        b.t = np.exp(lt); b.sig = np.exp(lw); lA = LM(n); lI = LM(n - 1); lf = (n - 1) * lt - lI
        b.f = np.exp(lf); b.mu = np.exp(lf + lw)
        Sp = float((np.exp((n + 2) * lt + lw - lA) * s * s).sum()); Sq = (n - Sp) / (n - 1)
        b.delta = -(log(Sp) + (n - 1) * log(Sq)) / 2; b.a = -lA - b.delta; b.H = float((b.mu * lf).sum()); b.b = exp(lI - lA)
        # orthonormal polynomials and heat flow
        JM = 260; c = s / sqrt(n); lam = (n - 2) / 2
        aj = lambda j: .5 * sqrt(j * (j + 2 * lam - 1) / ((j + lam) * (j + lam - 1))) if j > 0 else 0.0
        p, d = [np.ones_like(c)], [np.zeros_like(c)]
        for j in range(JM):
            p.append((c * p[j] - (aj(j) * p[j - 1] if j else 0)) / aj(j + 1)); d.append((c * d[j] + p[j] - (aj(j) * d[j - 1] if j else 0)) / aj(j + 1))
        b.p, b.d = np.array(p[::2]), np.array(d[::2]); b.fh = b.p @ b.mu; b.deg = np.arange(0, JM + 1, 2)
        b.sin2 = 1 - c * c

    def ent(b, x):
        """entropy of the heat flow at x=exp(-2ns); between two times it drops by half the integral of the Fisher information dx/(n x)"""
        if x == 1:
            return b.H
        f = (b.fh * x ** (b.deg * (b.deg + b.n - 2) / (2 * b.n))) @ b.p; k = f > 1e-13
        assert abs(float(b.sig @ f) - 1) < 1e-9 and float((b.sig * np.abs(f))[~k].sum()) < 1e-9
        return float((b.sig * f)[k] @ np.log(f[k]))


def true_values(b, J, P, dat, x4u):
    n, a = b.n, b.a; h_ = P.h; ebar = h_["ebar"]
    H = {i: harm(i, n) for i in range(0, 26, 2)}; Z2 = {i: float(sum(H[i].values())) for i in H}; s = b.s
    E = lambda q: float((b.mu * q).sum())
    al = {i: E(ev(H[i], s, n)) / Z2[i] for i in H if i}
    e = {i: al[i] ** 2 * Z2[i] / a for i in al}
    cache = {}

    def dd(i, j, k):
        """polynomial <Z_i[x^{i-k}],Z_j[x^{j-k}]>"""
        if i > j:
            i, j = j, i
        if (i, j, k) not in cache:
            R = mul(H[i], H[j]) if k == 0 else None
            if k:
                R = half_lap({q: c * Fraction(factorial(i) * factorial(j), factorial(i - k + 1) * factorial(j - k + 1)) for q, c in dd(i, j, k - 1).items()}, n)
                R = {q: c * Fraction(factorial(i - k) * factorial(j - k), factorial(i) * factorial(j)) for q, c in R.items()}
            cache[i, j, k] = R
        return cache[i, j, k]
    val = {}
    D = lambda i, j, k: al[i] * al[j] * E(ev(dd(i, j, k), s, n)) / a
    lab = [("A", 4), ("A", 6), ("B", 6), ("A", 8), ("B", 8), ("A", 10), ("B", 10), ("A", 12), ("B", 12)]

    def mat(x):
        """(parallel, perpendicular) eigenvalue of the zonal matrix"""
        t1, i = x
        q = dd(i, i, i - 1) if t1 == "A" else dd(i - 2, i, i - 2)
        c = al[i] ** 2 if t1 == "A" else al[i] * al[i - 2] * (i - 1) * n / (n + 2 * i - 4)
        u, v = float(q.get((2, 0), 0)) * c, float(q.get((0, 1), 0)) * c
        return u + v, v
    mt = {x: mat(x) for x in lab}
    # check of the linear projections against the direct mean of T_i[X^{i-1}]X^T
    for i in I_:
        tr = al[i] * E(ev(H[i], s, n)); ds = {(p - 1, q): c * p for (p, q), c in H[i].items() if p}; dr = {(p, q - 1): c * q for (p, q), c in H[i].items() if q}
        par = al[i] / i * E(ev(ds, s, n) * s + 2 * ev(dr, s, n) * s * s); per = (tr - par) / (n - 1)
        u = np.array(mt[("A", i)]) + (np.array(mt[("B", i)]) if ("B", i) in mt else 0)
        assert abs(u[0] - par) < 1e-7 * (abs(par) + 1e-9) + 1e-9 and abs(u[1] - per) < 1e-7 * (abs(par) + 1e-9) + 1e-9, (i, u, par, per)
    mm = {4: rq(dat['m4']), 6: rq(dat['m6'])}; A = h_["A"]; M = h_["M"]; Pa = h_["Pa"]
    for name, v in P.names.items():
        if name[0] == "E":
            val[v] = e[name[1]] / float(ebar[name[1]])
        elif name[0] == "t" and name != "t0" and name != "theta":
            i, j, m = name[1:]; k = (i + j - m) // 2
            tau = al[i] * al[j] * al[m] * Z2[m] * float(dd(i, j, k).get((m, 0), 0)) / a
            val[v] = tau / float(h_["tau"](i, j, m)[1])
        elif name[0] == "O":
            x, y = name[1], name[2]; q = (mt[x][0] * mt[y][0] + (n - 1) * mt[x][1] * mt[y][1]) / a
            val[v] = q / float(h_["Om"][(x, y)][1].mid())
        elif name[0] == "M":
            k, i, j = name[1:]; r = 1.0
            for q in (i, j):
                u = q - k; c = al[q] * al[u] * float(dd(u, q, u).get((k, 0), 0)); mb = min(mm.get(u, M.get(u, A[u])), A[u]); r *= c / sqrt(float(mb) * float(ebar[q]))
            val[v] = r * Z2[k] / a
        elif name[0] == "F":
            val[v] = (b.ent(float(CELLS[name[1] + 1])) - b.ent(float(CELLS[name[1]]))) / a
        elif name[0] == "Q":
            val[v] = a * e[name[1]] * e[name[2]] / float(Pa * ebar[name[1]] * ebar[name[2]])
        elif name[0] == "x4":
            kap = (3.0, 3.3)[name[1]]; c = kap / (n + 2); U4 = b.t ** 5 * (1 + c * (b.t - 1)) ** (-n - 4)
            val[v] = al[4] * E(U4 * ev(H[4], s, n)) / a / float(x4u[name[1]])
    return val, D, e, al, Z2


def test(n, kind, g, eps=27):
    b = Body(n, g); J = JDim(n); r, h = b.a / n, b.H / b.a
    cell = (Fraction(r * .9999), Fraction(r * 1.0001), Fraction(h * .9999), min(Fraction(1), Fraction(h * 1.0001)))
    dat = {}; bound(J.D, *cell, data=dat); rads = [None]
    # radial data from the true distribution of t (as caps.py would give them, but without isoperimetry)
    C = caps.Caps(n); M = np.array([b.mu[b.t >= x].sum() * 1.0001 for x in C.r])
    e = dat['e']; R = caps.RadLP(n, dat['L'], e['Vt'], e['ds'], C.r, M); lL = lo(dat['L'].log()) * n
    JJ = []
    for eta in (3, 100, 10 ** 4, 10 ** 6):
        JJ.append((Q(eta), Q(Fraction(float((b.mu * (1 - 1 / b.f) ** 2 / (1 + eta / b.f)).sum()) / b.a * 1.0001))))
    rads.append(dict(J=JJ, T4=caps.t4_data(R, dat['L']), ds=e['ds'], Vt=e['Vt']))
    P, obj, dat = build(J, *cell, eps, dat=dat); dat['rad'] = rads[1]
    P.h["x4u"] = {}; extend(J, P, dat, *cell)
    val, D, en, al, Z2 = true_values(b, J, P, dat, P.h["x4u"])
    # (1) D_ijk: program against direct integral
    worst = 0
    for k, Gk in P.h["G"].items():
        for (i, j), ex in Gk.items():
            v = sum(float(c.mid()) * val[q] for q, c in ex.items()); d = D(i, j, k); sc = sqrt(D(i, i, k) * D(j, j, k)) + 1e-300; worst = max(worst, abs(v - d) / sc)
    # (2) all matrix inequalities
    skip = {P.names[q] for q in ("w14", "t0", "s0", "theta")}; cnt = ns = 0; low = 9.0; lows = []
    for M_ in P.lmi:
        vs = {q for ex in M_.values() for q in ex if q >= 0}
        if vs & skip:
            ns += 1; continue
        m = max(k[1] for k in M_) + 1; W = np.zeros((m, m))
        for (i, j), ex in M_.items():
            W[i, j] = W[j, i] = sum(float(c.mid()) * (val[q] if q >= 0 else 1.0) for q, c in ex.items())
        ev_ = np.linalg.eigvalsh(W)[0]; tr = np.trace(W); cnt += 1; lows.append(ev_ / max(tr, 1e-300)); low = min(low, ev_)
        assert ev_ >= -1e-9 * max(1.0, tr), (kind, n, sorted([q for q in P.names if P.names[q] in vs], key=str)[:6], ev_, tr)
    # (3) bounds of the variables
    over = max(abs(v) / P.bnd[q] for q, v in val.items()); assert over <= 1 + 1e-9, over
    print("n=%d %-22s a=%.4f H/a=%.3f T4=%.3f e_4..e_12=%s | D_ijk: rel. error %.1e | %d inequalities hold (%d with support variables skipped), least eigenvalue %.1e, sum F=%.4f<=H/a"
          % (n, kind, b.a, h, al[4] * sqrt(Z2[4]), [float("%.2g" % en[i]) for i in I_], worst, cnt, ns, low, sum(val[P.names[("F", c)]] for c in range(4))), flush=True)
    assert worst < 1e-6


if __name__ == "__main__":
    pn = lambda p: (lambda y, al: (1 + (y / al) ** p) ** (1.0 / p))
    cone = lambda q: (lambda y, al: 1 - q + np.sqrt((y / al) ** 2 + q * q))
    for n in (104, 120):
        test(n, "power 4", pn(4)); test(n, "power 12 (~cylinder)", pn(12)); test(n, "smooth double cone", cone(.6 / n)); test(n, "smoother double cone", cone(3.0 / n))
    print("all tests passed")
