# Curated by Paata Ivanisvili
"""Additional constraints for the joint comparison below dimension 112 (extends joint.py)."""
from joint import *
import moments


def moments_ratio(n, j):
    """b_j(n)/b_j(90), exact"""
    b = lambda m: Fraction((m * (m + 1)) ** (j // 2)) / prod_(m + i for i in range(j))
    return b(n) / b(90)


def prod_(it):
    p = 1
    for x in it:
        p *= x
    return p


def sq_(x):
    return Fraction(float(x) ** .5 * (1 + 1e-12))


def extend(J, P, dat, rm, rp, hm, hp, normal=True, comb=((None, None),), etas=None, t4=True, k0=True, mom=True):
    n, N = J.n, J.D.N
    h_ = P.h
    E, A, ebar, Pa, Dk, OmX, nrm, F = (h_[k] for k in ("E", "A", "ebar", "Pa", "Dk", "OmX", "nrm", "F"))
    inv = h_["inv"]
    # k=0: Gram matrix of the scalars T_i[X^i], with the constant function; Q_ij = a e_i e_j/(Pa ebar_i ebar_j)
    G0 = {(i, j): Dk(i, j, 0) for i in I_ for j in I_ if i <= j}
    QQ = {}
    for i in I_:
        for j in I_:
            if i <= j:
                QQ[(i, j)] = QQ[(j, i)] = P.var(("Q", i, j), 1.0)
    P.add({(a, b): {QQ[(i, j)]: ONE} for a, i in enumerate(I_) for b, j in enumerate(I_) if a <= b})
    for i in I_:
        P.add({(0, 0): {E[i]: ONE, QQ[(i, i)]: -ONE}})
    if rm > 0:
        T = {(0, 0): {-1: Q(rp) / Q(rm)}}
        for a, i in enumerate(I_):
            T[(0, a + 1)] = {E[i]: ONE}
            for b, j in enumerate(I_):
                if a <= b:
                    T[(a + 1, b + 1)] = {QQ[(i, j)]: ONE}
        P.add(T)
    P.add({(a, b): lin((inv(i, 0) * inv(j, 0), G0[(i, j)]), (-Q(Pa * ebar[i] * ebar[j]) * inv(i, 0) * inv(j, 0), QQ[(i, j)]))
           for a, i in enumerate(I_) for b, j in enumerate(I_) if a <= b})
    for i in I_:
        P.add({(0, 0): lin((ONE, E[i]), (-1 / Q(h_["Af"][i] * ebar[i]), G0[(i, i)]))})
    # radial information: J(eta)/a >= a^-1 E_mu (1-1/f)^2/(1+eta/f);  Gram matrix of (1-1/f)/sqrt(w), sqrt(w) T_i[X^i], w=1+eta/f
    rad = dat.get('rad')
    if rad is not None:
        for eta_, J_ in (rad['J'] if etas is None else [x for x in rad['J'] if any(x[0] == Q(e) for e in etas)]):
            nm = {}
            for i in I_:
                si = J.coef(i, i, i)
                nm[i] = Fraction(float(((Q(A[i]) + eta_ * si) * Q(ebar[i])).sqrt().mid()))
            Js = Fraction(float(J_.upper()) * (1 + 1e-12))
            rj = Fraction(float(Js) ** .5)
            T = {(0, 0): {-1: Q(Js / rj ** 2)}}
            for a, i in enumerate(I_):
                T[(0, a + 1)] = {E[i]: Q(ebar[i] / (nm[i] * rj))}
                for b, j in enumerate(I_):
                    if a <= b:
                        e = lin((1 / Q(nm[i] * nm[j]), G0[(i, j)]))
                        if a == b:
                            e = lin((ONE, e), (eta_ * J.coef(i, i, i) * Q(ebar[i] / nm[i] ** 2), E[i]))
                        T[(a + 1, b + 1)] = e
            P.add(T)
        # fourth cumulant, jointly with D_440: x=a^-1 E_mu U_4(t) T_4[X^4],  x^2<=(Br^2/Q) e_4,  (x-e_4)^2<=(J/a)(D_440+eta s_4 e_4)
        if rm > 0 and t4 is not None:
            s4 = J.coef(4, 4, 4); n4 = nrm(4, 0)
            for m, (w2_, q2_, U0_, J4_) in enumerate(rad.get('T4', [])):
                Br = N * (N + 1) / ((N + 2) * (N + 3)) * (w2_ ** 2 * (Q("28.223") * N).sqrt() + 3 * Q(A[2]) * q2_) / U0_
                x = P.var(("x4", m), 1.0 + 1e-9)                    # unit: Br sqrt(ebar_4/Q)
                ux = rq(Br * (Q(ebar[4]) / (Q(rm) * n)).sqrt())
                h_.setdefault("x4u", {})[m] = ux            # unit of the variable, used by test_joint_zonal.py
                P.add({(0, 0): {-1: ONE}, (0, 1): {x: ONE}, (1, 1): {E[4]: ONE}})
                for eta_, J_ in J4_:
                    Ja = J_ / (Q(rm) * n)
                    nn = Fraction(float(((Q(A[4]) + eta_ * s4) * Q(ebar[4])).sqrt().mid()))
                    rj = Fraction(float(Ja.sqrt().mid()))
                    P.add({(0, 0): {-1: Ja / Q(rj) ** 2}, (0, 1): {x: Q(ux / (rj * nn)), E[4]: -Q(ebar[4] / (rj * nn))},
                           (1, 1): lin((1 / Q(nn) ** 2, G0[(4, 4)]), (eta_ * s4 * Q(ebar[4] / nn ** 2), E[4]))})
    # marginal moments of order 6,8,10: x_{j,i}=a^-1 E_mu U_j(t) T_i[X^i]
    md = rad.get('mom') if (rad is not None and mom) else None
    if md is not None and rm > 0 and 'fail' not in md:
        zeta = P.var("zeta", 1.0)                                      # a^-1 = zeta/Q
        P.add({(0, 0): {-1: ONE, zeta: -ONE}}); P.add({(0, 0): {zeta: ONE, -1: -Q(rm / Fraction(rp))}})
        zq = 1 / (Q(rm) * n)
        cjk = {}
        for k in (0, 4, 6, 8, 10):
            cjk[k, k] = Fraction(1)
            for j in range(k + 2, 11, 2):
                cjk[j, k] = Fraction(j * (j - 1)) / ((j - k) * (1 + Fraction(j + k - 2, n))) * (cjk[j - 2, k] if (j - 2, k) in cjk else 0)
        for j in (6, 8, 10):
            a0, a1, a2, a3, a4, g = [Q(Fraction(str(v))) for v in moments.TAB[j]]
            ids = [i for i in I_ if i <= j]
            sj = Fraction(1 + float(md["J"][j][0][1]) ** .5) * Fraction(1001, 1000)
            X = {i: (P.var(("xm", j, i), 1.0), sj * sq_(ebar[i] * h_["Af"][i] / (Fraction(rm) * n))) for i in ids}
            for eta_, Jv in md["J"][j]:
                Ja = Q(Fraction(float(Jv))) * zq; rj = Fraction(max(float(Ja.sqrt().mid()), 1e-6)); eta_ = Q(Fraction(eta_))
                nn = {i: Fraction(float(((Q(A[i]) + eta_ * J.coef(i, i, i)) * Q(ebar[i])).sqrt().mid())) for i in ids}
                T = {(0, 0): {-1: Ja / Q(rj) ** 2 + Q("1e-12")}}
                for a, i in enumerate(ids):
                    T[(0, a + 1)] = {X[i][0]: Q(X[i][1] / (rj * nn[i])), E[i]: -Q(ebar[i] / (rj * nn[i]))}
                    for b, i2 in enumerate(ids):
                        if a <= b:
                            e = lin((1 / Q(nn[i] * nn[i2]), G0[(i, i2)]))
                            if a == b:
                                e = lin((ONE, e), (eta_ * J.coef(i, i, i) * Q(ebar[i] / nn[i] ** 2), E[i]))
                            T[(a + 1, b + 1)] = e
                P.add(T)
            ratio = Q(moments_ratio(n, j)); n2 = Q(Fraction(6, n + 2))
            con = a0 + a3 * Q(Fraction(md["Dlo"])) + a4 * Q(Fraction(md["D2"])) - a1 * n2 + a2 * n2 ** 2 - g * Q(Fraction(md["e4"]))
            row = lin((ratio * con * zq - Q(cjk[j, 0]) * Q(Fraction(md["E"][j])) * zq, zeta),
                      (ratio * (a1 - 2 * a2 * n2) / N ** 2 * Q(ebar[4]), E[4]), (ratio * a2 / N ** 4, G0[(4, 4)]),
                      *[(-Q(cjk[j, i] / Fraction(n) ** (i // 2)) * Q(X[i][1]), X[i][0]) for i in ids])
            P.add({(0, 0): lin((1 / (ratio * a0 * zq), row))})
    # slice inequality for k=0 (scalars T_i[X^i], mean a e_i e_j)
    if k0:
        L = dat['L']; D = J.D
        for o in (2, 4, 7, 10, 14):
            c = L * (Q(o) / N).exp(); Am = c if c > 1 else (ONE if c < 1 else c.max(ONE))
            B = D.Brad(Am)
            if B is None:
                continue
            be = 1 - D.Ke * B / N; g = D.Ke / c ** 2
            use = [i for i in I_ if float(g) * i * i * .8 * factorial(i - 1) * 2.718281828 ** o / (n - 4) / float(A[i]) < .5]
            if not use:
                continue
            R = {}
            for a, i in enumerate(use):
                for b, j in enumerate(use):
                    if a > b:
                        continue
                    s_ = inv(i, 0) * inv(j, 0)
                    e = lin((-(be + g * i * j / N) * s_, G0[(i, j)]), (g * i * j * s_, h_["G"][1][(i, j)]), (be * s_ * Q(Pa * ebar[i] * ebar[j]), QQ[(i, j)]))
                    if a == b:
                        ee = Q("0.8") * N * factorial(i - 1) * Q(o).exp() / ((N - 1) * (N - 3) * c)
                        e = lin((ONE, e), ((g * i * i * ee + Q("0.000001")) * s_ * Q(ebar[i]), E[i]))
                    R[(a, b)] = e
            P.add(R)
    if not normal:
        return P
    nc = len(CELLS) - 1
    A2 = Q(A[2])
    for c in range(nc):
        fields = [(i, r) for i in I_ for r in (0, 1)]
        be = (lambda i: Fraction(0)) if c == 0 else (lambda i: 1 - Fraction(i, 2))
        x_ = np.linspace(float(CELLS[c]), float(CELLS[c + 1]), 9)
        size = {}
        for (i, r) in fields:
            h = i - 1; tab = J.D.tab[i]
            ix = np.minimum((x_ * MESH).astype(int), MESH - 2)
            dens = sum(tab[q, ix - 1] * float(A[q]) for q in range(h + 1)) * x_ ** (h + i * (i - 2) / n)
            p = 2 * float(be(i) + r) - 1
            size[(i, r)] = Fraction(float((np.trapezoid(x_ ** p * dens, x_) * float(ebar[i])) ** .5))
        ch = ((2 * N / (N + 2) + (A2 - 2 * N / (N + 2)) * Q(CELLS[c + 1]) ** Q(J.rho[4])) / N).sqrt()
        for al, bl in comb:
            if al is None:
                al_ = bl_ = 1 / (1 + ch)
            else:
                al_, bl_ = Q(al), Q(bl)
            # projection onto normal + linear fields >= P_I + al (P_N-P_I) + bl (P_L-P_I) if (1-al)(1-bl)>=al bl ch^2
            pure = (bl_ == 0) or (al_ == 0)
            if not pure and al is not None:
                assert (1 - al_) * (1 - bl_) >= al_ * bl_ * ch ** 2
            pi = arb(0) if pure else al_ + bl_ - 1        # coefficient of +P_I
            T = {(0, 0): {F[c]: Q(2)}}
            for a, (i, r) in enumerate(fields):
                T[(0, a + 1)] = {E[i]: Q(1 + Fraction(i - 2, n)) * J.pint(c, J.rho[i] + be(i) + r) * Q(ebar[i] / size[(i, r)])}
                for b, (j, s1) in enumerate(fields):
                    if b < a:
                        continue
                    p = be(i) + be(j) + r + s1
                    assert p == int(p)
                    w = (c, int(p))
                    ii, jj = (i, j) if i <= j else (j, i)
                    s_ = 1 / Q(size[(i, r)] * size[(j, s1)])
                    ex = [(s_, Dk(ii, jj, 1, w))]
                    if not al_ == 0:
                        ex.append((-s_ * al_ / N, Dk(ii, jj, 0, w)))
                    if not bl_ == 0:
                        ex.append((-s_ * bl_, OmX(i, j, w)))
                    if not pure:
                        ex.append((pi * s_ / N * J.pm(w[0], w[1], i, j) * Q(Pa * ebar[i] * ebar[j]), QQ[(ii, jj)]))
                    T[(a + 1, b + 1)] = lin(*ex)
            P.add(T)
    return P


def objV(J, P, dat):
    """objective V_0 = n^2 <(z-1)^2>/a"""
    n, N = J.n, J.D.N
    lam = lambda j: Q(Fraction(ell(j, n), n))
    ebar = P.h["ebar"]
    o = {P.names[("E", i)]: Q(ebar[i]) * J.D.ck[i] / lam(i) ** 2 for i in I_}
    o[P.names["w14"]] = Q(rq(dat['tl'][14])) / lam(14) ** 2
    return o
