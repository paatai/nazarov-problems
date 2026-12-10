#!/usr/bin/env python3
"""Paper auditor 2, version 4: independent exact check of Section 4.10 of Paper 94 (main.tex md5 8b0cb4fc...).

The residuals P_r^(N) of the kappa-form are built here from the typeset formulas of Proposition 4.18
(abbreviations zeta, eta, xi, A, H, sigma, gamma, delta, alpha, beta, S_l, h_3 and the seven equations),
with t_lm free and the masses either 1 or variables.  Nothing is imported from code/ or from the target
folders; cert_uniform.json is read as data only.  Polynomials: dicts {packed monomial: integer}, one byte
per exponent, so monomial multiplication is integer addition.

Usage: python3 a2v4_uniform.py [NMAX]   (default NMAX = 8)
"""
import json, sys, time, itertools, random
from fractions import Fraction
from math import comb

B = 8
CERT = sys.argv[2] if len(sys.argv) > 2 else '../code/cert_uniform.json'
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8


class Poly:
    __slots__ = ('d',)

    def __init__(self, d=None):
        self.d = d if d is not None else {}

    @staticmethod
    def c(x):
        return Poly({0: x}) if x else Poly()

    def _co(self, o):
        return o if isinstance(o, Poly) else Poly.c(o)

    def __add__(self, o):
        o = self._co(o); r = dict(self.d); g = r.get
        for m, c in o.d.items():
            v = g(m, 0) + c
            if v: r[m] = v
            else: r.pop(m, None)
        return Poly(r)
    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.d.items()})

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        if not isinstance(o, Poly):
            return Poly({m: c * o for m, c in self.d.items()}) if o else Poly()
        r = {}; g = r.get
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                m = m1 + m2
                r[m] = g(m, 0) + c1 * c2
        return Poly({m: c for m, c in r.items() if c})
    __rmul__ = __mul__

    def __eq__(self, o):
        return self.d == self._co(o).d


def psum(it):
    r = {}; g = r.get
    for p in it:
        for m, c in p.d.items():
            r[m] = g(m, 0) + c
    return Poly({m: c for m, c in r.items() if c})


class Ring:
    def __init__(self, N, mv=False):
        self.N, self.mv = N, mv
        self.names, self.idx, self.kind = [], [], []

        def add(name, kind, ind):
            self.names.append(name); self.kind.append(kind); self.idx.append(tuple(ind))
        for nm in ('k0', 'a0', 'd0', 'z3'):
            add(nm, nm, ())
        for l in range(1, N + 1):
            for kd in ('k', 'x', 'y', 'a', 'w', 'v', 'd'):
                add(f'{kd}{l}', kd, (l,))
        for l in range(1, N + 1):
            for m in range(l + 1, N + 1):
                add(f't{l}_{m}', 't', (l, m))
        if mv:
            add('s0', 's0', ())
            for l in range(1, N + 1):
                add(f's{l}', 's', (l,))
        self.pos = {n: i for i, n in enumerate(self.names)}
        self.nv = len(self.names)

    def V(self, name):
        return Poly({1 << (B * self.pos[name]): 1})

    def mono(self, pairs):
        m = 0
        for name, e in pairs:
            m += e << (B * self.pos[name])
        return m

    def decode(self, m):
        bs = m.to_bytes(self.nv, 'little')
        return [(i, e) for i, e in enumerate(bs) if e]

    def named(self, p):
        """polynomial as {tuple of (name, exp)}: ring-independent form"""
        return {tuple((self.names[i], e) for i, e in self.decode(m)): c for m, c in p.d.items()}


