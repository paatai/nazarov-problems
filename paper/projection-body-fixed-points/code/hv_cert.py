"""Hostile auditor E: independent exact verifier for the (P_n) certificates (n = N + 1, N lines p_l in E_3).

Written from scratch for audit_hostile_E.md; imports nothing from code_E/ or code_D/.

The residuals are built by `residuals(R, N, theta)` from the auditor's own derivation (audit_hostile_E.md, Section 2):
  * h_W(e3) is obtained as |K|E3| - A0 - sum_m h_{G_m}(e3)   (shadow minus the known parts of Pi K at e3),
  * h_W(p_l) as S_l - h_{G0}(p_l) - sum_{m!=l} (theta_lm A_m + h_{G_m}(p_l)), S_l = |K|p_l^perp|,
  * every planar area by the rule |Q + sum t_i I_{u_i}| = |Q| + 4 sum t_i h_Q(J u_i) + 4 sum_{i<j} t_i t_j |u_i x u_j|.
Residual convention: P_r = (left side) - (right side), as in the equations of the audit; C_l = A0 sigma0 - A_l sigma_l.

`R` is a "ring adapter": R.var(name) returns the variable (or the constant 1 for a mass fixed on a slice), and ring elements
support +, -, * with each other and with Python ints.  Three adapters are used:
  (A) SP: own sparse integer polynomials (dict exponent-tuple -> int),
  (B) python-flint fmpz_mpoly (independent multiplication code),
  (C) Fraction values at random rational points (no polynomial multiplication at all).

Usage: python3 hv_cert.py CERT.json [--controls]
"""
import sys
import json
import random
import time
from fractions import Fraction


# ---------------------------------------------------------------- (A) own sparse polynomials
class SP:
    __slots__ = ('d', 'nv')

    def __init__(self, d, nv):
        self.d = d
        self.nv = nv

    def _lift(self, o):
        if isinstance(o, SP):
            return o
        return SP({(0,) * self.nv: o} if o else {}, self.nv)

    def __add__(self, o):
        o = self._lift(o)
        r = self.d.copy()
        for m, c in o.d.items():
            s = r.get(m, 0) + c
            if s:
                r[m] = s
            elif m in r:
                del r[m]
        return SP(r, self.nv)

    __radd__ = __add__

    def __neg__(self):
        return SP({m: -c for m, c in self.d.items()}, self.nv)

    def __sub__(self, o):
        return self + (-self._lift(o))

    def __rsub__(self, o):
        return self._lift(o) - self

    def __mul__(self, o):
        if not isinstance(o, SP):
            if not o:
                return SP({}, self.nv)
            return SP({m: c * o for m, c in self.d.items()}, self.nv)
        r = {}
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                m = tuple(x + y for x, y in zip(m1, m2))
                r[m] = r.get(m, 0) + c1 * c2
        return SP({m: c for m, c in r.items() if c}, self.nv)

    __rmul__ = __mul__


class RingSP:
    def __init__(self, names):
        self.names = list(names)
        self.nv = len(names)
        self.idx = {n: i for i, n in enumerate(names)}

    def var(self, name):
        if name not in self.idx:
            return 1
        e = [0] * self.nv
        e[self.idx[name]] = 1
        return SP({tuple(e): 1}, self.nv)

    def from_terms(self, terms, names_in):
        """terms: list of [exponent list in the order names_in, coefficient]."""
        perm = [self.idx[n] for n in names_in]
        d = {}
        for ex, cf in terms:
            e = [0] * self.nv
            for j, k in enumerate(ex):
                if k:
                    e[perm[j]] += k
            e = tuple(e)
            d[e] = d.get(e, 0) + int(cf)
        return SP({m: c for m, c in d.items() if c}, self.nv)


# ---------------------------------------------------------------- (B) python-flint
class RingFlint:
    def __init__(self, names):
        import flint
        self.flint = flint
        self.names = list(names)
        self.ctx = flint.fmpz_mpoly_ctx.get(tuple(names), 'lex')
        self.gens = dict(zip(names, self.ctx.gens()))

    def var(self, name):
        return self.gens.get(name, 1)

    def from_terms(self, terms, names_in):
        idx = {n: i for i, n in enumerate(self.names)}
        perm = [idx[n] for n in names_in]
        d = {}
        for ex, cf in terms:
            e = [0] * len(self.names)
            for j, k in enumerate(ex):
                if k:
                    e[perm[j]] += k
            e = tuple(e)
            d[e] = d.get(e, 0) + int(cf)
        return self.ctx.from_dict({m: c for m, c in d.items() if c})


