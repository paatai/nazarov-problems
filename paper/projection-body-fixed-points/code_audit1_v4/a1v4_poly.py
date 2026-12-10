"""Paper audit 1 (version 4): sparse integer polynomials and the (P_n) kappa-system,
built only from the formulas typeset in main.tex (Proposition 4.18, the kappa-form paragraph
after it, and the Notation paragraph of Section 4.10).  Imports nothing from code/ or targets/.

Monomials are packed Python integers, BITS bits per variable, so that the product of two
monomials is the sum of the integers (exponents stay < 2**BITS).
"""
BITS = 4
MASK = (1 << BITS) - 1


class Ring:
    """Variables for N lines.  'd_l' is called e_l (as in cert_uniform.json); s0 is 'sq'."""

    def __init__(self, N, masses=False):
        self.N = N
        names = ['k0', 'a0', 'd0', 'z3']
        for l in range(1, N + 1):
            names += ['k%d' % l, 'x%d' % l, 'y%d' % l, 'a%d' % l, 'w%d' % l, 'v%d' % l, 'e%d' % l]
        for l in range(1, N + 1):
            for m in range(l + 1, N + 1):
                names.append('t%d_%d' % (l, m))
        if masses:
            names += ['sq'] + ['s%d' % l for l in range(1, N + 1)]
        self.names = names
        self.pos = {n: i for i, n in enumerate(names)}
        self.masses = masses
        self.vtype = []
        self.vidx = []
        for n in names:
            if n.startswith('t'):
                l, m = n[1:].split('_')
                self.vtype.append('t')
                self.vidx.append((int(l), int(m)))
            elif n in ('k0', 'a0', 'd0', 'z3', 'sq'):
                self.vtype.append(n)
                self.vidx.append(())
            else:
                self.vtype.append(n[0])
                self.vidx.append((int(n[1:]),))

    def var(self, name):
        return {1 << (BITS * self.pos[name]): 1}

    def t(self, l, m):
        if l > m:
            l, m = m, l
        return self.var('t%d_%d' % (l, m))

    def decode(self, mono):
        """list of (variable position, exponent)"""
        out = []
        h = format(mono, 'x')[::-1] if mono else ''
        for i, ch in enumerate(h):
            if ch != '0':
                out.append((i, int(ch, 16)))
        return out

    def indices(self, mono):
        s = set()
        for i, e in self.decode(mono):
            s.update(self.vidx[i])
        return s

    def degree(self, mono):
        return sum(e for _, e in self.decode(mono))

    def pattern(self, mono):
        """relabel the index set of the monomial increasingly as 1..k"""
        dec = self.decode(mono)
        I = set()
        for i, e in dec:
            I.update(self.vidx[i])
        rel = {old: new for new, old in enumerate(sorted(I), start=1)}
        key = []
        for i, e in dec:
            key.append((self.vtype[i], tuple(sorted(rel[j] for j in self.vidx[i])), e))
        key.sort()
        return len(I), tuple(key)

    def mono_from(self, items):
        """items: list of (vtype, indices tuple, exponent) with indices within 1..N"""
        m = 0
        for vt, idx, e in items:
            if vt == 't':
                l, mm = sorted(idx)
                name = 't%d_%d' % (l, mm)
            elif vt in ('k0', 'a0', 'd0', 'z3', 'sq'):
                name = vt
            else:
                name = '%s%d' % (vt, idx[0])
            m += e << (BITS * self.pos[name])
        return m


def add(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def sc(c, p):
    return {k: c * v for k, v in p.items()} if c else {}


def sub(p, q):
    return add(p, sc(-1, q))


def mul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = k1 + k2
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v}


def mulmany(*ps):
    r = {0: 1}
    for p in ps:
        r = mul(r, p)
    return r


def ssum(ps):
    return add(*ps) if ps else {}


ONE = {0: 1}


