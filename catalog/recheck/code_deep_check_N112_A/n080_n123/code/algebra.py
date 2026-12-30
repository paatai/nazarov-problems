# Curated by Paata Ivanisvili
"""Exact algebra (SYSTEM.md, Section 8): contraction classes, D_ijk(x) coefficients, trace polynomials of products of spherical Hessians,
Gram blocks of partial contractions (Specht decomposition by explicit highest vectors).
A linear form is a dict {coordinate: fmpq}. Coordinates:
 ('e',j) j=4,6,8,10,12 : |T_j|^2/a ;  ('t',(a,b,c)) sorted : triple contraction / a ;  ('q',(degs,edges)) : contraction of four tensors / a"""
import itertools, math, functools
from flint import fmpq

EDG = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def ell(j, n): return j*(j+n-2)
def rho(j, n): return fmpq(j*(j+n-2), 2*n)
def dj(n, j):
    p = fmpq(1)
    for i in range(j): p *= n+2*i
    return p
def rj(n, jmax=40):
    r = {0: fmpq(1)}
    for j in range(0, jmax, 2): r[j+2] = -r[j]*fmpq(j+1, j+n-1)
    return r

@ functools.lru_cache(maxsize=None)
def canon(degs, m):
    """canonical form of a multigraph on 4 vertices, degs tuple, m dict as tuple in EDG order"""
    M = [[0]*4 for _ in range(4)]
    for (a, b), c in zip(EDG, m): M[a][b] = M[b][a] = c
    for a in range(4): assert sum(M[a]) == degs[a], (degs, m)
    best = None
    for p in itertools.permutations(range(4)):
        d = tuple(degs[p[i]] for i in range(4))
        if list(d) != sorted(d): continue
        mm = tuple(M[p[a]][p[b]] for a, b in EDG)
        if best is None or (d, mm) > best: best = (d, mm)
    return best

def quad(degs, m):
    if min(m) < 0: return None
    return ('q', canon(tuple(degs), tuple(m)))

def tri(a, b, c):
    """triple contraction coordinate <T_a,T_b,T_c>/a or pair/zero"""
    s = sorted((a, b, c))
    if s[0] == 0:
        return {('e', s[1]): fmpq(1)} if s[1] == s[2] else {}
    if s[0] == 2 or s[2] > s[0]+s[1]: return {}
    return {('t', tuple(s)): fmpq(1)}

def add(f, g, c=1):
    for k, v in g.items():
        f[k] = f.get(k, 0)+v*c
    return f

@ functools.lru_cache(maxsize=None)
def Dcoef(i, j, k, n):
    """D_ijk(x)=sum_m O[m] x^{rho_m}; returns dict m-> linear form"""
    u, v = i-k, j-k
    if u < 0 or v < 0: return {}
    out = {}
    N = u+v
    top = tri(i, j, N)
    if top: out[N] = top
    if u > 0 and v > 0:
        low = Dcoef(i, j, k+1, n)
        for m, lf in low.items():
            c = fmpq(u*v)/(rho(N, n)-rho(m, n))
            out[m] = add(dict(out.get(m, {})), lf, c)
    return out

def Dat1(i, j, k, n):
    f = {}
    for m, lf in Dcoef(i, j, k, n).items(): add(f, lf)
    return f

# ---------- averages of products x_1^{p1}..x_k^{pk}, x_a=u_a.theta, u_a isotropic ------------
@ functools.lru_cache(maxsize=None)
def pairings(p):
    """list of (edges tuple, number of pairings) for the powers p (tuple of length 4), no internal pairs"""
    out = []
    s = sum(p)
    if s % 2: return out
    a, b, c, d = p
    for m01 in range(min(a, b)+1):
        for m02 in range(min(a-m01, c)+1):
            m03 = a-m01-m02
            if m03 > d: continue
            # remaining b-m01, c-m02, d-m03 on triangle
            x, y, z = b-m01, c-m02, d-m03
            t = x+y+z
            if t % 2: continue
            t //= 2
            m12, m13, m23 = t-z, t-y, t-x
            if min(m12, m13, m23) < 0: continue
            m = (m01, m02, m03, m12, m13, m23)
            cnt = 1
            for q in p: cnt *= math.factorial(q)
            for q in m: cnt //= math.factorial(q)
            out.append((m, cnt))
    return out