# ---------------------------------------------------------------- (C) values at a point
class RingVal:
    def __init__(self, point):
        self.point = point  # dict name -> Fraction

    def var(self, name):
        return self.point.get(name, 1)


# ---------------------------------------------------------------- the system (auditor's derivation)
def residuals(R, N, theta):
    """Return dict name -> residual for the (P_{N+1}) kappa-system with parameters theta[l][m] (ints or ring elems)."""
    return geometry(R, N, theta)['P']


def geometry(R, N, theta):
    """All quantities of the derivation; key 'P' holds the residuals, the other keys the intermediate (pre-matching) data."""
    X = R.var
    Ls = range(N)
    k0, a0, d0, z3, sq = X('k0'), X('a0'), X('d0'), X('z3'), X('sq')
    k = [X(f'k{l+1}') for l in Ls]
    x = [X(f'x{l+1}') for l in Ls]   # h_{C0}(J p_l)
    y = [X(f'y{l+1}') for l in Ls]   # h_Z(J p_l)
    a = [X(f'a{l+1}') for l in Ls]   # |D_l|
    w = [X(f'w{l+1}') for l in Ls]   # h_{D_l}(p_l)
    v = [X(f'v{l+1}') for l in Ls]   # h_{D_l}(e3)
    e = [X(f'e{l+1}') for l in Ls]   # |N_l| - sum theta a
    s = [X(f's{l+1}') for l in Ls]
    th = theta

    def tot(it):
        r = 0
        for t in it:
            r = r + t
        return r

    def area(Qarea, segs, pairs):
        """|Q + sum t_i I_{u_i}|: segs = [(t_i, h_Q(J u_i))], pairs = [(t_i, t_j, |u_i x u_j|)] (i<j)."""
        return Qarea + 4 * tot(t * h for t, h in segs) + 4 * tot(ti * tj * cr for ti, tj, cr in pairs)

    others = lambda l: [m for m in Ls if m != l]  # noqa: E731
    prs = [(l, m) for l in Ls for m in Ls if l < m]

    # --- data of K
    zeta0 = a0 + d0                                                  # |N_0|, N_0 = (Z + C0)|E3
    zeta = [tot(th[l][m] * a[m] for m in others(l)) + e[l] for l in Ls]   # |N_l|
    eta = [z3 + tot(v[m] for m in others(l)) for l in Ls]           # h_{N_l}(e3)
    xi = [y[l] + tot(th[l][m] * w[m] for m in others(l)) for l in Ls]    # h_{N_l}(J p_l)
    hN0 = [y[l] + x[l] for l in Ls]                                  # h_{N_0}(J p_l)
    # faces of K
    A0 = area(a0, [(s[l], x[l]) for l in Ls], [(s[l], s[m], th[l][m]) for l, m in prs])
    A = [area(a[l], [(sq, w[l]), (s[l], v[l])], [(sq, s[l], 1)]) for l in Ls]
    H0 = z3 + tot(v) + sq
    H = [y[l] + x[l] + tot(th[l][m] * (w[m] + s[m]) for m in others(l)) for l in Ls]
    sg0 = k0 + 4 * H0
    sg = [k[l] + 4 * H[l] for l in Ls]
    c0 = 4 * A0 * sg0
    c = [4 * A[l] * sg[l] for l in Ls]
    # shadows of K
    shE3 = area(zeta0, [(w[m] + s[m], hN0[m]) for m in Ls],
                [(w[l] + s[l], w[m] + s[m], th[l][m]) for l, m in prs])          # |K|E3|
    Sh = []
    for l in Ls:
        al = sq + v[l]                                               # K|p_l^perp = N_l + al I_e3 + be I_{Jp_l}
        be = x[l] + tot(th[l][m] * s[m] for m in others(l))
        Sh.append(area(zeta[l], [(al, xi[l]), (be, eta[l])], [(al, be, 1)]))  # |K|p_l^perp|
    # parts of Pi K: support values
    hG0_p = [4 * sq * hN0[l] for l in Ls]                            # h_{G0}(p_l)
    hG_e3 = [4 * s[l] * xi[l] for l in Ls]                           # h_{G_l}(e3)
    hG_Jp = [4 * s[l] * eta[l] for l in Ls]                          # h_{G_l}(J p_l)
    # h_{G_m}(p_l) = theta_lm h_{G_m}(J p_m) for m != l
    hW_e3 = shE3 - A0 - tot(hG_e3[m] for m in Ls)
    hW_p = [Sh[l] - hG0_p[l] - tot(th[l][m] * (A[m] + hG_Jp[m]) for m in others(l)) for l in Ls]

    P = {}
    for l in Ls:
        P[f'C{l+1}'] = A0 * sg0 - A[l] * sg[l]
    # atoms of Pi^2 K: faces of Pi K at e3 and at p_l
    faceE3 = area(16 * sq * sq * zeta0, [(A[l], hG0_p[l]) for l in Ls], [(A[l], A[m], th[l][m]) for l, m in prs])
    P['At0'] = c0 * sq - faceE3
    for l in Ls:
        faceP = area(16 * s[l] * s[l] * zeta[l], [(A0, hG_Jp[l]), (A[l], hG_e3[l])], [(A0, A[l], 1)])
        P[f'At{l+1}'] = c[l] * s[l] - faceP
    # line part on E3: (W + G0)|E3 = sigma0 J C0, read at p_l
    for l in Ls:
        P[f'L0_{l+1}'] = sg0 * x[l] - (hW_p[l] + hG0_p[l])
    # line part on m_l: (W + sum_{m != l} G_m)|m_l = sigma_l R D_l, read at e3 and at p_l
    for l in Ls:
        P[f'Lp{l+1}'] = sg[l] * w[l] - (hW_e3 + tot(hG_e3[m] for m in others(l)))
        P[f'Le{l+1}'] = sg[l] * v[l] - (hW_p[l] + tot(th[l][m] * hG_Jp[m] for m in others(l)))
    # diffuse part: h_{W'}(e3) = |M|E3| - |G0|,  M|E3 = sigma0 J C0 + sum_m h_{G_m}(Jp_m) I_{Jp_m}
    MarE3 = area(sg0 * sg0 * a0, [(hG_Jp[m], sg0 * x[m]) for m in Ls],
                 [(hG_Jp[l], hG_Jp[m], th[l][m]) for l, m in prs])
    P['D0'] = c0 * z3 - (MarE3 - 16 * sq * sq * zeta0)
    # h_{W'}(J p_l) = |M|m_l| - sum_{m != l} theta_lm |G_m|,  M|m_l = sigma_l R D_l + h_{G0}(p_l) I_{p_l} + h_{G_l}(e3) I_{e3}
    for l in Ls:
        Marm = area(sg[l] * sg[l] * a[l], [(hG0_p[l], sg[l] * w[l]), (hG_e3[l], sg[l] * v[l])],
                    [(hG0_p[l], hG_e3[l], 1)])
        P[f'D{l+1}'] = c[l] * y[l] - (Marm - tot(th[l][m] * 16 * s[m] * s[m] * zeta[m] for m in others(l)))
    G = dict(P=P, zeta0=zeta0, zeta=zeta, eta=eta, xi=xi, hN0=hN0, A0=A0, A=A, H0=H0, H=H, shE3=shE3, Sh=Sh,
             hG0_p=hG0_p, hG_e3=hG_e3, hG_Jp=hG_Jp, hW_e3=hW_e3, hW_p=hW_p, faceE3=faceE3)
    G['faceP'] = [area(16 * s[l] * s[l] * zeta[l], [(A0, hG_Jp[l]), (A[l], hG_e3[l])], [(A0, A[l], 1)]) for l in Ls]
    G['NL0_p'] = [hW_p[l] + hG0_p[l] for l in Ls]                                  # h_{(W+G0)|E3}(p_l)
    G['NLl_e3'] = [hW_e3 + tot(hG_e3[m] for m in others(l)) for l in Ls]           # h_{(W+sum_{m!=l}G_m)|m_l}(e3)
    G['NLl_p'] = [hW_p[l] + tot(th[l][m] * hG_Jp[m] for m in others(l)) for l in Ls]  # same body at p_l
    # pre-matching diffuse values: h_{W'}(e3) = |N^L_0| + D0rest, h_{W'}(Jp_l) = |N^L_l| + Dlrest[l]
    G['D0rest'] = (4 * tot(hG_Jp[m] * G['NL0_p'][m] for m in Ls) + 4 * tot(th[l][m] * hG_Jp[l] * hG_Jp[m] for l, m in prs)
                   - 16 * sq * sq * zeta0)
    G['Dlrest'] = [4 * hG0_p[l] * G['NLl_e3'][l] + 4 * hG_e3[l] * G['NLl_p'][l] + 4 * hG0_p[l] * hG_e3[l]
                   - tot(th[l][m] * 16 * s[m] * s[m] * zeta[m] for m in others(l)) for l in Ls]
    return G