def build(R, pert=frozenset()):
    """Residuals (left side minus right side) of the kappa-form of Proposition 4.18, t_lm free."""
    N = R.N; V = R.V; L = range(1, N + 1)
    k0, a0, d0, z3 = V('k0'), V('a0'), V('d0'), V('z3')
    one = Poly.c(1)
    s0 = V('s0') if R.mv else one
    k = {l: V(f'k{l}') for l in L}; x = {l: V(f'x{l}') for l in L}; y = {l: V(f'y{l}') for l in L}
    a = {l: V(f'a{l}') for l in L}; w = {l: V(f'w{l}') for l in L}; v = {l: V(f'v{l}') for l in L}
    d = {l: V(f'd{l}') for l in L}
    s = {l: (V(f's{l}') if R.mv else one) for l in L}
    t = {(l, m): V(f't{min(l, m)}_{max(l, m)}') for l in L for m in L if l != m}
    pairs = [(m, mm) for m in L for mm in L if m < mm]
    sg = -1 if 'S_beta_eta' in pert else 1
    zeta0 = a0 + d0
    zeta = {l: psum(t[l, m] * a[m] for m in L if m != l) + d[l] for l in L}
    eta = {l: z3 + psum(v[m] for m in L if m != l) for l in L}
    xi = {l: y[l] + psum(t[l, m] * w[m] for m in L if m != l) for l in L}
    A0 = a0 + 4 * psum(s[l] * x[l] for l in L) + 4 * psum(t[l, m] * s[l] * s[m] for (l, m) in pairs)
    A = {l: a[l] + 4 * s0 * w[l] + 4 * s[l] * v[l] + 4 * s0 * s[l] for l in L}
    H0 = z3 + psum(v[l] for l in L) + s0
    H = {l: y[l] + x[l] + psum(t[l, m] * (w[m] + s[m]) for m in L if m != l) for l in L}
    sig0 = k0 + 4 * H0
    sig = {l: k[l] + 4 * H[l] for l in L}
    gam = {l: 4 * s0 * (x[l] + y[l]) for l in L}
    dlt = {l: 4 * s[l] * xi[l] for l in L}
    alp = {l: s0 + v[l] for l in L}
    bet = {l: x[l] + psum(t[l, m] * s[m] for m in L if m != l) for l in L}
    Sl = {l: zeta[l] + 4 * alp[l] * xi[l] + sg * 4 * bet[l] * eta[l] + 4 * alp[l] * bet[l] for l in L}
    h3 = d0 + 4 * psum(w[m] * (x[m] + y[m]) for m in L) + 4 * psum(t[m, mm] * w[m] * w[mm] for (m, mm) in pairs)
    c0 = 4 * A0 * sig0
    cl = {l: 4 * A[l] * sig[l] for l in L}
    P = {}
    for l in L:
        P[('C', l)] = A0 * sig0 - A[l] * sig[l]
    P[('At0', 0)] = c0 * s0 - (16 * s0 * s0 * zeta0 + 16 * s0 * psum(A[m] * (x[m] + y[m]) for m in L)
                               + 4 * psum(t[m, mm] * A[m] * A[mm] for (m, mm) in pairs))
    sAt = -1 if 'At_A0Al' in pert else 1
    sLe = -1 if 'Le_s0' in pert else 1
    sD = -1 if 'D_tail' in pert else 1
    sD0 = -1 if 'D0_tail' in pert else 1
    sL0 = -1 if 'L0_eta' in pert else 1
    sLp = -1 if 'Lp_sxi' in pert else 1
    for l in L:
        P[('At', l)] = cl[l] * s[l] - (16 * s[l] * s[l] * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l])
                                       + sAt * 4 * A0 * A[l])
        P[('L0', l)] = sig0 * x[l] - (Sl[l] - psum(t[l, m] * (A[m] + sL0 * 4 * s[m] * eta[m]) for m in L if m != l))
        P[('Lp', l)] = sig[l] * w[l] - (h3 + sLp * 4 * psum(s[m] * xi[m] for m in L if m != l))
        P[('Le', l)] = sig[l] * v[l] - (Sl[l] - psum(t[l, m] * A[m] for m in L if m != l) - sLe * 4 * s0 * (x[l] + y[l]))
    sDs0 = -1 if 'D0_sig2a' in pert else 1
    sDs = -1 if 'D_sig2a' in pert else 1
    P[('D0', 0)] = c0 * z3 - (sDs0 * sig0 * sig0 * a0 + 16 * sig0 * psum(s[m] * eta[m] * x[m] for m in L)
                              + 64 * psum(t[m, mm] * s[m] * s[mm] * eta[m] * eta[mm] for (m, mm) in pairs)
                              - sD0 * 16 * s0 * s0 * zeta0)
    for l in L:
        P[('D', l)] = cl[l] * y[l] - (sDs * sig[l] * sig[l] * a[l] + 4 * sig[l] * (gam[l] * w[l] + dlt[l] * v[l])
                                      + 4 * gam[l] * dlt[l] - sD * 16 * psum(t[l, m] * s[m] * s[m] * zeta[m] for m in L if m != l))
    aux = dict(A0=A0, A=A, alp=alp, xi=xi, eta=eta, H0=H0, H=H, s0=s0, s=s, t=t, x=x, y=y, v=v, w=w, d=d, d0=d0,
               k0=k0, k=k)
    return P, aux


LABELS = {'C': 'C', 'At': 'At', 'L0_': 'L0', 'Lp': 'Lp', 'Le': 'Le', 'D': 'D'}


def parse_label(s):
    if s in ('At0', 'D0'):
        return (s, 0)
    for pre, kd in (('L0_', 'L0'), ('At', 'At'), ('Lp', 'Lp'), ('Le', 'Le'), ('C', 'C'), ('D', 'D')):
        if s.startswith(pre):
            return (kd, int(s[len(pre):]))
    raise ValueError(s)


