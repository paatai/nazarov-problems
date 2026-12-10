"""Hostile audit F: the (P_n) kappa-system for N = n - 1 lines, transcribed independently from constructor_E.md 1.2 and
Paper 94, Proposition prop:Pnsystem (imports nothing from the project).

Variables are structured keys (so any N works, also N >= 10):
  ('k',0) kappa_0, ('k',l) kappa_l, ('a',0) a_0=|C_0|, ('d',0) d_0, ('x',l) h_{C0}(Jp_l), ('y',l) h_Z(Jp_l), ('z',3) h_Z(e_3),
  ('a',l) |D_l|, ('w',l) h_{D_l}(p_l), ('v',l) h_{D_l}(e_3), ('e',l) |N_l| - sum_m theta_lm a_m,
  ('t',l,m) (l<m) theta_lm treated as an INDEPENDENT variable, ('sq',) mass at e_3, ('s',l) mass at p_l.
Residuals ('C',l), ('At0',), ('At',l), ('L0',l), ('Lp',l), ('Le',l), ('D0',), ('D',l); convention P = left side - right
side of the displayed equations (c replaced by 4 A_0 sigma_0 in At0, D0 and by 4 A_l sigma_l in At_l, D_l).

`build(alg, N, masses)` is generic in the algebra `alg` (polynomials or exact numbers); masses='var' keeps the masses as
variables, masses='one' sets them to 1.
"""
from fractions import Fraction
import hf_poly as hp


def keys_unknowns(N):
    L = range(1, N + 1)
    ks = [('k', 0)] + [('k', l) for l in L] + [('a', 0), ('d', 0)] + [('x', l) for l in L] + [('y', l) for l in L]
    ks += [('z', 3)] + [(b, l) for b in 'awve' for l in L]
    return ks


def keys_t(N):
    return [('t', l, m) for l in range(1, N + 1) for m in range(l + 1, N + 1)]


def keys_masses(N):
    return [('sq',)] + [('s', l) for l in range(1, N + 1)]


def all_keys(N, masses):
    return keys_unknowns(N) + keys_t(N) + (keys_masses(N) if masses == 'var' else [])


def residual_keys(N):
    L = range(1, N + 1)
    return ([('C', l) for l in L] + [('At0',)] + [('At', l) for l in L] + [('L0', l) for l in L] + [('Lp', l) for l in L]
            + [('Le', l) for l in L] + [('D0',)] + [('D', l) for l in L])


def key_indices(key):
    if key[0] == 't':
        return {key[1], key[2]}
    if key in (('k', 0), ('a', 0), ('d', 0), ('z', 3), ('sq',), ('At0',), ('D0',)):
        return set()
    return {key[1]}


def relabel_key(key, f):
    if key[0] == 't':
        l, m = sorted((f[key[1]], f[key[2]]))
        return ('t', l, m)
    if not key_indices(key):
        return key
    return (key[0], f[key[1]])


class PolyAlg:
    def __init__(self, ring):
        self.ring = ring

    def var(self, key):
        return self.ring.var(key)

    def const(self, c):
        return hp.const(c)

    def add(self, *ps):
        return hp.add(*ps)

    def mul(self, *ps):
        return hp.mul(*ps)

    def sc(self, c, p):
        return hp.scal(c, p)


class NumAlg:
    """exact rational values at a point (no polynomial products)."""

    def __init__(self, point):
        self.point = point

    def var(self, key):
        return Fraction(self.point[key])

    def const(self, c):
        return Fraction(c)

    def add(self, *ps):
        return sum(ps, Fraction(0))

    def mul(self, *ps):
        r = Fraction(1)
        for p in ps:
            r *= p
        return r

    def sc(self, c, p):
        return c * p


