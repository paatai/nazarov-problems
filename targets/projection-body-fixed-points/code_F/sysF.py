"""(P_n) matching system (constructor_E.md, section 1; D's seven families in kappa-form) as sparse integer polynomials.

N = n - 1 lines p_l on E_3.  The parameters theta_lm and the masses sq, s_l may be numbers or variables:
  theta = 'vars'   : six (N(N-1)/2) independent variables t12, t13, ...   (no Ptolemy relation imposed)
  theta = 'ABC'    : Klein normal form, variables A, B, C (Theta_12 = Theta_34 = A, Theta_13 = Theta_24 = B,
                     Theta_14 = Theta_23 = C), N = 4 only
  theta = 'u'      : Klein normal form with A = u^2 + 2u, B = u^2 + 2u + 2, C = 2u + 2 (variable u), N = 4 only
  theta = matrix   : N x N integer matrix
  masses = 'vars' or a tuple (sq, s1, ..., sN) of integers.
Polynomials are dicts {exponent tuple: int} over the variable list VARS returned by build().
"""
import itertools

BODY_BASE = ['k0', 'k', 'a0', 'd0', 'x', 'y', 'z3', 'a', 'w', 'v', 'e']


def body_names(N):
    out = []
    for b in BODY_BASE:
        if b in ('k0', 'a0', 'd0', 'z3'):
            out.append(b)
        else:
            out += [f'{b}{l+1}' for l in range(N)]
    return out


def theta_names(N):
    return [f't{l+1}{m+1}' for l in range(N) for m in range(l + 1, N)]


class R:
    """Polynomial ring helper over a fixed variable list."""

    def __init__(self, names):
        self.names = list(names)
        self.nv = len(names)
        self.idx = {v: i for i, v in enumerate(names)}

    def const(self, c):
        return {(0,) * self.nv: c} if c else {}

    def var(self, name):
        e = [0] * self.nv
        e[self.idx[name]] = 1
        return {tuple(e): 1}


def padd(*ps):
    r = {}
    for p in ps:
        for m, c in p.items():
            v = r.get(m, 0) + c
            if v:
                r[m] = v
            else:
                r.pop(m, None)
    return r


def pscale(p, c):
    return {m: c * v for m, v in p.items()} if c else {}


def psub(p, q):
    return padd(p, pscale(q, -1))


def pmul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return {m: c for m, c in r.items() if c}


def psum(ps):
    return padd(*ps) if ps else {}


