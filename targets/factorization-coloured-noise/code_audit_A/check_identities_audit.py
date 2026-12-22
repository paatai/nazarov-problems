# Exact tests (finite sums, double precision) of the two-replica identity (3.5) and of the renewal formula (3.6) of constructor_A.md,
# and of Lemma M3, the types of the free weights and (3.3) of constructor_A2.md. Written independently of code_A/.
import itertools, math
import numpy as np
rng = np.random.default_rng(20261222)

def intervals_families(N):
    """all families of disjoint intervals J_1<...<J_m in [1,N]"""
    out = []
    def rec(start, cur):
        out.append(list(cur))
        for a in range(start, N + 1):
            for b in range(a, N + 1):
                cur.append((a, b)); rec(b + 1, cur); cur.pop()
    rec(1, [])
    return out

def gaps(fam, N):
    g, p = [], 1
    for a, b in fam:
        g.append((p, a - 1)); p = b + 1
    g.append((p, N))
    return g

def compositions(a, b):
    if a > b: yield []; return
    for c in range(a, b + 1):
        for r in compositions(c + 1, b): yield [(a, c)] + r

def subsets(s):
    s = list(s)
    for r in range(len(s) + 1):
        for c in itertools.combinations(s, r): yield c

# ---------------------------------------------------------------- class F
def test_F(N, q=3):
    # noise U_1..U_{N+1} i.i.d. on {0..q-1} with random law; E_k is a positive function of (U_k,U_{k+1}); blocks j,k with |j-k|>=2 are independent
    P = rng.random(q); P /= P.sum()
    pres = [rng.random(N) < 0.8 for _ in range(2)]
    if rng.random() < 0.5: pres[0][:] = True
    F = [[np.exp(rng.normal(size=(q, q))) if pres[r][k] else np.ones((q, q)) for k in range(N)] for r in range(2)]
    def mean(tabs):                      # tabs: dict k -> (q,q) array, mean of the product over the noise
        v = P.copy()
        for k in range(N):
            v = (v @ tabs[k] if k in tabs else np.full(q, v.sum())) * P
        return v.sum()
    phi = [[mean({k: F[r][k]}) for k in range(N)] for r in range(2)]
    eta = [[F[r][k] / phi[r][k] - 1 for k in range(N)] for r in range(2)]
    def m2(S, Sp):
        t = {}
        for k in S: t[k - 1] = t.get(k - 1, 1) * eta[0][k - 1]
        for k in Sp: t[k - 1] = t.get(k - 1, 1) * eta[1][k - 1]
        return mean(t) if t else 1.0
    def D(a, b):                         # sum over S u S' = [a,b] of the covariances
        if a > b: return 0.0
        I = range(a, b + 1); s = 0.0
        for c in itertools.product((0, 1, 2), repeat=b - a + 1):
            S = [k for k, x in zip(I, c) if x != 1]; Sp = [k for k, x in zip(I, c) if x != 0]
            s += m2(S, Sp) - m2(S, ()) * m2((), Sp)
        return s
    def pp(a, b): return math.prod(phi[0][k - 1] * phi[1][k - 1] for k in range(a, b + 1))
    frakD = {(a, b): pp(a, b) * (D(a, b - 1) + (D(a, b) if b == N else 0)) for a in range(1, N + 1) for b in range(a, N + 1)}
    def A(r, a, b):
        if a > b: return 1.0
        if b < N: return phi[r][b - 1] * mean({k - 1: F[r][k - 1] for k in range(a, b)})
        return mean({k - 1: F[r][k - 1] for k in range(a, b + 1)})
    lhs = mean({k: F[0][k] * F[1][k] for k in range(N)})
    rhs = sum(math.prod(frakD[J] for J in fam) * math.prod(A(0, *G) * A(1, *G) for G in gaps(fam, N)) for fam in intervals_families(N))
    # (3.6) for the first replica
    def w(a, b, end):
        ph = math.prod(phi[0][k - 1] for k in range(a, b + 1))
        if a == b: return ph if not end else 0.0
        return ph * m2(range(a, b + 1) if end else range(a, b), ())
    e36 = 0.0
    for a in range(1, N + 1):
        for b in range(a, N + 1):
            s = 0.0
            for comp in compositions(a, b):
                t = math.prod(w(x, y, False) for x, y in comp)
                s += t
                if b == N: s += math.prod(w(x, y, False) for x, y in comp[:-1]) * w(*comp[-1], True)
            e36 = max(e36, abs(s / A(0, a, b) - 1))
    absent = max([abs(frakD[J]) for J in frakD if not pres[0][J[0]-1:J[1]].any() or not pres[1][J[0]-1:J[1]].any()], default=0.0)
    return abs(rhs / lhs - 1), e36, absent, abs(lhs / (A(0, 1, N) * A(1, 1, N)) - 1)