def build(alg, N, masses):
    L = list(range(1, N + 1))
    V = alg.var
    one = alg.const(1)
    S = lambda it: alg.add(*list(it))  # noqa: E731
    k0, a0, d0, z3 = V(('k', 0)), V(('a', 0)), V(('d', 0)), V(('z', 3))
    kap = {l: V(('k', l)) for l in L}
    x = {l: V(('x', l)) for l in L}
    y = {l: V(('y', l)) for l in L}
    a = {l: V(('a', l)) for l in L}
    w = {l: V(('w', l)) for l in L}
    v = {l: V(('v', l)) for l in L}
    e = {l: V(('e', l)) for l in L}

    def th(l, m):
        return V(('t', min(l, m), max(l, m)))

    if masses == 'var':
        sq = V(('sq',))
        s = {l: V(('s', l)) for l in L}
    else:
        sq = one
        s = {l: one for l in L}
    oth = {l: [m for m in L if m != l] for l in L}
    prs = [(l, m) for l in L for m in L if l < m]
    M, A_ = alg.mul, alg.add
    four = lambda p: alg.sc(4, p)  # noqa: E731

    # data of K and of the faces/shadows (E 1.2; Paper 94 prop:Pnsystem)
    zeta0 = A_(a0, d0)
    zeta = {l: A_(S(M(th(l, m), a[m]) for m in oth[l]), e[l]) for l in L}
    eta = {l: A_(z3, S(v[m] for m in oth[l])) for l in L}
    xi = {l: A_(y[l], S(M(th(l, m), w[m]) for m in oth[l])) for l in L}
    A0 = A_(a0, four(S(M(s[l], x[l]) for l in L)), four(S(M(th(l, m), s[l], s[m]) for l, m in prs)))
    Al = {l: A_(a[l], four(M(sq, w[l])), four(M(s[l], v[l])), four(M(sq, s[l]))) for l in L}
    H0 = A_(z3, S(v[l] for l in L), sq)
    Hl = {l: A_(y[l], x[l], S(M(th(l, m), A_(w[m], s[m])) for m in oth[l])) for l in L}
    sg0 = A_(k0, four(H0))
    sg = {l: A_(kap[l], four(Hl[l])) for l in L}
    c0 = alg.sc(4, M(A0, sg0))
    cl = {l: alg.sc(4, M(Al[l], sg[l])) for l in L}
    al = {l: A_(sq, v[l]) for l in L}
    be = {l: A_(x[l], S(M(th(l, m), s[m]) for m in oth[l])) for l in L}
    Sl = {l: A_(zeta[l], four(M(al[l], xi[l])), four(M(be[l], eta[l])), four(M(al[l], be[l]))) for l in L}
    h3 = A_(d0, four(S(M(w[m], A_(x[m], y[m])) for m in L)), four(S(M(th(l, m), w[l], w[m]) for l, m in prs)))
    gam = {l: four(M(sq, A_(x[l], y[l]))) for l in L}
    dlt = {l: four(M(s[l], xi[l])) for l in L}
    mone = lambda p: alg.sc(-1, p)  # noqa: E731

    P = {}
    for l in L:
        P[('C', l)] = A_(M(A0, sg0), mone(M(Al[l], sg[l])))
    P[('At0',)] = A_(M(c0, sq), mone(A_(alg.sc(16, M(sq, sq, zeta0)),
                                         alg.sc(16, M(sq, S(M(Al[m], A_(x[m], y[m])) for m in L))),
                                         four(S(M(th(l, m), Al[l], Al[m]) for l, m in prs)))))
    for l in L:
        P[('At', l)] = A_(M(cl[l], s[l]), mone(A_(alg.sc(16, M(s[l], s[l], zeta[l])),
                                                   alg.sc(16, M(s[l], A_(M(A0, eta[l]), M(Al[l], xi[l])))),
                                                   four(M(A0, Al[l])))))
        P[('L0', l)] = A_(M(sg0, x[l]), mone(A_(Sl[l], mone(S(M(th(l, m), A_(Al[m], four(M(s[m], eta[m]))))
                                                              for m in oth[l])))))
        P[('Lp', l)] = A_(M(sg[l], w[l]), mone(A_(h3, four(S(M(s[m], xi[m]) for m in oth[l])))))
        P[('Le', l)] = A_(M(sg[l], v[l]), mone(A_(Sl[l], mone(S(M(th(l, m), Al[m]) for m in oth[l])),
                                                 mone(four(M(sq, A_(x[l], y[l])))))))
    P[('D0',)] = A_(M(c0, z3), mone(A_(M(sg0, sg0, a0), alg.sc(16, M(sg0, S(M(s[m], eta[m], x[m]) for m in L))),
                                       alg.sc(64, S(M(th(l, m), s[l], s[m], eta[l], eta[m]) for l, m in prs)),
                                       alg.sc(-16, M(sq, sq, zeta0)))))
    for l in L:
        P[('D', l)] = A_(M(cl[l], y[l]), mone(A_(M(sg[l], sg[l], a[l]),
                                                 four(M(sg[l], A_(M(gam[l], w[l]), M(dlt[l], v[l])))),
                                                 four(M(gam[l], dlt[l])),
                                                 alg.sc(-16, S(M(th(l, m), s[m], s[m], zeta[m]) for m in oth[l])))))
    return P


def poly_system(N, masses='one', ring=None):
    if ring is None:
        ring = hp.Ring(all_keys(N, masses))
    P = build(PolyAlg(ring), N, masses)
    return ring, P


# ---- translation of the constructor's variable / residual names (single-digit indices only, N <= 9)
def from_F_var(nm):
    if nm in ('k0', 'a0', 'd0'):
        return (nm[0], 0)
    if nm == 'z3':
        return ('z', 3)
    if nm == 'sq':
        return ('sq',)
    if nm[0] == 't':
        assert len(nm) == 3, nm
        l, m = int(nm[1]), int(nm[2])
        return ('t', min(l, m), max(l, m))
    assert nm[0] in 'kxyawves' and nm[1:].isdigit() and len(nm) == 2, nm
    return (nm[0], int(nm[1:]))


def from_F_res(nm):
    if nm in ('At0', 'D0'):
        return (nm,)
    if nm.startswith('L0_'):
        return ('L0', int(nm[3:]))
    for pre in ('At', 'Lp', 'Le', 'C', 'D'):
        if nm.startswith(pre) and nm[len(pre):].isdigit():
            return (pre, int(nm[len(pre):]))
    raise ValueError(nm)