def build(N, theta='vars', masses='vars'):
    names = body_names(N)
    if masses == 'vars':
        names += ['sq'] + [f's{l+1}' for l in range(N)]
    if theta == 'vars':
        names += theta_names(N)
    elif theta == 'ABC':
        names += ['A', 'B', 'C']
    elif theta == 'u':
        names += ['u']
    ring = R(names)
    X = ring.var
    L = range(N)
    if masses == 'vars':
        sq = X('sq')
        s = [X(f's{l+1}') for l in L]
    else:
        sq = ring.const(masses[0])
        s = [ring.const(masses[1 + l]) for l in L]
    if theta == 'vars':
        T = [[None] * N for _ in L]
        for l in L:
            for m in L:
                if l != m:
                    T[l][m] = X(f't{min(l, m)+1}{max(l, m)+1}')
    elif theta in ('ABC', 'u'):
        assert N == 4
        if theta == 'ABC':
            Ae, Be, Ce = X('A'), X('B'), X('C')
        else:
            uu = X('u')
            u2 = pmul(uu, uu)
            Ae = padd(u2, pscale(uu, 2))
            Be = padd(u2, pscale(uu, 2), ring.const(2))
            Ce = padd(pscale(uu, 2), ring.const(2))
        M = [[None, Ae, Be, Ce], [Ae, None, Ce, Be], [Be, Ce, None, Ae], [Ce, Be, Ae, None]]
        T = M
    else:
        T = [[ring.const(theta[l][m]) if l != m else None for m in L] for l in L]
    k0, a0, d0, z3 = X('k0'), X('a0'), X('d0'), X('z3')
    k = [X(f'k{l+1}') for l in L]
    x = [X(f'x{l+1}') for l in L]
    y = [X(f'y{l+1}') for l in L]
    a = [X(f'a{l+1}') for l in L]
    w = [X(f'w{l+1}') for l in L]
    v = [X(f'v{l+1}') for l in L]
    e = [X(f'e{l+1}') for l in L]
    oth = lambda l: [m for m in L if m != l]  # noqa: E731
    pairs = [(l, m) for l in L for m in L if l < m]
    c4 = lambda p: pscale(p, 4)  # noqa: E731
    zeta0 = padd(a0, d0)
    zeta = [padd(psum([pmul(T[l][m], a[m]) for m in oth(l)]), e[l]) for l in L]
    eta = [padd(z3, psum([v[m] for m in oth(l)])) for l in L]
    xi = [padd(y[l], psum([pmul(T[l][m], w[m]) for m in oth(l)])) for l in L]
    A0 = padd(a0, c4(psum([pmul(s[l], x[l]) for l in L])), c4(psum([pmul(T[l][m], pmul(s[l], s[m])) for l, m in pairs])))
    A = [padd(a[l], c4(pmul(sq, w[l])), c4(pmul(s[l], v[l])), c4(pmul(sq, s[l]))) for l in L]
    H0 = padd(z3, psum(v), sq)
    H = [padd(y[l], x[l], psum([pmul(T[l][m], padd(w[m], s[m])) for m in oth(l)])) for l in L]
    sg0 = padd(k0, c4(H0))
    sg = [padd(k[l], c4(H[l])) for l in L]
    cc0 = c4(pmul(A0, sg0))
    cc = [c4(pmul(A[l], sg[l])) for l in L]
    al = [padd(sq, v[l]) for l in L]
    be = [padd(x[l], psum([pmul(T[l][m], s[m]) for m in oth(l)])) for l in L]
    Sh = [padd(zeta[l], c4(pmul(al[l], xi[l])), c4(pmul(be[l], eta[l])), c4(pmul(al[l], be[l]))) for l in L]
    hW3 = padd(d0, c4(psum([pmul(w[m], padd(y[m], x[m])) for m in L])),
               c4(psum([pmul(T[l][m], pmul(w[l], w[m])) for l, m in pairs])))
    P = {}
    for l in L:
        P[f'C{l+1}'] = psub(pmul(A0, sg0), pmul(A[l], sg[l]))
    P['At0'] = psub(pmul(cc0, sq), padd(pscale(pmul(pmul(sq, sq), zeta0), 16),
                                        pscale(pmul(sq, psum([pmul(A[l], padd(y[l], x[l])) for l in L])), 16),
                                        c4(psum([pmul(T[l][m], pmul(A[l], A[m])) for l, m in pairs]))))
    for l in L:
        P[f'At{l+1}'] = psub(pmul(cc[l], s[l]),
                             padd(pscale(pmul(pmul(s[l], s[l]), zeta[l]), 16),
                                  pscale(pmul(s[l], padd(pmul(A0, eta[l]), pmul(A[l], xi[l]))), 16),
                                  c4(pmul(A0, A[l]))))
    for l in L:
        P[f'L0_{l+1}'] = psub(pmul(sg0, x[l]),
                              psub(Sh[l], psum([pmul(T[l][m], padd(A[m], c4(pmul(s[m], eta[m])))) for m in oth(l)])))
    for l in L:
        P[f'Lp{l+1}'] = psub(pmul(sg[l], w[l]), padd(hW3, c4(psum([pmul(s[m], xi[m]) for m in oth(l)]))))
    for l in L:
        P[f'Le{l+1}'] = psub(pmul(sg[l], v[l]),
                             psub(psub(Sh[l], psum([pmul(T[l][m], A[m]) for m in oth(l)])),
                                  c4(pmul(sq, padd(y[l], x[l])))))
    P['D0'] = psub(pmul(cc0, z3),
                   psub(padd(pmul(pmul(sg0, sg0), a0),
                             pscale(pmul(sg0, psum([pmul(s[m], pmul(eta[m], x[m])) for m in L])), 16),
                             pscale(psum([pmul(T[l][m], pmul(pmul(s[l], s[m]), pmul(eta[l], eta[m]))) for l, m in pairs]),
                                    64)),
                        pscale(pmul(pmul(sq, sq), zeta0), 16)))
    for l in L:
        gam = c4(pmul(sq, padd(y[l], x[l])))
        dlt = c4(pmul(s[l], xi[l]))
        P[f'D{l+1}'] = psub(pmul(cc[l], y[l]),
                            psub(padd(pmul(pmul(sg[l], sg[l]), a[l]),
                                      c4(pmul(sg[l], padd(pmul(gam, w[l]), pmul(dlt, v[l])))),
                                      c4(pmul(gam, dlt))),
                                 pscale(psum([pmul(T[m][l], pmul(pmul(s[m], s[m]), zeta[m])) for m in oth(l)]), 16)))
    return P, ring


def index_perm_maps(N, names, pi):
    """Variable permutation (list g: variable i -> g[i]) and residual-name map induced by the index permutation pi.
    theta variables t_lm map to t_{pi(l) pi(m)}; A, B, C are permuted according to the action on pairs of opposite edges."""
    idx = {v: i for i, v in enumerate(names)}
    g = list(range(len(names)))
    for i, nm in enumerate(names):
        if nm in ('k0', 'a0', 'd0', 'z3', 'sq', 'u'):
            continue
        if nm[0] == 't' and len(nm) == 3:
            l, m = int(nm[1]) - 1, int(nm[2]) - 1
            l2, m2 = sorted((pi[l], pi[m]))
            g[i] = idx[f't{l2+1}{m2+1}']
        elif nm in ('A', 'B', 'C'):
            rep = {'A': (0, 1), 'B': (0, 2), 'C': (0, 3)}[nm]
            l2, m2 = sorted((pi[rep[0]], pi[rep[1]]))
            pair = {(0, 1): 'A', (2, 3): 'A', (0, 2): 'B', (1, 3): 'B', (0, 3): 'C', (1, 2): 'C'}[(l2, m2)]
            g[i] = idx[pair]
        else:
            base, l = nm[:-1], int(nm[-1]) - 1
            g[i] = idx[f'{base}{pi[l]+1}']
    return g


def res_name_map(N, pi):
    out = {}
    for l in range(N):
        for b in ('C', 'At', 'L0_', 'Lp', 'Le', 'D'):
            out[f'{b}{l+1}'] = f'{b}{pi[l]+1}'
    out['At0'] = 'At0'
    out['D0'] = 'D0'
    return out


def permute_poly(p, g):
    out = {}
    for m, c in p.items():
        e = [0] * len(m)
        for i, ex in enumerate(m):
            if ex:
                e[g[i]] += ex
        out[tuple(e)] = c
    return out


def check_equivariance(P, names, N, group):
    for pi in group:
        g = index_perm_maps(N, names, pi)
        rm = res_name_map(N, pi)
        for nm, p in P.items():
            if permute_poly(p, g) != P[rm[nm]]:
                return False
    return True


S4 = list(itertools.permutations(range(4)))
V4 = [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]
