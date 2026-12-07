"""Referee 2, independent check of Remark 6.5 (written before reading the paper's Remark 6.5 or its code).

Builds the split tree T_t(m,k) of Section 6.1 move by move from Definition 2.1, realizes it as a relaxed pair (f, G) by the
referee's own concatenation (at a node (x,y) with move (a,b) and child s with Y_s = sqrt(a^2+(y+sb)^2) > 0:
f(s,x') = f_s(x'), G_1 = s a G_0^s / Y_s, G_0 = (y+sb) G_0^s / Y_s, G_{j+1}(s,x') = G_j^s(x'); if Y_s = 0: G_1 = 0, G_0 = G_0^s),
and checks every constraint in exact arithmetic (sympy), then computes the cube and dyadic values of the same f.
Run: taskset -c 0 python3 relaxed_tree.py
"""
import itertools
import sympy as sp

def build_tree(m, k, t=sp.Integer(1)):
    """Return depth N and a function move(prefix, state) -> (a, b) following Section 6.1."""
    N = 1 + (m - 1) * (k + 1)
    alpha = [None] + [sp.Integer(2) ** (k * (j - 1)) for j in range(1, m + 1)]
    # schedule: position 0 dyadic (round 1); then for j=1..m-1: k splits, one dyadic with a = t*alpha[j+1]
    sched = [("dyadic", t * alpha[1])]
    for j in range(1, m):
        sched += [("split", None)] * k
        sched += [("dyadic", t * alpha[j + 1])]
    assert len(sched) == N

    def move(prefix, state):
        x, y = state
        # alive iff no split in the past had sign -1
        alive = all(not (sched[i][0] == "split" and prefix[i] == -1) for i in range(len(prefix)))
        if not alive:
            return (sp.Integer(0), sp.Integer(0))
        kind, a = sched[len(prefix)]
        if kind == "dyadic":
            return (a, sp.Integer(0))
        return (sp.Integer(0), y)  # split (a,b) = (0,y)
    return N, move

def states(N, move, x0=sp.Integer(0), y0=sp.Integer(0)):
    """All states (X_k, Y_k) on prefixes, Definition 2.1."""
    st = {(): (x0, y0)}
    mv = {}
    for kk in range(N):
        for pre in itertools.product((1, -1), repeat=kk):
            x, y = st[pre]
            a, b = move(pre, (x, y))
            mv[pre] = (a, b)
            for e in (1, -1):
                st[pre + (e,)] = (x + e * a, sp.sqrt(a ** 2 + (y + e * b) ** 2))
    return st, mv

def relaxed_pair(N, st, mv):
    """Return dicts f[eps], G[eps] = tuple(G_0..G_N) built bottom-up by the referee's concatenation."""
    pair = {}
    for pre in itertools.product((1, -1), repeat=N):  # leaves: dimension-0 pairs
        X, Y = st[pre]
        pair[pre] = ({(): X}, {(): (Y,)})
    for kk in range(N - 1, -1, -1):
        for pre in itertools.product((1, -1), repeat=kk):
            x, y = st[pre]
            a, b = mv[pre]
            fnew, Gnew = {}, {}
            for s in (1, -1):
                fs, Gs = pair[pre + (s,)]
                Ys = st[pre + (s,)][1]
                for suf, val in fs.items():
                    g = Gs[suf]
                    if Ys == 0:
                        assert a == 0 and sp.simplify(y + s * b) == 0
                        G0, G1 = g[0], sp.Integer(0)
                    else:
                        G0 = sp.nsimplify(sp.radsimp((y + s * b) * g[0] / Ys))
                        G1 = sp.nsimplify(sp.radsimp(s * a * g[0] / Ys))
                    fnew[(s,) + suf] = val
                    Gnew[(s,) + suf] = (G0, G1) + tuple(g[1:])
            pair[pre] = (fnew, Gnew)
            for s in (1, -1):
                del pair[pre + (s,)]
    return pair[()]

def cond_exp(h, N, j):
    """E[h | F_j]: average over coordinates j+1..N (1-based); returns dict on full points."""
    out = {}
    for eps in itertools.product((1, -1), repeat=N):
        pre = eps[:j]
        vals = [h[pre + suf] for suf in itertools.product((1, -1), repeat=N - j)]
        out[eps] = sum(vals) / sp.Integer(len(vals))
    return out

def flip(eps, j):
    e = list(eps); e[j - 1] = -e[j - 1]; return tuple(e)

def main(m=4, k=2):
    N, move = build_tree(m, k)
    st, mv = states(N, move)
    f, G = relaxed_pair(N, st, mv)
    pts = list(itertools.product((1, -1), repeat=N))
    P = sp.Integer(2) ** N
    E = lambda h: sum(h[e] for e in pts) / P
    # f equals X_N; |G| equals Y_N
    assert all(f[e] == st[e][0] for e in pts)
    normG = {e: sp.sqrt(sum(c ** 2 for c in G[e])) for e in pts}
    assert all(sp.simplify(normG[e] - st[e][1]) == 0 for e in pts)
    # relaxed constraints
    for j in range(1, N + 1):
        dj = {e: (f[e] - f[flip(e, j)]) / 2 for e in pts}
        Gj = {e: G[e][j] for e in pts}
        A, B = cond_exp(Gj, N, j), cond_exp(dj, N, j)
        assert all(sp.simplify(A[e] - B[e]) == 0 for e in pts), j
    G0 = {e: G[e][0] for e in pts}
    print("N =", N, " dimension of relaxed pair =", len(G[pts[0]]) - 1)
    print("E f =", E(f), "; G_0 identically zero:", all(G0[e] == 0 for e in pts))
    Eabsf = E({e: abs(f[e]) for e in pts}); EG = sp.nsimplify(sp.simplify(E(normG)))
    print("E|f| =", Eabsf, " E|G| =", EG, " max|f| =", max(abs(f[e]) for e in pts))
    Lam = sp.Symbol("Lambda")
    print("relaxed value E|f| - Lambda E|G| =", sp.simplify(Eabsf - Lam * EG))
    # cube gradient of the same f
    grad = {e: sp.sqrt(sum(((f[e] - f[flip(e, j)]) / 2) ** 2 for j in range(1, N + 1))) for e in pts}
    Egrad = sum(sp.N(grad[e], 30) for e in pts) / P
    print("E|grad f| =", sp.N(Egrad, 15), "  cube value at Lambda=pi/2:", sp.N(Eabsf - sp.pi / 2 * Egrad, 12))
    # dyadic square function of f
    Sq = {}
    cond = {jj: cond_exp(f, N, jj) for jj in range(0, N + 1)}
    for e in pts:
        Sq[e] = sp.sqrt(sum((cond[jj][e] - cond[jj - 1][e]) ** 2 for jj in range(1, N + 1)))
    ES = sum(sp.N(Sq[e], 30) for e in pts) / P
    print("E S(f) =", sp.N(ES, 15), "  dyadic value at Lambda=pi/2:", sp.N(Eabsf - sp.pi / 2 * ES, 12))
    # tree value via Lemma 6.1 formula
    print("Lemma 6.1 formula (t=1):", sp.Rational((m - 1) * (2 ** k - 1), 2 ** k) + 1, "- Lambda*sqrt(%d)" % m)

if __name__ == "__main__":
    main()