def parse_var(nm):
    if nm in ('k0', 'a0', 'd0', 'z3'):
        return (nm, ())
    if nm[0] == 't':
        return ('t', (int(nm[1]), int(nm[2])))
    kd = 'd' if nm[0] == 'e' else nm[0]
    return (kd, (int(nm[1:]),))


def load_entries(path):
    D = json.load(open(path))
    vs = D['variables']
    ents = []
    for lab, ex, c in D['orbit_multipliers']:
        mu = [(parse_var(vs[i]), e) for i, e in enumerate(ex) if e]
        ents.append((parse_label(lab), mu, int(c)))
    return ents, D


def varname(kd, inds):
    if kd in ('k0', 'a0', 'd0', 'z3'):
        return kd
    if kd == 't':
        l, m = sorted(inds)
        return f't{l}_{m}'
    return f'{kd}{inds[0]}'


def multipliers(R, ents, every_map=False):
    """lambda_r^(N) of Definition 4.37 (set of distinct images), or with every injective map counted."""
    N = R.N
    lam = {}
    for (lab, mu, c) in ents:
        J = set()
        if lab[1]:
            J.add(lab[1])
        for (kd, inds), e in mu:
            J.update(inds)
        J = sorted(J)
        if len(J) > N:
            continue
        imgs = [] if every_map else set()
        for tgt in itertools.permutations(range(1, N + 1), len(J)):
            phi = dict(zip(J, tgt))
            lab2 = (lab[0], phi[lab[1]] if lab[1] else 0)
            m = R.mono([(varname(kd, tuple(phi[i] for i in inds)), e) for (kd, inds), e in mu])
            if every_map:
                imgs.append((lab2, m))
            else:
                imgs.add((lab2, m))
        for lab2, m in imgs:
            dct = lam.setdefault(lab2, {})
            dct[m] = dct.get(m, 0) + c
    return {lab: Poly({m: c for m, c in dct.items() if c}) for lab, dct in lam.items()}


def certificate(R, P, lam):
    acc = {}; g = acc.get
    for lab, lp in lam.items():
        pr = P[lab].d
        for m1, c1 in lp.d.items():
            for m2, c2 in pr.items():
                m = m1 + m2
                acc[m] = g(m, 0) + c1 * c2
    return Poly({m: c for m, c in acc.items() if c})


def patterns(R, Q):
    """pattern -> set of coefficients; also degrees and index counts"""
    pat = {}; degs = set(); kmax = 0
    for m, c in Q.d.items():
        dec = R.decode(m)
        I = sorted(set(i for p, e in dec for i in R.idx[p]))
        rl = {i: j + 1 for j, i in enumerate(I)}
        key = tuple(sorted((R.kind[p], tuple(sorted(rl[i] for i in R.idx[p])), e) for p, e in dec))
        pat.setdefault(key, set()).add(c)
        degs.add(sum(e for p, e in dec)); kmax = max(kmax, len(I))
    return pat, degs, kmax


def label_index(lab):
    return {lab[1]} if lab[1] else set()