def all_names(N):
    return (['k0'] + [f'k{l+1}' for l in range(N)] + ['a0', 'd0'] + [f'x{l+1}' for l in range(N)]
            + [f'y{l+1}' for l in range(N)] + ['z3'] + [f'{b}{l+1}' for b in 'awve' for l in range(N)]
            + ['sq'] + [f's{l+1}' for l in range(N)])


def load(path):
    cert = json.load(open(path))
    N = int(cert.get('lines', 3))
    theta = cert.get('theta')
    if theta is None:
        theta = [[1] * N for _ in range(N)]
    theta = [[int(t) for t in row] for row in theta]
    assert all(theta[l][m] == theta[m][l] for l in range(N) for m in range(N))
    return cert, N, theta


def expand_sp(cert, N, theta, P=None):
    names = cert['variables']
    R = RingSP(names)
    if P is None:
        P = residuals(R, N, theta)
    Q = SP({}, R.nv)
    for r, terms in cert['multipliers'].items():
        Q = Q + R.from_terms(terms, names) * P[r]
    return R, P, Q


def main():
    path = sys.argv[1]
    t0 = time.time()
    cert, N, theta = load(path)
    names = cert['variables']
    print('file:', path)
    print('description:', cert.get('description', ''))
    print(f'N = {N} lines on E3; theta = {theta}; variables ({len(names)}): {" ".join(names)}')
    fixed = [n for n in all_names(N) if n not in names]
    extra = [n for n in names if n not in all_names(N)]
    print('names fixed to 1 (masses on a slice):', fixed, '; unexpected names:', extra)
    assert not extra and all(n in ['sq'] + [f's{l+1}' for l in range(N)] for n in fixed)
    eqs = cert['equations']
    R, P, Q = expand_sp(cert, N, theta)
    assert sorted(P) == sorted(eqs), (sorted(P), sorted(eqs))
    nterms = sum(len(t) for t in cert['multipliers'].values())
    coeffs = list(Q.d.values())
    neg = [c for c in coeffs if c < 0]
    degs = {}
    for m in Q.d:
        degs[sum(m)] = degs.get(sum(m), 0) + 1
    print(f'(A) own sparse arithmetic: multiplier terms {nterms}; Q has {len(coeffs)} monomials; negative coefficients: {len(neg)}; '
          f'min {min(coeffs) if coeffs else None}, max {max(coeffs) if coeffs else None}; by total degree {dict(sorted(degs.items()))}')
    okA = bool(coeffs) and not neg
    # (B) python-flint
    try:
        RB = RingFlint(names)
        PB = residuals(RB, N, theta)
        QB = 0
        for r, terms in cert['multipliers'].items():
            QB = QB + RB.from_terms(terms, names) * PB[r]
        dB = {tuple(int(t) for t in m): int(c) for m, c in QB.to_dict().items()}
        okB = (dB == Q.d)
        print('(B) second expansion (library sparse integer polynomials, residuals rebuilt there) equals (A):', okB)
    except ImportError:
        okB = None
        print('(B) polynomial library not available; (B) skipped')
    # (C) exact rational point evaluations, no polynomial products
    rng = random.Random(20261210)
    okC = True
    for _ in range(25):
        pt = {n: Fraction(rng.randint(-60, 60), rng.randint(1, 13)) for n in names}
        RC = RingVal(pt)
        PC = residuals(RC, N, theta)
        lhs = Fraction(0)
        for r, terms in cert['multipliers'].items():
            lam = Fraction(0)
            for ex, cf in terms:
                t = Fraction(int(cf))
                for j, kk in enumerate(ex):
                    if kk:
                        t *= pt[names[j]] ** kk
                lam += t
            lhs += lam * PC[r]
        qv = Fraction(0)
        for m, cf in Q.d.items():
            t = Fraction(cf)
            for j, kk in enumerate(m):
                if kk:
                    t *= pt[names[j]] ** kk
            qv += t
        okC &= (lhs == qv)
    print('(C) sum lambda_r(pt) P_r(pt) == Q(pt) at 25 random rational points (residuals evaluated directly):', okC)
    verdict = okA and okC and (okB is not False)
    print('VERDICT:', 'CERTIFICATE VERIFIED (independent)' if verdict else 'NOT VERIFIED')
    print(f'time {time.time() - t0:.1f} s')
    return cert, N, theta, R, P, Q


if __name__ == '__main__':
    main()