def trace_poly(js, n):
    """average over the sphere of tr(M_1...M_k), M_i=L_{j_i}(x_i^{j-2} v_i v_i^T - x_i^j/(j-1) Pi), returned as {edges: coefficient} (normalised contraction values)"""
    k = len(js)
    r = rj(n, 14)
    pref = fmpq(1)
    # L_j=r_j d_j/(n^{j/2}(j-2)!)
    for j in js: pref *= r[j]*dj(n, j)/(fmpq(n)**(j//2)*math.factorial(j-2))
    poly = {}  # key: (powers x (4), edges g (6)) -> coef
    eidx = {}
    for t, (a, b) in enumerate(EDG): eidx[(a, b)] = eidx[(b, a)] = t
    for S in itertools.product((0, 1), repeat=k):
        sel = [i for i in range(k) if S[i]]
        base = [0]*4; c = fmpq(1)
        for i in range(k):
            if S[i]: base[i] += js[i]-2
            else: base[i] += js[i]; c *= fmpq(-1, js[i]-1)
        terms = {(tuple(base), (0,)*6): c}
        if not sel: terms = {key: v*(n-1) for key, v in terms.items()}
        else:
            cyc = [(sel[t], sel[(t+1) % len(sel)]) for t in range(len(sel))]
            for a, b in cyc:
                new = {}
                for (px, ge), v in terms.items():
                    if a != b:
                        g2 = list(ge); g2[eidx[(a, b)]] += 1
                        key = (px, tuple(g2)); new[key] = new.get(key, 0)+v
                    p2 = list(px); p2[a] += 1; p2[b] += 1
                    key = (tuple(p2), ge); new[key] = new.get(key, 0)-v
                terms = new
        for key, v in terms.items(): poly[key] = poly.get(key, 0)+v
    out = {}
    for (px, ge), v in poly.items():
        if v == 0: continue
        s = sum(px)//2; den = dj(n, s)
        for m, cnt in pairings(px):
            mm = tuple(a+b for a, b in zip(m, ge))
            out[mm] = out.get(mm, 0)+v*cnt/den
    return {m: v*pref for m, v in out.items() if v != 0}

@ functools.lru_cache(maxsize=None)
def trace_form(js, n):
    """linear form (divided by a) of <tr D_{j1} D_{j2} ...>"""
    f = {}
    for m, v in trace_poly(js, n).items():
        k = len(js)
        if k == 2:
            assert m[0] == js[0] == js[1]
            add(f, {('e', js[0]): fmpq(1)}, v)
        elif k == 3: add(f, tri(*js), v)
        else: add(f, {quad(js, m): fmpq(1)}, v)
    return f

# ---------- partial contractions ------------
def hvec(m, a, k):
    """highest-type vector w_k^a on subsets of size a: antisymmetric in (0 1),(2 3)..., k pairs"""
    out = []
    rest = list(range(2*k, m))
    for ch in itertools.product((0, 1), repeat=k):
        base = [2*i+c for i, c in enumerate(ch)]; sg = (-1)**sum(ch)
        for R in itertools.combinations(rest, a-k): out.append((frozenset(base+list(R)), sg))
    return out

def contraction_block(m, k, types, n=None, withT=None):
    """types: list of (i,j,c): T_i contracted with T_j over c slots, first factor carries a=i-c slots, second j-c slots.
    returns matrix of linear forms (list of lists), rows types (+T_m when k=0 and withT)"""
    vec = {}
    ty = []
    for t in types:
        i, j, c = t; a = i-c; b = j-c
        assert a+b == m
        if k > min(a, b): continue
        if i == j and a == b and k % 2 == 1: continue
        vec[t] = hvec(m, a, k); ty.append(t)
    R = len(ty)+(1 if (withT and k == 0) else 0)
    M = [[{} for _ in range(R)] for _ in range(R)]
    for x, t in enumerate(ty):
        for y, s in enumerate(ty):
            if y < x: continue
            # use one representative of A orbit when k=0
            cnt = {}
            VA = vec[t]
            for A, sa in (VA[:1] if k == 0 else VA):
                for B, sb in vec[s]:
                    o = len(A & B); cnt[o] = cnt.get(o, 0)+sa*sb
            mult = len(VA) if k == 0 else 1
            i, j, c = t; i2, j2, c2 = s; a = i-c; b = i2-c2
            f = {}
            for o, w in cnt.items():
                if w == 0: continue
                # vertices: 0=T_i,1=T_j,2=T_i2,3=T_j2
                e = (c, o, a-o, b-o, (m-a)-(b-o), c2)
                add(f, {quad((i, j, i2, j2), e): fmpq(1)}, w*mult)
            M[x][y] = f; M[y][x] = f
    if withT and k == 0:
        z = R-1
        for x, t in enumerate(ty):
            f = {}
            add(f, tri(t[0], t[1], m), len(vec[t]))
            M[x][z] = f; M[z][x] = f
        M[z][z] = {('e', m): fmpq(1)}
    return ty, M