def main():
    t00 = time.time()
    ents, D = load_entries(CERT)
    out = []

    def say(*a):
        s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

    say(f'# a2v4_uniform.py: NMAX={NMAX}, cert={CERT}')
    # ---- the list E
    from collections import Counter
    cnt = Counter(e[0][0] for e in ents)
    order = ['C', 'At0', 'At', 'L0', 'Lp', 'Le', 'D0', 'D']
    say('entries', len(ents), 'per type', [cnt[o] for o in order])
    degmax = {}; Jmax = {}; cmax = 0; idxs = set()
    for (lab, mu, c) in ents:
        J = set(label_index(lab))
        for (kd, inds), e in mu:
            J.update(inds)
        idxs |= J
        dg = sum(e for _, e in mu)
        degmax[lab[0]] = max(degmax.get(lab[0], 0), dg); Jmax[lab[0]] = max(Jmax.get(lab[0], 0), len(J))
        cmax = max(cmax, abs(c))
    say('indices used', sorted(idxs), 'max degree per type', {o: degmax[o] for o in order},
        'max |J| per type', {o: Jmax[o] for o in order}, 'max |c|', cmax)
    say('D entries', [(lab, [(kd, inds, e) for (kd, inds), e in mu], c) for (lab, mu, c) in ents if lab[0] in ('D0', 'D')])

    allpat = {}
    nk_by_N = {}
    qlen = {}
    ok = True
    Prev = None
    for N in range(2, NMAX + 1):
        t0 = time.time()
        R = Ring(N)
        P, aux = build(R)
        # Lemma 4.36(iii): |I(M) u I(r)| <= 4
        b4 = 0
        for lab, p in P.items():
            for m in p.d:
                I = set(i for q, e in R.decode(m) for i in R.idx[q]) | label_index(lab)
                b4 = max(b4, len(I))
        # Lemma 4.36(i): zero the index-N variables
        loc = None
        if Prev is not None:
            RP, PP = Prev
            loc = True
            for lab, p in P.items():
                if lab[1] == N:
                    continue
                red = {}
                for m, c in p.d.items():
                    if all(N not in R.idx[q] for q, e in R.decode(m)):
                        red[m] = c
                if R.named(Poly(red)) != RP.named(PP[lab]):
                    loc = False
        lam = multipliers(R, ents)
        # closed forms of the diffuse multipliers and signs of the L^p multipliers
        cf = (lam[('D0', 0)] == -12 * aux['A0'])
        cf = cf and all(lam[('D', l)] == -12 * aux['A'][l] - 24 * aux['alp'][l] for l in range(1, N + 1))
        lpneg = all(c < 0 for l in range(1, N + 1) for c in lam[('Lp', l)].d.values())
        dneg = all(c < 0 for lab in lam if lab[0] in ('D0', 'D') for c in lam[lab].d.values())
        Q = certificate(R, P, lam)
        neg = sum(1 for c in Q.d.values() if c < 0)
        pat, degs, kmax = patterns(R, Q)
        multi = sum(1 for k_ in pat if len(pat[k_]) > 1)
        coefs = [c for c in Q.d.values()]
        nk = Counter(len(set(i for (_, inds, _) in key for i in inds)) for key in pat)
        nk_by_N[N] = nk
        qlen[N] = len(Q.d)
        for key, cs in pat.items():
            allpat.setdefault(key, {})[N] = next(iter(cs))
        # random rational evaluation of the identity Q = sum lambda_r P_r (independent of the expansion order)
        rnd = random.Random(1000 + N)
        pt = [Fraction(rnd.randint(1, 50), rnd.randint(1, 50)) for _ in range(R.nv)]

        def ev(p):
            tot = Fraction(0)
            for m, c in p.d.items():
                val = Fraction(c)
                for q, e in R.decode(m):
                    val *= pt[q] ** e
                tot += val
            return tot
        lhs = sum(ev(lam[lab]) * ev(P[lab]) for lab in lam)
        idok = (lhs == ev(Q)) and ev(Q) > 0
        good = (neg == 0 and len(Q.d) > 0 and multi == 0 and min(coefs) >= 8 and max(coefs) <= 12288
                and min(degs) >= 2 and max(degs) <= 6 and kmax <= 6 and b4 <= 4 and cf and lpneg and dneg and idok
                and (loc is None or loc))
        ok = ok and good
        say(f'N={N}: residual monomials max |I(M) u I(r)| = {b4}; locality(i) from N-1: {loc}; '
            f'Q monomials {len(Q.d)}, negative {neg}, coeff range [{min(coefs)},{max(coefs)}], degrees {min(degs)}..{max(degs)}, '
            f'max indices {kmax}, patterns {len(pat)} (inconsistent within N: {multi}), n_k {[nk.get(i, 0) for i in range(7)]}, '
            f'lambda_D0=-12A0 & lambda_Dl=-12Al-24alpha_l: {cf}, D multipliers negative: {dneg}, Lp multipliers negative: {lpneg}, '
            f'random-point identity: {idok}; {time.time() - t0:.1f}s  -> {"OK" if good else "FAIL"}')
        Prev = (R, P)
    # B_M = 0: same coefficient for all N >= max(k,2) in range
    nonconst = 0; missing = 0
    for key, byN in allpat.items():
        k_ = len(set(i for (_, inds, _) in key for i in inds))
        Ns = [N for N in range(max(k_, 2), NMAX + 1)]
        vals = set(byN.get(N) for N in Ns)
        if None in vals:
            missing += 1
        if len(vals - {None}) > 1:
            nonconst += 1
    ntot = len(allpat)
    nk = Counter(len(set(i for (_, inds, _) in key for i in inds)) for key in allpat)
    nkl = [nk.get(i, 0) for i in range(7)]
    say(f'patterns over N=2..{NMAX}: {ntot}; n_k = {nkl}; coefficient varies with N: {nonconst}; '
        f'pattern absent for some admissible N: {missing}')
    nk_paper = [3, 73, 332, 822, 1059, 630, 135]
    pred_ok = all(sum(comb(N, i) * nk_paper[i] for i in range(7)) == qlen[N] for N in qlen)
    say('monomial counts', qlen, 'equal sum_k C(N,k) n_k with the printed n_k:', pred_ok)
    say('n_k equal (3,73,332,822,1059,630,135), total 3054:', nkl == nk_paper and ntot == 3054)
    ok = ok and nonconst == 0 and missing == 0 and pred_ok and (NMAX < 7 or nkl == nk_paper)
    say('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED', f'(total {time.time() - t00:.1f}s)')
    return ok


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