# ---------------------------------------------------------------- class G
def test_G(N):
    M = rng.normal(size=(2 * N, 2 * N + 1)) * 0.5; Cov = M @ M.T / N          # (X_1..X_N,X'_1..X'_N) = beta * integrals over the blocks
    pres = np.concatenate([rng.random(N) < 0.8, rng.random(N) < 0.8]); Cov = Cov * np.outer(pres, pres)
    c = lambda r, j, rr, k: Cov[r * N + j - 1, rr * N + k - 1]
    phi = [[math.exp(c(r, k, r, k) / 2) for k in range(1, N + 1)] for r in range(2)]
    def edges(a, b, cross):
        E = [(j, k, math.exp(c(r, j, r, k)) - 1, False) for r in range(2) for j in range(a, b + 1) for k in range(j + 1, b + 1)]
        if cross: E += [(min(j, k), max(j, k), math.exp(c(0, j, 1, k)) - 1, True) for j in range(a, b + 1) for k in range(a, b + 1)]
        return E
    def irr_brute(a, b, only_with_cross):
        E = edges(a, b, True); s = 0.0; full = (1 << (b - a)) - 1
        cov = [sum(1 << (i - a) for i in range(e[0], e[1])) for e in E]
        def rec(i, mask, w, cr):
            nonlocal s
            if i == len(E):
                if mask == full and (cr or not only_with_cross): s += w
                return
            rec(i + 1, mask, w, cr); rec(i + 1, mask | cov[i], w * E[i][2], cr or E[i][3])
        rec(0, 0, 1.0, False); return s
    def full(a, b, cross): return math.prod(1 + e[2] for e in edges(a, b, cross))
    memo = {}
    def irr(a, b, cross):                # irreducible sums by the recursion full = sum over compositions of products of irreducible sums
        if (a, b, cross) not in memo:
            memo[a, b, cross] = full(a, b, cross) - sum(math.prod(irr(x, y, cross) for x, y in comp) for comp in compositions(a, b) if len(comp) > 1)
        return memo[a, b, cross]
    pp = lambda a, b: math.prod(phi[0][k - 1] * phi[1][k - 1] for k in range(a, b + 1))
    frakD = {(a, b): pp(a, b) * (irr(a, b, True) - irr(a, b, False)) for a in range(1, N + 1) for b in range(a, N + 1)}
    br = max(abs(irr_brute(a, b, True) * pp(a, b) - frakD[a, b]) for a, b in frakD if b - a <= 2)
    A = lambda r, a, b: math.exp(sum(c(r, j, r, k) for j in range(a, b + 1) for k in range(a, b + 1)) / 2) if a <= b else 1.0
    lhs = math.exp(Cov.sum() / 2)
    rhs = sum(math.prod(frakD[J] for J in fam) * math.prod(A(0, *G) * A(1, *G) for G in gaps(fam, N)) for fam in intervals_families(N))
    return abs(rhs / lhs - 1), br