def system(R):
    """The residuals P_r (left side minus right side) of the kappa-form, with t_lm for theta_lm.
    Returns dict label -> polynomial; labels ('C',l), ('At',0), ('At',l), ('L0',l), ('Lp',l),
    ('Le',l), ('D',0), ('D',l)."""
    N = R.N
    L = range(1, N + 1)
    V = R.var
    if R.masses:
        s0 = V('sq')
        s = {l: V('s%d' % l) for l in L}
    else:
        s0 = ONE
        s = {l: ONE for l in L}
    t = R.t
    k0, a0, d0, z3 = V('k0'), V('a0'), V('d0'), V('z3')
    k = {l: V('k%d' % l) for l in L}
    x = {l: V('x%d' % l) for l in L}
    y = {l: V('y%d' % l) for l in L}
    a = {l: V('a%d' % l) for l in L}
    w = {l: V('w%d' % l) for l in L}
    v = {l: V('v%d' % l) for l in L}
    d = {l: V('e%d' % l) for l in L}
    pairs = [(l, m) for l in L for m in L if l < m]
    # abbreviations of Section 4.7 / Proposition 4.18
    zeta0 = add(a0, d0)
    zeta = {l: add(ssum([mul(t(l, m), a[m]) for m in L if m != l]), d[l]) for l in L}
    eta = {l: add(z3, ssum([v[m] for m in L if m != l])) for l in L}
    xi = {l: add(y[l], ssum([mul(t(l, m), w[m]) for m in L if m != l])) for l in L}
    A0 = add(a0, sc(4, ssum([mul(s[l], x[l]) for l in L])),
             sc(4, ssum([mulmany(t(l, m), s[l], s[m]) for (l, m) in pairs])))
    A = {l: add(a[l], sc(4, mul(s0, w[l])), sc(4, mul(s[l], v[l])), sc(4, mul(s0, s[l]))) for l in L}
    H0 = add(z3, ssum([v[l] for l in L]), s0)
    H = {l: add(y[l], x[l], ssum([mul(t(l, m), add(w[m], s[m])) for m in L if m != l])) for l in L}
    sig0 = add(k0, sc(4, H0))
    sig = {l: add(k[l], sc(4, H[l])) for l in L}
    gam = {l: sc(4, mul(s0, add(x[l], y[l]))) for l in L}
    dlt = {l: sc(4, mul(s[l], xi[l])) for l in L}
    alp = {l: add(s0, v[l]) for l in L}
    bet = {l: add(x[l], ssum([mul(t(l, m), s[m]) for m in L if m != l])) for l in L}
    S = {l: add(zeta[l], sc(4, mul(alp[l], xi[l])), sc(4, mul(bet[l], eta[l])),
                sc(4, mul(alp[l], bet[l]))) for l in L}
    h3 = add(d0, sc(4, ssum([mul(w[m], add(x[m], y[m])) for m in L])),
             sc(4, ssum([mulmany(t(m, mm), w[m], w[mm]) for (m, mm) in pairs])))
    c0 = sc(4, mul(A0, sig0))
    cl = {l: sc(4, mul(A[l], sig[l])) for l in L}
    P = {}
    for l in L:
        P[('C', l)] = sub(mul(A0, sig0), mul(A[l], sig[l]))
    P[('At', 0)] = sub(mul(c0, s0), add(sc(16, mulmany(s0, s0, zeta0)),
                                        sc(16, mul(s0, ssum([mul(A[m], add(x[m], y[m])) for m in L]))),
                                        sc(4, ssum([mulmany(t(m, mm), A[m], A[mm]) for (m, mm) in pairs]))))
    for l in L:
        P[('At', l)] = sub(mul(cl[l], s[l]),
                           add(sc(16, mulmany(s[l], s[l], zeta[l])),
                               sc(16, mul(s[l], add(mul(A0, eta[l]), mul(A[l], xi[l])))),
                               sc(4, mul(A0, A[l]))))
        P[('L0', l)] = sub(mul(sig0, x[l]),
                           sub(S[l], ssum([mul(t(l, m), add(A[m], sc(4, mul(s[m], eta[m]))))
                                           for m in L if m != l])))
        P[('Lp', l)] = sub(mul(sig[l], w[l]),
                           add(h3, sc(4, ssum([mul(s[m], xi[m]) for m in L if m != l]))))
        P[('Le', l)] = sub(mul(sig[l], v[l]),
                           sub(sub(S[l], ssum([mul(t(l, m), A[m]) for m in L if m != l])),
                               sc(4, mul(s0, add(x[l], y[l])))))
    P[('D', 0)] = sub(mul(c0, z3),
                      sub(add(mulmany(sig0, sig0, a0),
                              sc(16, mul(sig0, ssum([mulmany(s[m], eta[m], x[m]) for m in L]))),
                              sc(64, ssum([mulmany(t(m, mm), s[m], s[mm], eta[m], eta[mm]) for (m, mm) in pairs]))),
                          sc(16, mulmany(s0, s0, zeta0))))
    for l in L:
        P[('D', l)] = sub(mul(cl[l], y[l]),
                          sub(add(mulmany(sig[l], sig[l], a[l]),
                                  sc(4, mul(sig[l], add(mul(gam[l], w[l]), mul(dlt[l], v[l])))),
                                  sc(4, mul(gam[l], dlt[l]))),
                              sc(16, ssum([mulmany(t(l, m), s[m], s[m], zeta[m]) for m in L if m != l]))))
    extras = dict(A0=A0, A=A, alp=alp, sig0=sig0, sig=sig, H0=H0, H=H, xi=xi, eta=eta, S=S, h3=h3,
                  zeta=zeta, s0=s0, s=s)
    return P, extras


def own(label):
    return set() if label[1] == 0 and label[0] in ('At', 'D') else {label[1]}