# ---------------------------------------------------------------- class M
def test_M(N, imax=1, q=2):
    # slices W_j, j=1-imax-2..N+imax+2, i.i.d.; the atom (k,i) is a positive function of the slices in J_(k,i)=[k-1-i,k+1+i] (h>1 would allow asymmetric supports, tested too)
    lo, hi = -imax - 1, N + imax + 2; ns = hi - lo + 1
    P = rng.random(q); P /= P.sum()
    pres = [rng.random(N) < 0.85 for _ in range(2)]
    ext = [(1 + i + int(rng.integers(0, 2)) * (i > 0) * 0, 1 + i) for i in range(imax + 1)]
    atoms = [(k, i) for k in range(1, N + 1) for i in range(imax + 1)]
    J = {(k, i): (k - ext[i][0], k + ext[i][1]) for k, i in atoms}
    shape = [q] * ns; W = np.ones(shape)
    for s in range(ns): W = W * P.reshape([-1 if t == s else 1 for t in range(ns)])
    mean = lambda T: float((W * T).sum())
    E, phi, eta = [{}, {}], [{}, {}], [{}, {}]
    for r in range(2):
        for al in atoms:
            a, b = J[al]; sh = [q if a <= s + lo <= b else 1 for s in range(ns)]
            E[r][al] = np.exp(0.6 * rng.normal(size=sh)) if pres[r][al[0] - 1] else np.ones([1] * ns)
            phi[r][al] = mean(np.broadcast_to(E[r][al], shape)); eta[r][al] = E[r][al] / phi[r][al] - 1
    tr = {al: (max(1, J[al][0]), min(N, J[al][1])) for al in atoms}
    calA = lambda a, b: [al for al in atoms if a <= tr[al][0] and tr[al][1] <= b]
    cache = {}
    def m2(S, Sp):
        key = (tuple(S), tuple(Sp))
        if key not in cache:
            T = np.ones(shape)
            for al in S: T = T * eta[0][al]
            for al in Sp: T = T * eta[1][al]
            cache[key] = mean(T)
        return cache[key]
    phik = [[math.prod(phi[r][k, i] for i in range(imax + 1)) for k in range(1, N + 1)] for r in range(2)]
    pp = lambda a, b: math.prod(phik[0][k - 1] * phik[1][k - 1] for k in range(a, b + 1))
    def irreducible(al_list, a, b): return all(any(tr[al][0] <= i and i + 1 <= tr[al][1] for al in al_list) for i in range(a, b))
    def Dj(a, b):
        AA = calA(a, b); s = 0.0
        for S in subsets(AA):
            for Sp in subsets(AA):
                if irreducible(S + Sp, a, b): s += m2(S, Sp) - m2(S, ()) * m2((), Sp)
        return pp(a, b) * s
    frakD = {(a, b): Dj(a, b) for a in range(1, N + 1) for b in range(a, N + 1)}
    def A(r, a, b):
        if a > b: return 1.0
        T = np.ones(shape)
        for al in calA(a, b): T = T * (1 + eta[r][al])
        return math.prod(phik[r][k - 1] for k in range(a, b + 1)) * mean(T)
    T = np.ones(shape)
    for al in atoms: T = T * E[0][al] * E[1][al]
    lhs = mean(T)
    rhs = sum(math.prod(frakD[J_] for J_ in fam) * math.prod(A(0, *G) * A(1, *G) for G in gaps(fam, N)) for fam in intervals_families(N))
    single = max(abs(frakD[a, a]) for a in range(1, N + 1))
    def w(a, b):
        ph = math.prod(phik[0][k - 1] for k in range(a, b + 1))
        return ph if a == b else ph * sum(m2(S, ()) for S in subsets(calA(a, b)) if irreducible(S, a, b))
    e36 = max(abs(sum(math.prod(w(x, y) for x, y in comp) for comp in compositions(a, b)) / A(0, a, b) - 1) for a in range(1, N + 1) for b in range(a, N + 1))
    return abs(rhs / lhs - 1), single, e36

if __name__ == "__main__":
    r = np.array([test_F(N) for N in (1, 2, 3, 4, 5, 6) for _ in range(6)])
    print("class F: max rel. error of (3.5): %.1e, of (3.6): %.1e; max |D_J| with an absent replica: %.1e; size of the effect |<EE'>/<E><E'>-1|: %.2f" % tuple(r.max(0)))
    r = np.array([test_G(N) for N in (1, 2, 3, 4, 5, 6) for _ in range(6)])
    print("class G: max rel. error of (3.5): %.1e; recursion against direct enumeration (|J|<=3): %.1e" % tuple(r.max(0)))
    r = np.array([test_M(N) for N in (2, 3) for _ in range(4)])
    print("class M: max rel. error of Lemma M3: %.1e; |D_J| for |J|=1: %.1e; composition formula: %.1e" % tuple(r.max(0)))
