# Curated by Paata Ivanisvili
"""SECOND, INDEPENDENT verifier of the certificates for the fifth Busemann-Petty problem in dimension n >= 14 (covariance position alone).
It shares with the first verifier only the data files n<n>_certs.jsonl, n<n>_pre.jsonl, n<n>_state.json (plain or compressed: .xz).  See README.md.
usage:   python3 verify2_cov.py [-d DATADIR] n [n ...]                 one line per dimension:  'n=.. OK2 ...'  if everything is proved, otherwise 'n=.. NOT VERIFIED: reason'
         python3 verify2_cov.py [-d DATADIR] all n1 n2 [log.txt]       all dimensions n1..n2 for which there are data, lines also appended to log.txt, summary at the end
         python3 verify2_cov.py -selftest [n [beta ...]]               numerical test of every inequality (three parts) on explicit bodies (selftest2.py, needs numpy)
DATADIR: default data/ or ../data/ beside this program, else data/ or the current folder.  Needs python-flint; numpy only for the choice of auxiliary numbers that are then tested exactly.
"OK2" for n means: every K = -K in R^n with h_K(u) vol_(n-1)(K cap u^perp) constant is an ellipsoid (with the theorems named in README.md).

SETTING.  K=-K in R^n, m=n-1, C_K = s^2 Id, h Funk(rho^m) = 1;  x = 1/rho, f = rho^m, y = 1/h = Funk f, g = rho^(n+2), q = rho^n,
D = rho^(n+4)/v^2, t = Lap y, Y = Pi_2 f;  <f>=<y>=iota, <q>=1/C, <g>=s^2/C, Pi_2 g = 0.  Box: L<=C<=H, u<=s<=v, iota in an interval.
METHOD.  Radial functions R = (f, g, D, E_1, .., E_M), M <= 4:  E = f theta(x) ('step': theta = 1 for x <= xa, 0 for x >= xb, linear between) or E = rho^(n+2k)/v^(2k-2) ('D').
Pointwise variables: d = y-i0, t, Y, phi = K_2 D-c0 (optional), kappa = iota-i0 (optional; a constant function).  Every inequality is ONE object with three parts
    point(x;1,d,t,Y,phi,kappa)  quadratic,   spec(j) = symmetric matrix on the degree-j parts of R,   mean = symmetric matrix on omega = (1,iota-i0,<g>,<D>,<E_1>,..)
with the meaning   <point> >= mean(omega) + sum_{j>=2} tr(spec(j) G_j)    (equality for the product identities <AB> = mean(A)mean(B)+sum <A_j,B_j>).
The certificate is a list of admissible multipliers.  Verified here: T := sum of the points is negative definite as a quadratic form in (1,d,t,Y,phi,kappa) for every x in
[1/R,1/r];  sum of spec(j) >= q0 e_f e_f' (or q r_j^2 e_f e_f' in V-mode, 0 in G-mode) for all even j >= 2;  sum of the means >= a on the range of the means.
Hence  0 >= <T> >= a + q * functional.   a > 0 : no solution in the box.
Arithmetic: exact rationals for signs, gradient blocks, B blocks and as fallback everywhere; arb balls (200+ bits) for the elimination of the matrices S_j, of the mean block and of the pointwise matrix
(Bernstein coefficients on the segments, bisection), and for the transcendental constants.
Root rectangle: the four sides are proved in dimension();  the right side either by L_0(C_hi) >= 1 or by the gradient bound, function large_C (own proof of main.tex l. 2203-2252)."""
import sys, os, json, time, lzma
from math import comb, acos, floor, log10, ceil
from functools import lru_cache
from flint import fmpq, arb, arb_poly, arb_mat, ctx, fmpq_poly
ctx.prec = 200
O, I = fmpq(0), fmpq(1)

class Fail(Exception): pass
def need(c, msg):
    if not c: raise Fail(msg)
def dq(s):
    """exact rational from a decimal string (exponent allowed), 'a/b', int or fmpq"""
    if isinstance(s, fmpq): return s
    s = str(s).strip()
    if '/' in s: a, b = s.split('/'); return dq(a) / dq(b)
    e = 0
    if 'e' in s.lower(): s, e = s.lower().split('e'); e = int(e)
    if '.' in s: a, b = s.split('.'); e -= len(b); s = a + b
    return fmpq(int(s)) * (fmpq(10) ** e if e >= 0 else 1 / fmpq(10) ** (-e))
def down(a, D=10 ** 7): return fmpq(int((arb(a) * D).lower().floor().unique_fmpz()), D)
def up(a, D=10 ** 7): return -down(-arb(a), D)
fl = lambda q: float(int(q.p)) / float(int(q.q)) if isinstance(q, fmpq) else float(q)

# =============================================================== geometry (main.tex l. 392-411, 1789-1879, 2016, 2050-2070, 2206-2253, 2385-2462)
@lru_cache(None)
def a0(n): return arb.pi().sqrt() * (arb(n + 1) / 2).gamma() / (2 * (arb(n) / 2 + 1).gamma())       # kappa_n/(2 kappa_(n-1))
def imom(n, e, J):
    """I_l = int_0^1 tau^l (1-(1-e)tau)^(n-1) dtau, l = 0..J, by the recurrence (n+l)(1-e) I_l = l I_(l-1) - e^n"""
    e = arb(e); de = 1 - e; en = e ** n; I_ = [(1 - en) / (n * de)]
    for l in range(1, J + 1): I_.append((l * I_[-1] - en) / ((n + l) * de))
    return I_
@lru_cache(None)
def e_above(n, C):
    """rational e, slightly above the solution of I_0(e) = a0/C (I_0 increases)"""
    y = a0(n) / arb(C); lo, hi = fmpq(0), fmpq(99, 100); need(imom(n, hi, 0)[0] > y, 'half mass too large')
    for _ in range(40):
        c = fmpq(int(((lo + hi) / 2 * 2 ** 45).p // ((lo + hi) / 2 * 2 ** 45).q), 2 ** 45)
        if imom(n, c, 0)[0] > y: hi = c
        else: lo = c
    return hi
@lru_cache(None)
def L0(n, C):
    """lower bound of L_0(C): profile (1-(1-e)v)^m of mass a0/C; larger e (larger mass) gives a smaller value"""
    if not a0(n) / arb(C) > fmpq(1, n): return None
    J = imom(n, e_above(n, C), 2); return down((J[0] / ((n + 2) * J[2])).sqrt())
@lru_cache(None)
def H0(n, C):
    """upper bound of H_0(C): plateau of length b, then the m-th root falls linearly to 0 at 1; int_0^1 tau^i (1-tau)^m = i! m!/(m+1+i)!"""
    y = a0(n) / arb(C); need(y > fmpq(1, n) and y < 1, 'H0'); b = (n * y - 1) / (n - 1); B0, B1, B2 = fmpq(1, n), fmpq(1, n * (n + 1)), fmpq(2, n * (n + 1) * (n + 2))
    J2 = b ** 3 / 3 + (1 - b) * (b * b * B0 + 2 * b * (1 - b) * B1 + (1 - b) ** 2 * B2); return up((y / ((n + 2) * J2)).sqrt())
@lru_cache(None)
def ent(n): return arb(n) / 2 * (arb.pi() * (n + 2)).log() - (arb(n) / 2 + 1).lgamma() - fmpq(12296, 10000) * n       # n log s + log C <= ent(n), Prop. ent
USED = {}
def geometry(n, box, iota=None, cut=False):
    """outward constants of the box, or a string (reason why there is no non-ball in it).  cut: Prop. ent (l. 1293) may be used; only for the records of type 'empty'"""
    L, H, u, v = box; m = n - 1; need(0 < L <= H and 0 < u <= v, 'box')
    il = 1 / (H * v); ih = min(I, up(arb(L) ** (arb(-m) / n)), up(arb(H) ** (arb(1) / n)))
    if iota is not None: il, ih = max(il, iota[0]), min(ih, iota[1])
    if il > ih: return 'iota interval empty'
    if not a0(n) / arb(L) > fmpq(1, n): return 'C > n a_0'
    r = down(arb(u) * arb(L0(n, L))); h0 = H0(n, H); R = up(arb(v) * arb(h0))
    if r ** m >= ih: return 'min rho^m >= iota'
    if h0 <= 1: return 'max rho <= s'
    if R ** m <= il: return 'max rho^m <= iota'
    if cut and n * arb(u).log() + arb(L).log() > ent(n): USED['entropy cut'] = USED.get('entropy cut', 0) + 1; return 'entropy'
    ln = fmpq(n + 1, n + 3); return dict(n=n, L=L, H=H, u=u, v=v, il=il, ih=ih, r=r, R=R, lg=u * u / H, hg=v * v / L, Dlo=u ** 4 / (H * v * v), Dhi=ln * fmpq(n + 8, n + 2) * v * v / L, ln=ln)

NF = 12                                                                             # the parameter e runs over the grid (i/2^NF) e_max
@lru_cache(12)
def fam_table(n, H, J):
    """family plateau a + affine root 1 -> e, mass y0 = a0/H, members e_i = (i/2^NF) e_max, i = 0..2^NF:  (upper bounds of W^2 = y0/((n+2)M_2) at e_i;  [M_0, M_2, .., M_J] at e_i, M_j = moment j).
    For j > 0 the moments increase with e (equal masses, one crossing), W decreases.  M_j/j! = coefficient of z^j in  a sum (az)^m/(m+1)! + b (sum (az)^m/m!)(sum (bz)^l I_l/l!), b = 1-a"""
    y = a0(n) / arb(H); em = e_above(n, H); fa = [arb(1)]; W = []; Mo = []
    for l in range(1, J + 2): fa.append(fa[-1] * l)
    fi = [1 / z for z in fa]
    for i in range(2 ** NF + 1):
        I_ = imom(n, em * i / 2 ** NF, J); a = (y - I_[0]) / (1 - I_[0]) if i < 2 ** NF else arb(0); b = 1 - a; ap, bp = [arb(1)], [arb(1)]
        for _ in range(J + 1): ap.append(ap[-1] * a); bp.append(bp[-1] * b)
        q = arb_poly([ap[l] * fi[l] for l in range(J + 1)]) * arb_poly([bp[l] * I_[l] * fi[l] for l in range(J + 1)]); m = [ap[j + 1] / (j + 1) + b * q[j] * fa[j] for j in range(0, J + 1, 2)]; W.append((y / ((n + 2) * m[1])).upper()); Mo.append(m)
    return W, Mo
@lru_cache(200)
def fam_max(n, k, H):
    """P[i] >= Phi_2k = W^2k M_2k (n/2+1)_k/((1/2)_k y0) for all members between e_0 and e_(i+1): cell bounds W^2k at the left end times M_2k at the right end, running maximum"""
    need(k <= 36, 'k'); W, Mo = fam_table(n, H, next(J for J in (16, 32, 72) if 2 * k <= J)); pf = arb(H) / a0(n); P = []; best = arb(0)
    for p in range(k): pf = pf * (n + 2 + 2 * p) / (1 + 2 * p)
    for i in range(2 ** NF):
        q = (W[i] ** k * Mo[i + 1][k] * pf).upper(); best = q if q > best else best; P.append(best)
    return P
def Fk(n, k, H, v, x):
    """upper bound of Phi_2k(e) over all bodies of the box with rho(e) >= 1/x: only widths W = h/s >= 1/(vx) occur, i.e. members with W >= 1/(vx);  nondecreasing in x"""
    W = fam_table(n, H, next(J for J in (16, 32, 72) if 2 * k <= J))[0]; w = 1 / (arb(v) * arb(x)) ** 2; lo, hi = 0, 2 ** NF              # all members from hi on have certainly W^2 < w (or hi = end)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if W[mid] < w: hi = mid
        else: lo = mid
    return up(fam_max(n, k, H)[lo], 10 ** 9)
@lru_cache(4000)
def Fks(n, k, H, v, xs): return [Fk(n, k, H, v, x) for x in xs]
def line(n, k, H, v, a, b, q=12):
    """(c0,c1), c1 >= 0, with F_k(x) <= c0+c1 x on [a,b]:  t_j = a+(b-a)j/q;  c0+c1 t_(j-1) >= F_k(t_j) for j = 1..q is enough, because F_k and the line are nondecreasing.  c1 is chosen in floating point
    (edge of the upper hull of these points above the middle), c0 is then the exact maximum"""
    t = [a + (b - a) * j / q for j in range(q + 1)]; F = [Fk(n, k, H, v, x) for x in t[1:]]; X = [fl(x) for x in t[:-1]]; Y = [fl(z) for z in F]; hull = []
    for z in zip(X, Y):
        while len(hull) > 1 and (hull[-1][0] - hull[-2][0]) * (z[1] - hull[-2][1]) >= (hull[-1][1] - hull[-2][1]) * (z[0] - hull[-2][0]): hull.pop()
        hull.append(z)
    mid = sum(X) / q; (x0, y0), (x1, y1) = next(((p, r) for p, r in zip(hull, hull[1:]) if r[0] >= mid), (hull[0], hull[-1])); c1 = max(O, fmpq(int((y1 - y0) / (x1 - x0) * 10 ** 6), 10 ** 6)); return max(z - c1 * x for z, x in zip(F, t)), c1
@lru_cache(4000)
def lines(n, k, H, v, kn): return [line(n, k, H, v, a, b) for a, b in zip(kn, kn[1:])]

LINES2 = [(fmpq(2248888, 1000000), fmpq(1164, 100000)), (fmpq(14593433, 10000000), fmpq(49138, 1000000)), (fmpq(11307598, 10000000), fmpq(74723, 1000000)), (fmpq(6137284, 10000000), fmpq(12409, 100000)), (fmpq(0), fmpq(1, 5))]


@lru_cache(None)
def lines_proved():
    """the four lines of LINES2 with al > 0 are those of vlines.json and are proved by vlines2.py (its import changes the precision of the balls: restored here)"""
    prec = ctx.prec
    try:
        import vlines2
        with open(os.path.join(os.path.dirname(os.path.abspath(vlines2.__file__)), 'vlines.json')) as F: J = json.load(F)['lines']
        need([(dq(repr(z['alpha'])), dq(repr(z['beta']))) for z in J] == LINES2[:4] and all(vlines2.prove(z) for z in J), 'lines V <= al Delta + be n'); return True
    finally: ctx.prec = prec
@lru_cache(maxsize=None)
def sB2(n, u, H):
    """(lower bound of sB for all solutions with s>=u, C<=H, name of the bound).  LEMMA_29_30.md, (4): sB >= u b as soon as b^2 (1+(al (E+log b)+be)/3) <= 1 for one of the lines (al,be), E=log u+log(H)/n; the four lines
    with al>0 are proved by vlines2.py.  Other bound: B >= 1-.35 e, e=log(s C^(1/n))"""
    lines_proved(); E = arb(u).log() + arb(H).log() / n; old = down(arb(u) * (1 - fmpq(35, 100) * E), 10 ** 9); D = 10 ** 8
    def good(k): b = arb(fmpq(k, D)); return any(b * b * (1 + (arb(al) * (E + b.log()) + arb(be)) / 3) <= 1 for al, be in LINES2)
    lo_, hi_ = D // 2, D
    if not good(lo_): return old, 'B>=1-.35e'
    while hi_ - lo_ > 1:
        k = (lo_ + hi_) // 2
        if good(k): lo_ = k
        else: hi_ = k
    new = u * fmpq(lo_, D); return (new, 'B>=29/30 (lemma)') if new > old else (old, 'B>=1-.35e')


@lru_cache(None)
def capm(n, b):
    """sigma(cap of angular radius b) = int_0^b sin^(n-2)/int_0^pi sin^(n-2), by S_p = ((p-1) S_(p-2) - cos sin^(p-1))/p, 420 bits"""
    old = ctx.prec; ctx.prec = 420
    try:
        def S(b):
            sb, cb = arb(b).sin(), arb(b).cos(); p = (n - 2) % 2; v = arb(b) if p == 0 else 1 - cb; s2 = sb * sb; pw = cb * sb if p == 0 else cb * s2
            while p < n - 2: p += 2; v = ((p - 1) * v - pw) / p; pw = pw * s2                # pw = cos sin^(p-1)
            return v
        tot = arb.pi() if n % 2 == 0 else arb(2); p = (n - 2) % 2
        while p < n - 2: p += 2; tot = tot * (p - 1) / p
        return S(b) / tot
    finally: ctx.prec = old
@lru_cache(20000)
def kappa(n, r, il, ih, V1, b, M=48):
    """<(y-iota)^2> >= kappa sigma(rho>=r).  E = {rho>=r}, y <= 1/(r cos dist(.,E)); lower Stieltjes sum psi(0)C(b)+sum psi(d_(i+1))(C(b+d_(i+1))-C(b+d_i));
    b admissible if sigma(E) <= C(b): Markov, or Phi_r(C(b)) >= V1 >= <(y-iota)^2>"""
    if r * il <= 1: return O
    d0 = acos(1 / fl(r * il)); st = fmpq(int(d0 / M * 10 ** 8), 10 ** 8); Cb = capm(n, b); prev = Cb; tot = (arb(il) - 1 / arb(r)) ** 2 * Cb
    for i in range(1, M + 1):
        d = st * i; z = arb(il) - 1 / (arb(r) * arb(d).cos()); th = b + d
        if not z > 0 or th > 3: break
        cur = capm(n, th); tot += z * z * (cur - prev); prev = cur
    ph = tot.lower()
    if not (Cb >= arb(ih) / arb(r) ** (n - 1) or (V1 is not None and ph >= arb(V1))): return O
    k = ph / Cb; need(k > 0, 'kappa'); return down(k, 10 ** max(0, 9 - int(floor(log10(float(k.mid()))))))

def poly_pos(p, a, b, depth=0):
    """p > 0 on [a,b], Bernstein coefficients and bisection, exact"""
    c = p(fmpq_poly([a, b - a])); N = c.degree()
    if N <= 0: return c[0] > 0
    if all(sum((c[i] * fmpq(comb(k, i), comb(N, i)) for i in range(k + 1)), O) > 0 for k in range(N + 1)): return True
    if depth > 14: return False
    mid = (a + b) / 2; return poly_pos(p, a, mid, depth + 1) and poly_pos(p, mid, b, depth + 1)
@lru_cache(None)
def grad_consts(n):
    """constants of the bound of <|grad z|^2>, z = Funk f, <f> = 1 (l. 2223-2253): gamma, the Hoelder factor and the pairs (xi,lambda)"""
    import numpy as np
    m = n - 1; lB = lambda a, b: arb(a).lgamma() + arb(b).lgamma() - arb(a + b).lgamma(); P = fmpq(n + 4, 5); ex = fmpq(n - 3, 2) - 3 * P / 2; need(ex > 0, 'n >= 14')
    A_ = n - fmpq(9, 2); N = 3000; s = arb(0); T3 = lambda t: A_ * (t ** 3 + 2 * t * t) + (n - 4) * (2 * t + 1)     # K/gamma+1-(n-9/2)t^2 = t^4 q^-3 T3(q)/(1+q)^2
    for i in range(N):                       # t^4 increases, (1-t^2)^ex (T3/(1+q)^2)^P decreases in t
        lo, hi = arb(i) / N, arb(i + 1) / N; q2 = 1 - lo * lo; q = q2.sqrt() if i else arb(1); s += hi ** 4 * (q2 ** arb(ex) if i else arb(1)) * (T3(q) / (1 + q) ** 2) ** arb(P)
    hf = (((s / N).log() - lB(fmpq(1, 2), fmpq(m, 2)) + arb(2).log()) / arb(P)).exp().upper(); gam = (lB(fmpq(1, 2), fmpq(m, 2)) - lB(fmpq(1, 2), fmpq(n - 2, 2))).exp().upper()
    y = np.exp(np.linspace(np.log(.25), np.log(5), 30000)); y = y[abs(y - 1) > 2e-3]; prs = []
    for z in range(50, 111, 5):
        x = z / 100; K0 = 5 * (1 - x) ** 2 + 6 * x * (1 - x); u = (y ** -float(m) - 1) / m; la = np.max((y ** -5 * (1 - x * y ** 3) ** 2 - (1 - x) ** 2 - K0 * u) / ((y - 1) + u))
        xi = fmpq(z, 100); lam = fmpq(int(la * 10000) + 3, 10000)
        if lam <= 0: continue
        Y_ = fmpq_poly([0, 1]); K = lam + 5 * (1 - xi) ** 2 + 6 * xi * (1 - xi)               # m {f[lam(y-1)+(1-xi)^2] + K(1-f)/m - y^(n-6)(1-xi y^3)^2} >= 0, f = y^m
        p = m * Y_ ** m * (lam * (Y_ - 1) + (1 - xi) ** 2) + K * (1 - Y_ ** m) - m * Y_ ** (n - 6) * (1 - xi * Y_ ** 3) ** 2; q, r = divmod(p, (Y_ - 1) ** 2)
        if r != 0: continue
        D = q.degree(); rev = fmpq_poly([q[D - i] for i in range(D + 1)])
        if poly_pos(q, fmpq(0), fmpq(1)) and poly_pos(q, fmpq(1), fmpq(5, 2)) and poly_pos(rev, fmpq(0), fmpq(2, 5)): prs.append((xi, lam))
    return gam, hf, P, tuple(prs)
def gv(n, A, s):
    """normalisation <f> = 1, z = Funk f: upper bounds of (<(z-1)^2>, <|grad z|^2>, |Pi_2 f|^2) for all solutions with <rho^n> <= A, (E_nu rho^2)^(1/2) <= s;  increasing in A and s"""
    m = n - 1; gam, hf, P, prs = grad_consts(n); A, s = arb(A), arb(s); T = (A * s ** 4).upper(); av = min((((lam * (A - 1) + (1 - xi) ** 2).upper()) for xi, lam in prs), key=lambda z: float(z)); av = av if av > 0 else arb(0)
    d2 = (T * fmpq(8 * (n + 4), n * (n + 2) ** 2) * av).upper(); D4 = T * fmpq(6 * (n + 1), n * (n + 2) * (n + 3)); G = (gam * ((n - fmpq(9, 2)) * (fmpq(1, n) + d2) - 1 + D4 ** arb(1 - 1 / P) * hf)).upper(); G = G if G > 0 else arb(0)
    Y2 = d2 * fmpq(n * (n + 2), 2); return Y2 / m ** 2 + G / (4 * (n + 2)), G, Y2
@lru_cache(4000)
def apriori(n, L, v, il, ih):
    """upper bounds of <(y-iota)^2>, <|grad y|^2>, |Pi_2 f|^2 for all solutions with C>=L, s<=v, il<=iota<=ih"""
    m = n - 1; so = arb(v) * arb(il) ** (arb(-1) / m); Ao = arb(il) ** (arb(-n) / m) / arb(L); Ao = so if Ao > so else Ao; i2 = arb(ih) ** 2; return tuple(up(z * i2, 10 ** 10) for z in gv(n, Ao, so))
@lru_cache(None)
def large_C(n, C, maxcells=20000):
    """True: every solution with C(K) >= C is a ball (gradbase, l. 2203-2209).  Normalisation <rho^m> = 1: z = Funk f = c/h, A = <rho^n>, c = C(K) A, 1 <= A <= s (Jensen),
    n log s - log A <= ent(n) (Prop. ent).  P.H <= 1 (as in (3.1)) gives grad x.grad z >= x z - z^2/c;  with d = z-1, <d> = 0, X = <x> >= 1:
    X <= (1+V)/c + <grad x.grad d - (x-X) d> <= (1+V)/c + (<|grad x|^2+(x-X)^2>(G+V))^(1/2) <= (1+V)/c + ((r^-2-X^2)(G+V))^(1/2),  V = <d^2>, G = <|grad d|^2>, r = s L_0(C) <= min rho.
    Hence 1 <= (1+V)/(C A) + ((r^-2-1)(G+V))^(1/2);  refuted here on a subdivision of {1 <= A <= s}, for r >= 1 there is only the ball"""
    l = L0(n, C); need(n >= 14, 'large C')
    if l is None or l >= 1: return True
    E = ent(n); S = up((E / (n - 1)).exp()) - 1; K = 16; stack = [(1 + S * i / K, 1 + S * (i + 1) / K, I, 1 + S * (i + 1) / K) for i in range(K)]; cnt = 0; worst = 0
    while stack:
        s1, s2, A1, A2 = stack.pop(); cnt += 1; r = s1 * l
        if A1 > s2 or r >= 1 or n * arb(s1).log() - arb(A2).log() > E: continue
        V, G, _ = gv(n, A2, s2); w = (1 + V) / (arb(C) * A1) + ((1 / arb(r) ** 2 - 1) * (G + V)).sqrt()
        if w < 1: worst = max(worst, float(w.upper())); continue
        if cnt > maxcells: return False
        if s2 - s1 > A2 - A1: c = (s1 + s2) / 2; stack += [(s1, c, A1, min(A2, c)), (c, s2, A1, A2)]
        else: c = (A1 + A2) / 2; stack += [(s1, s2, A1, c), (s1, s2, c, A2)]
    USED['C>=%.4g: gradient bound, cells' % fl(C)] = cnt; large_C.worst = worst; return True

# =============================================================== quadratic polynomials in (1,d,t,Y,phi,kappa) with Laurent polynomials in x as coefficients
PAIR = [(a, b) for b in range(6) for a in range(b + 1)]; NUM = {q: i for i, q in enumerate(PAIR)}      # variables 0..5 = 1,d,t,Y,phi,kappa;  monomial = pair a <= b
def _mul(p, q): z = sorted(i for i in PAIR[p] + PAIR[q] if i); return NUM[tuple([0] * (2 - len(z)) + z)] if len(z) <= 2 else None
MUL = [[_mul(p, q) for q in range(21)] for p in range(21)]
class MP:
    """sparse: {(monomial,e): c}  <->  sum c * monomial * x^e"""
    __slots__ = ('c',)
    def __init__(s, c=None): s.c = {} if c is None else c
    def __add__(s, o):
        if isinstance(o, PP): return o + s
        if not isinstance(o, MP): o = MP({(0, 0): fmpq(o)})
        r = dict(s.c)
        for k, z in o.c.items(): r[k] = r.get(k, O) + z
        return MP(r)
    __radd__ = __add__
    def __mul__(s, o):
        if isinstance(o, PP): return o * s
        if not isinstance(o, MP): return MP({k: z * o for k, z in s.c.items()} if o != 0 else {})
        r = {}
        for (a, e), z in s.c.items():
            for (b, f), w in o.c.items(): k = (MUL[a][b], e + f); need(k[0] is not None, 'degree'); r[k] = r.get(k, O) + z * w
        return MP(r)
    __rmul__ = __mul__
    def __neg__(s): return s * fmpq(-1)
    def __sub__(s, o): return s + (-o if isinstance(o, (MP, PP)) else -fmpq(o))
    def __rsub__(s, o): return (-s) + o
def rho(k): return MP({(0, -k): I})
XX = rho(-1); ONE = rho(0); dd, tt, YY, PH, KA = (MP({(NUM[0, i], 0): I}) for i in range(1, 6))

class PP:
    """piecewise: on the segment i the function sum_h COEF[h][i] P_h, P_h = MP;  h = number of a coefficient vector in COEF, COEF[0] = (1,..,1).  FACT[h] = numbers of the vectors whose product is COEF[h];
    MAJ = {h: (k, part)}: the vectors that contain the majorants of F_k (part 0: constant, 1: slope); on a smaller interval they may be replaced by better ones"""
    __slots__ = ('t',); COEF = [None]; memo = {}; FACT = [()]; MAJ = {}
    def __init__(s, t): s.t = t
    @staticmethod
    def reset(N): PP.COEF = [[I] * N]; PP.memo = {}; PP.FACT = [()]; PP.MAJ = {}
    @staticmethod
    def vec(w, maj=None, fact=None):
        if maj is None and fact is None and all(z == 1 for z in w): return 0
        PP.COEF.append(list(w)); h = len(PP.COEF) - 1; PP.FACT.append(fact or (h,))
        if maj: PP.MAJ[h] = maj
        return h
    @staticmethod
    def hmul(g, h):
        if g == 0 or h == 0: return g + h
        k = (min(g, h), max(g, h))
        if k not in PP.memo: PP.memo[k] = PP.vec([a * b for a, b in zip(PP.COEF[g], PP.COEF[h])], None, PP.FACT[g] + PP.FACT[h])
        return PP.memo[k]
    def __add__(s, o):
        o = pp(o); r = dict(s.t)
        for h, P in o.t.items(): r[h] = r[h] + P if h in r else P
        return PP(r)
    __radd__ = __add__
    def __mul__(s, o):
        if not isinstance(o, (MP, PP)): return PP({h: P * o for h, P in s.t.items()} if o != 0 else {})
        r = {}
        for h, P in s.t.items():
            for g, Q in pp(o).t.items(): k = PP.hmul(h, g); z = P * Q; r[k] = r[k] + z if k in r else z
        return PP(r)
    __rmul__ = __mul__
    def __neg__(s): return s * fmpq(-1)
    def __sub__(s, o): return s + (-o if isinstance(o, (MP, PP)) else -fmpq(o))
    def __rsub__(s, o): return (-s) + o
def pp(o): return o if isinstance(o, PP) else PP({0: o if isinstance(o, MP) else MP({(0, 0): fmpq(o)})})
def seg(P, w): return PP({PP.vec(w): P})                                               # P times the function with the constant values w on the segments

@lru_cache(None)
def funk(n, J):
    """r_j = P_j(0) = (-1)^(j/2) 1.3...(j-1)/((n-1)(n+1)...(n+j-3)), t_j = -j(j+n-2) r_j"""
    r = {}; z = I
    for j in range(2, J + 1, 2): z = -z * fmpq(j - 1, n + j - 3); r[j] = (z, -j * (j + n - 2) * z)
    return r
@lru_cache(None)
def zonal(n, xi, J):
    """P_j(xi), j <= J, by the explicit average P_j(xi) = E (xi + i sqrt(1-xi^2) U)^j = sum_l C(j,2l) xi^(j-2l) (xi^2-1)^l E U^(2l), U coordinate on S^(n-2)"""
    mu = [I]
    for l in range(J // 2): mu.append(mu[-1] * fmpq(2 * l + 1, n - 1 + 2 * l))
    out = {}; a = xi * xi - 1; ap = [I]
    for _ in range(J // 2): ap.append(ap[-1] * a)
    for j in range(2, J + 1, 2): out[j] = sum((comb(j, 2 * l) * xi ** (j - 2 * l) * ap[l] * mu[l] for l in range(j // 2 + 1)), O)
    return out
@lru_cache(None)
def zonal_tail(n, xi, N):
    """sup of |P_j(xi)| over j >= 2N: E (1-(1-xi^2)(1-U^2))^N"""
    s = O; mo = I; a = 1 - xi * xi                                                       # E (1-U^2)^i = prod (n-2+2l)/(n-1+2l)
    for i in range(N + 1): s += comb(N, i) * (-a) ** i * mo; mo = mo * fmpq(n - 2 + 2 * i, n - 1 + 2 * i)
    return s
@lru_cache(None)
def lam_k(n, k, j):
    """multiplier of the kernel ~ (u.w)^(2k), row integral 1, in degree j"""
    z = I
    for p in range(j // 2): z = z * fmpq(2 * k - 2 * p, n + 2 * k + 2 * p) if p < k else O
    return z

# Spectral parts.  The degree-j part of a field is a combination of the degree-j parts of the radial functions with coefficients linear in (1,r_j,t_j,lambda_2j): table {(row,col): c}, row 0,1,2,3.. = f,g,D,E_1..,
# col 0,1,2,3 = 1,r_j,t_j,lambda_(2,j).  A spectral part is a list of (fac, {(row1,row2,col1,col2): c}), fac = None, 2 or 4 (this degree only), ('K',k) (multiplier of K_k), ('P',xi) (P_j(xi)).
class Fd:
    """a field: p = point (MP or PP), h = table of the degree-j part (h2: it lives in degree 2 only), m = mean, linear form in omega"""
    __slots__ = ('p', 'h', 'm', 'h2')
    def __init__(s, p, h, m, h2=False): s.p, s.h, s.m, s.h2 = p, h, m, h2
def stab(a, b, c=I):
    """table of c <A_j,B_j>, symmetrised"""
    r = {}
    for (i, k), z in a.items():
        for (j, l), w in b.items():
            q = c * z * w / 2; r[i, j, k, l] = r.get((i, j, k, l), O) + q; r[j, i, l, k] = r.get((j, i, l, k), O) + q
    return r
def spec_of(A, B, c, fac=None): return [(2 if A.h2 or B.h2 else fac, stab(A.h, B.h, c))]
def factor(n, fac, j):
    if fac is None: return I
    if isinstance(fac, int): return I if fac == j else O
    return lam_k(n, fac[1], j) if fac[0] == 'K' else zonal(n, fac[1], next(J for J in (40, 80, 200) if j <= J))[j]
def columns(n, j): return (I,) + funk(n, 200)[j] + (lam_k(n, 2, j),)
def spec_matrix(spec, n, j, size=3):
    """the matrix of a spectral part in degree j, exact"""
    r_ = columns(n, j); S = [[O] * size for _ in range(size)]
    for fac, T in spec:
        q = factor(n, fac, j)
        if q != 0:
            for (a, b, k, l), z in T.items(): S[a][b] += q * z * r_[k] * r_[l]
    return S
def sym(a, b, c=I): return [[c * (a[i] * b[j] + a[j] * b[i]) / 2 for j in range(len(a))] for i in range(len(a))]
def madd(A, B, c=I):
    for i in range(len(A)):
        for j in range(len(A)): A[i][j] += c * B[i][j]
def zero(k): return [[O] * k for _ in range(k)]

class Ineq:
    """<point> >= mean(omega) + sum_j tr(spec(j) G_j).  kind: 'id' equality, 'harm' uses y = Funk f, 'geom' uses y = 1/h, 'func' pointwise minorant of the functional"""
    def __init__(s, name, kind, point=None, spec=None, mean=None, extra=None): s.name, s.kind, s.point, s.spec, s.mean, s.extra = name, kind, pp(point) if point is not None else PP({}), spec or [], mean, extra

# =============================================================== parser: certificate file -> list of multipliers (the only place that knows the field names)
PROD = [('k0', '1', '1', 1), ('h1', 'X', '1', 1), ('k', 'd', '1', 1), ('l', 't', '1', 1), ('a1', 'X', 'X', 1), ('a2', 'X', 'd', 1), ('a3', 'X', 't', 1), ('a4', 'd', 'd', -1), ('a5', 'd', 't', 1), ('a6', 't', 't', -1),
        ('G', 'Y', 'Y', -1), ('P', 'Y', 'X', 2), ('Qd', 'Y', 'd', 2), ('Qt', 'Y', 't', 2), ('P0', 'Y', '1', 2), ('J', 'Y', 'g', 2), ('DY', 'Y', 'D', 2), ('U0', 'g', 'X', 2), ('Ud', 'g', 'd', 2), ('Ut', 'g', 't', 2),
        ('Bg', 'g', 'g', 1), ('bg', 'g', '1', 1), ('DX', 'D', 'X', 2), ('Dd', 'D', 'd', 2), ('Dt', 'D', 't', 2), ('DD', 'D', 'D', 1), ('Dg', 'D', 'g', 2), ('bD', 'D', '1', 1)]
KPROD = [('k1', 'kappa', '1', 1), ('kk', 'kappa', 'kappa', 1), ('kX', 'kappa', 'X', 2), ('kG', 'kappa', 'g', 2), ('kD', 'kappa', 'D', 2), ('kd', 'kappa', 'd', 2), ('kt', 'kappa', 't', 2), ('kY', 'kappa', 'Y', 2)]
LET2 = 'abcdhijlmnopq'                                                                # names of E_0, E_1, .. in the field sg of the files
class Cert:
    """multipliers in a normal form.  ident: [(A,B,w)] fields of the identities <AB>, w free;  kern: [(k,B)], B symmetric matrix on (f,g,D,E..) >= 0;  kphi: B for K_2 with K_2 D itself instead of U_2;
    lat: [(W1,W2,xi,w)], zl: [(W,xi,w)], wu: [(W,w)], sg: [(l1,l2,w)];  names of nonnegative functions and of linear forms as in family(), linear_forms();  seg2: {name: list of 2N values}"""
    def __init__(s, c):
        L = lambda w: [dq(z) for z in w]; s.n = c['n']; s.i0 = dq(c['i0']); s.a, s.q = dq(c['a']), dq(c['q']); s.vm, s.gm = bool(c.get('vm')), bool(c.get('gm')); need(not (s.vm and s.gm), 'mode'); s.kn = L(c['kn'])
        p = s.p = {k: (L(w) if isinstance(w, list) else dq(w)) for k, w in c['p'].items()}; s.ext = [parse_ext(e) for e in c.get('ext', [])] + [parse_xf(e, s.kn) for e in c.get('xf', [])]; M = len(s.ext); need(M <= len(LET2), 'too many extra functions'); s.dim = 3 + M
        s.ce, s.pe = dq(c.get('ce', 8)), dq(c.get('pe', 0)); need(s.ce in CE, 'ce'); s.ul = bool(c.get('ul')); T = {}
        for a in range(len(c.get('xf', []))): T.update({'e%d' % a: 'E%d' % a, 'r%d' % a: 'f-E%d' % a, LET2[a] + '-': 'E%d-' % a, LET2[a] + '+': 'E%d+' % a})      # names in the file -> names here
        nm = lambda q: T.get(q, q)
        s.ident = [(A, B, p[nm] * z) for nm, A, B, z in PROD]; kap = {k: dq(w) for k, w in c.get('kap', {}).items()}; need(all(k in [z[0] for z in KPROD] for k in kap), 'unknown kappa multiplier'); s.ident += [(A, B, kap[nm] * z) for nm, A, B, z in KPROD if nm in kap]
        s.kern = [(2, tri3([p[z] for z in ('Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD')]))] + [(int(k), tri3(L(w))) for k, w in c.get('Bk', {}).items()]; s.kphi = None; s.phi0 = O
        s.lat = [(nm(a), nm(b), dq(xi), dq(w)) for a, b, xi, w in c.get('lat', [])]; s.zl = [(nm(a), dq(xi), dq(w)) for a, xi, w in c.get('zl', [])]; s.wu = [(nm(a), dq(w)) for a, w in c.get('wu', [])]; s.sg = [(nm(a), nm(b), dq(w)) for a, b, w in c['sg']]
        s.tr = [(dq(y0), dq(w)) for y0, w in c.get('tr', [])]; s.t2 = [(int(k), dq(ys), dq(w)) for k, ys, w in c.get('t2', [])]; s.pb = [(dq(e), y0 if y0 == 'L' else dq(y0), dq(al), dq(w)) for e, y0, al, w in c.get('pb', [])]; s.cap = [(int(k), dq(b), dq(w)) for k, b, w in c.get('cap', [])]
        s.V1 = dq(c['V1']) if 'V1' in c else None; s.vV, s.vG, s.vY, s.vD = (dq(c.get(z, 0)) for z in ('vV', 'vG', 'vY', 'vD')); s.seg2 = {k: L(c[k]) for k in ('ks', 'l-', 'l+', 'g-', 'g+') if k in c}
        s.mu = L(c['mu']) if 'mu' in c else None; s.mm = {k: dq(w) for k, w in c.get('mm', {}).items()}; parse_x(s, c); parse_new(s, c)
def tri3(b): return [[b[0], b[1], b[3]], [b[1], b[2], b[4]], [b[3], b[4], b[5]]]                                                 # order ff,fg,gg,fD,gD,DD
def tri(b):
    """symmetric matrix from its upper triangle, column by column"""
    k = next(k for k in range(1, 9) if k * (k + 1) // 2 == len(b)); M = [[O] * k for _ in range(k)]; z = iter(b)
    for j in range(k):
        for i in range(j + 1): M[i][j] = M[j][i] = next(z)
    return M
def parse_ext(e):
    if e[0] == 'step': xa, xb = dq(e[1]), dq(e[2]); need(0 < xa < xb, 'step'); return ('step', xa, xb)
    need(e[0] == 'D' and int(e[1]) == e[1] and 2 <= e[1], 'unknown extra function'); return ('D', int(e[1]))
def parse_xf(e, kn):
    """'xf': ["s",ia,ib] step between the knots ia < ib;  ["D",k]"""
    if e[0] == 's': need(all(isinstance(z, int) for z in e[1:]) and 0 <= e[1] < e[2] < len(kn), 'step'); return ('step', kn[e[1]], kn[e[2]])
    return parse_ext(e)
def full(w): B = [[dq(z) for z in r] for r in w]; need(all(len(r) == len(B) for r in B) and all(B[i][j] == B[j][i] for i in range(len(B)) for j in range(i)), 'symmetric matrix'); return B
XM = [('ee', None, 1), ('e1', '1', 1), ('eX', 'X', 2), ('eG', 'g', 2), ('eD', 'D', 2), ('ed', 'd', 2), ('et', 't', 2), ('eY', 'Y', 2), ('ek', 'kappa', 2), ('ep', 'phi', 2)]
PHI = [('p1', '1', 2), ('pX', 'X', 2), ('pG', 'g', 2), ('pD', 'D', 2), ('pp', 'phi', -1), ('pd', 'd', 2), ('pt', 't', 2), ('pY', 'Y', 2), ('pk', 'kappa', 2)]
def parse_x(s, c):
    """extra functions: 'xf', 'xm' (multipliers of <E_a F>), 'BE' (kernel blocks on (f,g,D,E_0..), full matrices), 'phi' (phi = K_2 D-Dc: identities, pu, pl, pq, BP)"""
    X = c.get('xm', []); need(len(X) == len(c.get('xf', [])), 'xm')
    for a, z in enumerate(X):
        E = 'E%d' % a; need(all(k in [q[0] for q in XM] + ['x%d' % b for b in range(a)] for k in z), 'unknown multiplier in xm')
        s.ident += [(E, B or E, dq(z.get(k, 0)) * w) for k, B, w in XM] + [(E, 'E%d' % b, dq(z.get('x%d' % b, 0)) * 2) for b in range(a)]
    s.kern += [(int(k), full(w)) for k, w in c.get('BE', {}).items()]; P = c.get('phi')
    if P is not None:
        need(all(k in [q[0] for q in PHI] + ['Dc', 'pu', 'pl', 'pq', 'BP'] for k in P), 'unknown multiplier in phi'); s.phi0 = dq(P['Dc']); s.ident += [('phi', B, dq(P.get(k, 0)) * w) for k, B, w in PHI]
        s.seg2.update({'phi ' + b: [dq(z) for z in P[k]] for k, b in (('pu', 'mu'), ('pl', 'nu'), ('pq', 'om')) if k in P}); s.kphi = full(P['BP']) if 'BP' in P else None
def parse_new(s, c):
    """the same objects with the names of the self-test (they do not occur in the data files).  Matrices as upper triangles, column by column:
    'eid': [[A,B,w]] identities with E0..E3, phi, kappa;  'Be': {k: triangle (3+M)} replaces Bk/B..;  'Bphi': triangle;  'phi0': c0;  'ph': {'mu','nu','om': 2N values}"""
    for A, B, w in c.get('eid', []): s.ident.append((A, B, dq(w)))
    if 'Be' in c: s.kern += [(int(k), tri([dq(z) for z in w])) for k, w in c['Be'].items()]
    if 'Bphi' in c: s.kphi = tri([dq(z) for z in c['Bphi']])
    s.phi0 = dq(c['phi0']) if 'phi0' in c else s.phi0; s.seg2.update({'phi ' + k: [dq(z) for z in w] for k, w in c.get('ph', {}).items()})

# =============================================================== fields and inequalities
def ext_names(C): return ['E%d' % i for i in range(len(C.ext))]
def fields(G, C):
    n, v, i0, kn = G['n'], G['v'], C.i0, C.kn; m = n - 1; M = len(C.ext); N = len(kn) - 1
    def e(**z): r = [O] * (4 + M); [r.__setitem__(int(k[1:]), q) for k, q in z.items()]; return r
    F = {'1': Fd(ONE, {}, e(_0=I)), 'f': Fd(rho(m), {(0, 0): I}, e(_0=i0, _1=I)), 'X': Fd(rho(m) - i0, {(0, 0): I}, e(_1=I)), 'g': Fd(rho(n + 2), {(1, 0): I}, e(_2=I)), 'D': Fd(rho(n + 4) * (1 / v ** 2), {(2, 0): I}, e(_3=I)),
         'd': Fd(dd, {(0, 1): I}, e(_1=I)), 't': Fd(tt, {(0, 2): I}, e()), 'Y': Fd(YY, {(0, 0): I}, e(), True), 'kappa': Fd(KA, {}, e(_1=I)),                      # kappa: a constant function, no part of positive degree
         'phi': Fd(PH, {(2, 3): I}, e(_0=-C.phi0, _3=I))}                                # phi = K_2 D-c0
    for i, z in enumerate(C.ext):
        if z[0] == 'D': P = rho(n + 2 * z[1]) * (1 / v ** (2 * z[1] - 2))
        else:
            xa, xb = z[1:]; need(xa in kn and xb in kn, 'break points of a step function must be knots'); pos = [0 if kn[l + 1] <= xa else 2 if kn[l] >= xb else 1 for l in range(N)]
            P = seg(rho(m), [I if q == 0 else xb / (xb - xa) if q == 1 else O for q in pos]) + seg(rho(m - 1), [-1 / (xb - xa) if q == 1 else O for q in pos])       # f theta(x)
        F['E%d' % i] = Fd(P, {(3 + i, 0): I}, e(**{'_%d' % (4 + i): I}))
    return F
def combo(F, cs):
    """radial field sum c_k F[k]"""
    p = pp(O); h = {}; m = [O] * len(F['1'].m)
    for k, c in cs:
        p = p + F[k].p * c; m = [a + c * b for a, b in zip(m, F[k].m)]
        for q, z in F[k].h.items(): h[q] = h.get(q, O) + c * z
    return Fd(p, h, m)
def family(F, G, C, name):
    """nonnegative radial functions, r <= rho <= R"""
    n, r, R, v = G['n'], G['r'], G['R'], G['v']; m = n - 1
    if name in ('f', 'g', 'D') or name in ext_names(C): return F[name]
    if name[:2] == 'f-' and name[2:] in ext_names(C): need(C.ext[int(name[3:])][0] == 'step', 'f-E'); return combo(F, [('f', I), (name[2:], -I)])     # f (1-theta)
    if name == 'gr': return combo(F, [('g', I), ('f', -r ** 3)])                       # f (rho^3-r^3)
    if name == 'fR': return combo(F, [('f', I), ('g', -1 / R ** 3)])                   # f (1-rho^3/R^3)
    if name == 'Dr': return combo(F, [('D', I), ('g', -r ** 2 / v ** 2)])              # g (rho^2-r^2)/v^2
    if name == 'gR': return combo(F, [('g', I), ('D', -v ** 2 / R ** 2)])              # g (1-rho^2/R^2)
    need(name[0] == 'T', 'unknown family ' + name); h = dq(name[1:]); need(h > 0, 'T'); return combo(F, [('g', I), ('f', -fmpq(n + 2, m) * h ** 3), ('1', fmpq(3, m) * h ** (n + 2))])   # tangent of f^((n+2)/m) at h^m
CE = (fmpq(8), fmpq(5568, 1000))
"""Var|X|^2 <= ce n for even isotropic log-concave X.  8: Letwin.  5.568: for centred F with centred gradient Var F <= sum_i |d_i F|^2_(H^-1) (solve L u = F; int (Lu)^2 >= sum_i int |grad d_i u|^2 by Bochner and
convexity, int F^2 = -sum_i int d_i F d_i u);  F = |x|^2-n, d_i F = 2 x_i;  E X_i w(X) = E sum_j T_ij d_j w(X) (Stein kernel of Prop. fourth, E T = Id, E|T-Id|^2 <= n J, 72 J <= 28.223) gives
|x_i|^2_(H^-1) <= E sum_j T_ij^2, so Var|X|^2 <= 4 E|T|^2 = 4(n+E|T-Id|^2) <= 4 n (1+J) <= 5.568 n.  It says nothing about traceless forms or mixed terms: usable only for E|X|^4 itself"""
def QD(n, L, v):
    """upper bound of |Pi_4 D|^2.  X = T rho theta/((n+1)^(1/2) s), T ~ Gamma(n), theta ~ nu: isotropic, even, log-concave (density ~ exp(-|x|_K)), so |STF E X^(4)|^2 <= |kappa_4|^2 <= 28.223 n (Prop. fourth);
    E X^(4) = n(n+2)(n+3) C <rho^(n+4) theta^(4)>/((n+1) s^4);  |Pi_4 D|^2 = N_4 k_4 |STF <D theta^(4)>|^2, N_4 = n(n-1)(n+1)(n+6)/24 = dim H_4, k_4 = (n+2)(n+4)/((n-1)(n+1)) = leading coefficient of P_4"""
    return fmpq(28223, 1000) * n * fmpq(n * (n + 2) * (n + 4) * (n + 6), 24) * (fmpq(n + 1, n * (n + 2) * (n + 3)) * v ** 2 / L) ** 2

@lru_cache(4000)
def kap2(b, a, ys, M=1500):
    """upper bound of ((b/y)^2-1)/(ys-y)^2 on a <= y <= b < ys (0 if a >= b): on a cell [y0,y1] the numerator is largest at y0, the denominator smallest at y1"""
    best = O
    for i in range(M if a < b else 0):
        y0, y1 = a + (b - a) * i / M, a + (b - a) * (i + 1) / M; best = max(best, ((b / y0) ** 2 - 1) / (ys - y1) ** 2)
    return best


def inequalities(C, G, V1ok=None):
    """list of all inequalities of the certificate C (with their multipliers), G = geometry"""
    n = G['n']; m = n - 1; L, H, u, v, r, R, ln = (G[k] for k in ('L', 'H', 'u', 'v', 'r', 'R', 'ln')); i0, p, kn = C.i0, C.p, C.kn; N = len(kn) - 1; M = len(C.ext); PP.reset(N); out = []; hg = v ** 2 / L; q_ = rho(n)
    need(all(kn[i] < kn[i + 1] for i in range(N)) and kn[0] * R <= 1 and kn[-1] * r >= 1, 'grid'); F = fields(G, C); fam = lambda nm: family(F, G, C, nm); hu = {}
    def Uk(k):
        """U_k = (v^2/L) F_k(x) >= K_k D_k as a piecewise constant function (value at the right end of the segment) or, if the certificate asks for it, as a piecewise linear one"""
        if k not in hu:
            if C.ul: w = lines(n, k, H, v, tuple(kn)); hu[k] = PP({PP.vec([hg * c0 for c0, _ in w], (k, 0)): ONE, PP.vec([hg * c1 for _, c1 in w], (k, 1)): XX})
            else: hu[k] = PP({PP.vec([hg * z for z in Fks(n, k, H, v, tuple(kn[1:]))], (k, 0)): ONE})
        return hu[k]
    # --- product identities <AB> = mean mean + sum_j  (also with the constant function kappa, with phi and with the extra functions)
    for A, B, w in C.ident:
        need(A in F and B in F, 'unknown field in an identity')
        if w != 0: a_, b_ = F[A], F[B]; out.append(Ineq('%s*%s' % (A, B), 'id', a_.p * b_.p * w, spec_of(a_, b_, w), sym(a_.m, b_.m, w)))
    # --- <f t>, <g t>, <D t> >= 0 (l. 224): 0 >= -tau <A t>
    for nm, A in (('tau', 'f'), ('taug', 'g'), ('tauD', 'D')):
        w = p[nm]; need(w >= 0, 'sign ' + nm)
        if w: out.append(Ineq('-<%s t>' % A, 'harm', None, spec_of(F[A], F['t'], -w), extra=('tau', A, w)))
    # --- parameter box
    for nm, pt in (('W1', q_ - 1 / H), ('W2', 1 / L - q_), ('W3', F['g'].p - q_ * u ** 2), ('W4', q_ * v ** 2 - F['g'].p)):
        need(p[nm] >= 0, 'sign ' + nm)
        if p[nm]: out.append(Ineq(nm, 'harm', pt * p[nm]))
    # --- Letwin: <rho^(n+4)(p11+2 p12 Y+p22 Y^2)> <= (s^4/C) lam_n [p11 (n+8)/(n+2) + 4 p22 |Y|^2],  s^4 <= (u^2+v^2)s^2-u^2v^2
    p11, p12, p22 = p['p11'], p['p12'], p['p22']; need(p11 >= 0 and p22 >= 0 and p11 * p22 >= p12 ** 2, 'Letwin block'); r4 = rho(n + 4)
    out.append(Ineq('Letwin', 'harm', (F['g'].p * (u ** 2 + v ** 2) - q_ * (u * v) ** 2) * (ln * fmpq(n + 8, n + 2) * p11) - r4 * (ONE * p11 + YY * (2 * p12) + YY * YY * p22), [(2, {(0, 0, 0, 0): -4 * ln * v ** 4 / L * p22})]))
    if C.pe:                                                                             # the scalar inequality <rho^(n+4)> <= lam_n (n+ce)/(n+2) s^4/C alone, with the better constant
        need(C.pe >= 0, 'sign pe'); out.append(Ineq('fourth moment', 'harm', ((F['g'].p * (u ** 2 + v ** 2) - q_ * (u * v) ** 2) * (ln * (n + C.ce) / (n + 2)) - r4) * C.pe))
    # --- kernels K_k on the vector V of radial functions, B >= 0:  <(U_k/D_k) V'BV> >= <((K_k D_k)/D_k) V'BV> >= sum_(j>=0) lam_kj tr(B G_j);  for k = 2 also with K_2 D = phi+c0 itself
    Vf = [F[z] for z in ['f', 'g', 'D'] + ext_names(C)]; VV = {}
    def block(k, B, phi):
        B = [list(w) + [O] * (3 + M - len(w)) for w in B] + [[O] * (3 + M) for _ in range(3 + M - len(B))]; need(k >= 2 and 2 * k + 2 < n and len(B) == 3 + M and psd(B), 'B block k=%d' % k); pt = pp(O); me = zero(4 + M)
        if all(z == 0 for w in B for z in w): return
        for i in range(3 + M):
            for j in range(i, 3 + M):
                if B[i][j] != 0:
                    if (i, j) not in VV: VV[i, j] = Vf[i].p * Vf[j].p
                    w = B[i][j] * (1 if i == j else 2); pt = pt + VV[i, j] * w; madd(me, sym(Vf[i].m, Vf[j].m, w))
        pt = pt * (rho(-(n + 2 * k)) * v ** (2 * k - 2))                                  # V'BV/D_k, D_k = rho^(n+2k)/v^(2k-2)
        out.append(Ineq('Kphi' if phi else 'K%d' % k, 'harm', pt * (PH + C.phi0) if phi else pt * Uk(k), [(('K', k), {(i, j, 0, 0): B[i][j] for i in range(3 + M) for j in range(3 + M) if B[i][j] != 0})], me, ('K', k, pt, B)))
    for k, B in C.kern: block(k, B, False)
    if C.kphi is not None: block(2, C.kphi, True)
    # --- <W U_2> >= <W K_2 D>, W >= 0
    for nm, w in C.wu:
        need(w >= 0, 'sign wu'); W = fam(nm)
        if w: out.append(Ineq('WU ' + nm, 'harm', W.p * w * Uk(2), spec_of(W, F['D'], w, ('K', 2)), sym(W.m, F['D'].m, w), ('K', 2, pp(W.p * w), None)))
    # --- latitude products: 0 >= -w <W1 M_xi W2>
    for a, b, xi, w in C.lat:
        need(w >= 0 and -1 < xi < 1, 'lat'); A, B = fam(a), fam(b)
        if w: out.append(Ineq('lat %s %s' % (a, b), 'harm', None, spec_of(A, B, -w, ('P', xi)), sym(A.m, B.m, -w), extra=('lat', A, B, xi, w)))
    # --- <W min(x/xi,1/r)> >= <W M_xi y>
    for a, xi, w in C.zl:
        need(w >= 0 and 0 < xi < 1, 'zl'); W = fam(a); ma = [I if x < xi / r else O for x in kn[:-1]]
        if w: out.append(Ineq('zl ' + a, 'harm', W.p * (seg(XX * (w / xi), ma) + seg(ONE * (w / r), [1 - z for z in ma])), spec_of(W, F['d'], w, ('P', xi)), sym(W.m, F['f'].m, w), ('zl', W, xi, w)))
    # --- a priori and proved bounds: 0 >= vV (sum r_j^2|f_j|^2 - V1), vG (sum -t_j r_j |f_j|^2 - G1), vY (|f_2|^2 - Y1), vD (|Pi_4 D|^2 - QD)
    V1, vV, vG, vY, vD = C.V1, C.vV, C.vG, C.vY, C.vD; need(min(vV, vG, vY, vD) >= 0, 'sign vV'); e1 = F['1'].m
    AP = apriori(n, L, v, G['il'], G['ih']) if vG or vY or (V1 is not None and not (V1ok is not None and V1ok <= V1)) else None
    if V1 is not None: need((V1ok is not None and V1ok <= V1) or AP[0] <= V1, 'V1 not justified (own bound %s, certificate %s)' % (None if AP is None else fl(AP[0]), fl(V1)))
    if vV: need(V1 is not None, 'vV'); out.append(Ineq('V1', 'harm', None, spec_of(F['d'], F['d'], vV), sym(e1, e1, -vV * V1), extra=('var', vV)))
    if vG: out.append(Ineq('G1', 'harm', None, spec_of(F['d'], F['t'], -vG), sym(e1, e1, -vG * AP[1]), extra=('grad', vG)))
    if vY: out.append(Ineq('Y1', 'harm', None, spec_of(F['Y'], F['Y'], vY), sym(e1, e1, -vY * AP[2]), extra=('Y2', vY)))
    if vD: out.append(Ineq('D4', 'harm', None, [(4, {(2, 2, 0, 0): vD})], sym(e1, e1, -vD * QD(n, L, v)), extra=('D4', vD))); USED['28.223 n'] = USED.get('28.223 n', 0) + 1
    # --- differential part: <-B> >= 0,  B = eta y(x-y)+psi t+N d t-H(r^-2-x^2)-m x(y1+b(x-y))
    y = dd + i0; w_ = XX - y; Nx = p['N'] if 'N' in p else [p['M']] * (N + 1); b = p['bb']; eta, Hx, psi, y1 = p['eta'], p['H'], p['psi'], p['y1']
    need(b >= 0 and all(z >= 0 for w in (Nx, eta, Hx, y1) for z in w) and len(Nx) == len(y1) == len(psi) == N + 1 and len(eta) == len(Hx) == N, 'signs of B')
    for i in range(N):                    # ( b+y1'+H, (eta+b-psi'-N'd)/2 ; ., N ) >= 0 at the four corners of {x in segment, 1/R<=y<=x}
        h = kn[i + 1] - kn[i]; A = b + (y1[i + 1] - y1[i]) / h + Hx[i]; need(A >= 0, 'gradient block')
        for k in (i, i + 1):
            for yy in (1 / R, kn[k]): o_ = eta[i] + b - (psi[i + 1] - psi[i]) / h - (Nx[i + 1] - Nx[i]) / h * (yy - i0); need(A * Nx[k] >= o_ * o_ / 4, 'gradient block')
    def lin2(w):
        """piecewise linear function with the values w[2i], w[2i+1] at the ends of the segment i"""
        return seg(ONE, [(w[2 * i] * kn[i + 1] - w[2 * i + 1] * kn[i]) / (kn[i + 1] - kn[i]) for i in range(N)]) + seg(XX, [(w[2 * i + 1] - w[2 * i]) / (kn[i + 1] - kn[i]) for i in range(N)])
    aff = lambda w: lin2([z for i in range(N) for z in (w[i], w[i + 1])])                 # continuous: values w at the knots
    out.append(Ineq('-B', 'geom', seg(-(y * w_), eta) - aff(psi) * tt - aff(Nx) * (dd * tt) + seg(r ** -2 - XX * XX, Hx) + (aff(y1) + w_ * b) * (XX * m)))
    # --- pointwise nonnegative functions: la (x-y)+ga (y-1/R)(x-y)+be ((n-3+2R^2x^2)y-t), la,ga,be >= 0 linear on every segment
    pos = lambda w, nm: (need(len(w) == 2 * N and all(z >= 0 for z in w), 'sign ' + nm), lin2(w))[1]
    out.append(Ineq('S', 'geom', pos(p['la'], 'la') * w_ + pos(p['ga'], 'ga') * ((y - 1 / R) * w_) + pos(p['be'], 'be') * ((XX * XX * (2 * R * R) + (n - 3)) * y - tt)))
    # --- products of two nonnegative factors, one of them kappa-k1 or k2-kappa, k1 = il-i0 <= kappa <= k2 = ih-i0;  0 <= phi+c0 = K_2 D <= U_2
    kl, kr = KA - (G['il'] - i0), (G['ih'] - i0) - KA; prods = {'ks': lambda: kl * kr, 'l-': lambda: w_ * kl, 'l+': lambda: w_ * kr, 'g-': lambda: (y - 1 / R) * kl, 'g+': lambda: (y - 1 / R) * kr}
    KD = PH + C.phi0; prods.update({'phi mu': lambda: Uk(2) - KD, 'phi nu': lambda: KD, 'phi om': lambda: (Uk(2) - KD) * KD})
    for nm, w in C.seg2.items(): need(nm in prods, 'unknown list ' + nm); out.append(Ineq('pointwise ' + nm, 'harm' if nm[0] == 'p' else 'geom', pos(w, nm) * prods[nm]()))
    # --- slab: only solutions with m1 <= <m> <= m2 (m2 >= 9: no upper bound), m = f(rho/s0-1)^2(rho/s0+2)/2 >= 0;  <m-m1>, <m2-m> >= 0 times 1, kappa-k1, k2-kappa (constants >= 0)
    if any(w != 0 for w in C.mm.values()):
        need(C.mu is not None, 'mm without slab'); m1, m2, s0 = C.mu; need(s0 > 0 and all(w >= 0 for w in C.mm.values()), 'sign mm'); z = rho(1) * (1 / s0); mx = F['f'].p * (z - 1) * (z - 1) * (z + 2) * fmpq(1, 2); pt = MP()
        for k, w in C.mm.items():
            need(k in ('m-', 'm-a', 'm-b', 'm+', 'm+a', 'm+b'), 'unknown mm'); need(w == 0 or k[1] == '-' or m2 < 9, 'upper slab bound used, but there is none')
            pt = pt + (mx - m1 if k[1] == '-' else m2 - mx) * {'': ONE, 'a': kl, 'b': kr}[k[2:]] * w
        out.append(Ineq('mu slab', 'harm', pt))
    # --- caps
    for k, b1, w in C.cap:
        need(w >= 0 and 1 <= k <= N and 0 < b1 <= 3, 'cap')
        if w: ka = kappa(n, 1 / kn[k], G['il'], G['ih'], V1, b1); out.append(Ineq('cap', 'geom', seg(ONE, [-w * ka if i < k else O for i in range(N)]) + dd * dd * w, extra=('cap', k, b1)))
    # --- transport: <D(z)>+1-C<rho^n L_*(x/y0)>-2sB y0 >= 0, z = y/y0
    for y0, w in C.tr:
        need(w >= 0 and y0 > 0, 'tr'); need(v < 3 and H < 2 ** n, 'tr: s(1-.35 log(s C^(1/n))) must increase in s')
        if not w: continue
        kT = max(fmpq(3), 2 * R * y0 + (R * y0) ** 2); be_, wh_ = sB2(n, u, H); z = y * (1 / y0) - 1; Ls = []; USED[wh_] = USED.get(wh_, 0) + 1
        for i in range(N): w1 = kn[i] / y0; a = min(w1 - 1, 1 / kT); Ls.append(max(O, 1 - 1 / (w1 ** 2 * (1 - 2 * a + kT * a * a))) if w1 > 1 else O)
        out.append(Ineq('transport', 'geom', seg(q_ * (-w * L), Ls) + (z * z * kT - z * 2 + 2 - 2 * be_ * y0) * w))
    # --- second transport inequality: 2 s X'.Z <= t (R_1^2 min(rho^2/t^2,1) + R_2^2 max(1,h^2/t^2)) for the same coupling (both cases rho <= t, rho > t of min(rho,h) <= t min(rho/t,1) max(1,h/t)), t = 1/x_k, x_k a knot:
    # 0 <= E_nu min(rho^2/t^2,1) + <max(1,(x_k/y)^2)> - 2 sB x_k;  max(1,(x_k/y)^2) <= 1+k2 (y-ys)^2 for y >= 1/R, ys > x_k;  times 1/C = <rho^n> <= 1/L
    for k, ys, w in C.t2:
        need(w >= 0 and 1 <= k <= N - 1 and ys > kn[k], 't2')
        if not w: continue
        be_, wh_ = sB2(n, u, H); xk = kn[k]; k2 = kap2(xk, 1 / R, ys); USED['t2: ' + wh_] = USED.get('t2: ' + wh_, 0) + 1; z = y - ys
        out.append(Ineq('transport 2', 'geom', (seg(q_, [I if i < k else O for i in range(N)]) + seg(q_ * rho(2) * xk ** 2, [O if i < k else I for i in range(N)]) + q_ * (1 - 2 * be_ * xk) + z * z * (k2 / L)) * w))
    # --- parallel bodies
    for ep, y0, al, w in C.pb:
        need(w >= 0 and ep > 0 and 0 < al < 1, 'pb')
        if not w: continue
        if y0 == 'L': y0 = down(arb(L) ** (arb(1) / n)); P0 = O
        else: P0 = down(arb(L).log() - n * arb(y0).log(), 10 ** 6); need(y0 > 0 and P0 >= 0, 'pb reference')
        Ps = up((1 + 1 / arb(ep)).log() - 1 / (1 + arb(ep)), 10 ** 9); bs = min(I, 1 / (R * y0)) ** 4; z = y * (1 / y0) - 1; Lz = tt * (1 / y0); W = XX * (1 / y0)
        out.append(Ineq('parallel', 'geom', (Lz * Lz * Ps + z * Lz * ((n - 2) * Ps - 1) + z * z * (4 * n + 16 / bs + P0 / al) + z * (n / (1 + ep) - 2 * P0) + (W - 1) * (n * ep / (1 + ep)) - P0 * (1 - al)) * w))
    # --- G-mode: + q G,  G >= f log f - f + 1:  (f-1)^2 where f <= 2, else m^2 rho^n (1-x)^2/2 (x <= 1)
    if C.gm:
        lo = [x ** m * 2 >= 1 for x in kn[:-1]]; need(all(lo[i] or kn[i + 1] <= 1 for i in range(N)), 'G-mode: knot 1 missing'); f1 = F['f'].p - 1
        out.append(Ineq('G', 'func', seg(f1 * f1 * C.q, [I if z else O for z in lo]) + seg(q_ * (1 - XX) * (1 - XX) * (C.q * fmpq(m * m, 2)), [O if z else I for z in lo])))
    return out, F

# =============================================================== the three tests
def psd(M):
    """symmetric rational matrix positive semidefinite: exact elimination, a zero pivot needs a zero row"""
    A = [list(w) for w in M]; k = len(A)
    for i in range(k):
        p = A[i][i]
        if p < 0 or (p == 0 and any(A[i][j] != 0 for j in range(i + 1, k))): return False
        if p == 0: continue
        for a in range(i + 1, k):
            w = A[a][i] / p
            if w != 0:
                for b in range(a, k): A[a][b] -= w * A[i][b]; A[b][a] = A[a][b]
    return True
def make_posdef(k):
    """straight-line program: symmetric ball matrix of size k (upper triangle, column by column) positive definite; elimination from the last row to the first, all pivots > 0"""
    v = lambda a, b: 'm%d_%d' % (a, b); L = ['def f(z):', '    ' + ', '.join(v(a, b) for b in range(k) for a in range(b + 1)) + ', = z']
    for p in range(k - 1, 0, -1):
        L += ['    if not %s > 0: return False' % v(p, p), '    w = 1 / %s' % v(p, p)]
        for a in range(p): L.append('    u = %s * w' % v(a, p)); L += ['    %s = %s - %s * u' % (v(b, a), v(b, a), v(b, p)) for b in range(a + 1)]
    L.append('    return bool(m0_0 > 0)'); d = {}; exec('\n'.join(L), d); return d['f']
POSDEF = {k: make_posdef(k) for k in range(1, 18)}
def positive(M):
    """matrix of rationals (list of lists) positive semidefinite: ball elimination first, exact if undecided"""
    k = len(M); return POSDEF[k]([arb(M[a][b]) for b in range(k) for a in range(b + 1)]) or psd(M)

def spectral_total(ins, C):
    """all spectral parts minus the part of the functional, one table for each factor"""
    T = {}
    for fac, t in [z for w in ins for z in w.spec] + ([(None, {(0, 0, 1, 1): -C.q})] if C.vm else [] if C.gm else [(None, {(0, 0, 0, 0): -C.q})]):
        A = T.setdefault(fac, {})
        for k, z in t.items(): A[k] = A.get(k, O) + z
    return [(fac, {k: z for k, z in A.items() if z != 0}) for fac, A in T.items()]
def spectral_limit(T, n, J1, size=3):
    """matrix S with S_j >= S for all even j >= J1 >= 6:  S_j = S_inf + Delta_j, |Delta_j| <= Dl entrywise by |r_j| <= rb, |t_j| <= tb (both decrease for n >= 7), |P_j(xi)| <= Pb, lambda_2j = 0;  Gershgorin.
    The blocks of the kernels K_k, k >= 3, are lambda_kj B_k >= 0 and are dropped"""
    need(n >= 7 and J1 >= 6, 'n'); r_, t_ = funk(n, 200)[J1]; col = (I, abs(r_), abs(t_), O); S = zero(size); Dl = zero(size)
    for fac, A in T:
        if isinstance(fac, int): need(fac < J1, 'degree'); continue
        if fac is not None and fac[0] == 'K': continue                                   # k = 2: zero for j > 4
        Pb = I if fac is None else zonal_tail(n, fac[1], J1 // 2)
        for (a, b, k, l), z in A.items():
            if fac is None and k == l == 0: S[a][b] += z
            else: Dl[a][b] += abs(z) * col[k] * col[l] * Pb
    for i in range(size): S[i][i] -= max(sum(Dl[i], O), sum((Dl[k][i] for k in range(size)), O))
    return S
def spectral_test(ins, C):
    n = C.n; T = spectral_total(ins, C); k = C.dim; J1 = next((J for J in (30, 36, 44, 54, 66, 78, 100, 130, 160) if positive(spectral_limit(T, n, J, k))), None); need(J1 is not None, 'spectral tail'); red = lambda S, j: [[S[a][b] for b in range(k) if b != 1] for a in range(k) if a != 1] if j == 2 else S      # Pi_2 g = 0
    B = []
    for fac, A in T:                                                                     # balls, grouped by the columns
        g = {}
        for (a, b, c, l), z in A.items(): g.setdefault((c, l), []).append((a, b, arb(z)))
        B.append((fac, g))
    for j in range(2, J1, 2):
        r_ = [arb(z) for z in columns(n, j)]; S = [[arb(0)] * k for _ in range(k)]
        for fac, g in B:
            q = factor(n, fac, j)
            if q == 0: continue
            for (c, l), L in g.items():
                w = arb(q) * r_[c] * r_[l]
                for a, b, z in L:
                    if a <= b: S[a][b] = S[a][b] + w * z
        ix = [i for i in range(k) if not (j == 2 and i == 1)]; need(POSDEF[len(ix)]([S[a][b] for q, b in enumerate(ix) for a in ix[:q + 1]]) or psd(red(spec_matrix(T, n, j, k), j)), 'spectral matrix j=%d' % j)

def linear_forms(C, G):
    """nonnegative linear forms in omega = (1,iota-i0,<g>,<D>,<E_1>,..)"""
    k = 4 + len(C.ext); i0 = C.i0
    def e(**z): r = [O] * k; [r.__setitem__(int(q[1:]), w) for q, w in z.items()]; return r
    F = {'1': e(_0=I), 'k-': e(_0=i0 - G['il'], _1=I), 'k+': e(_0=G['ih'] - i0, _1=-I), 'g-': e(_0=-G['lg'], _2=I), 'g+': e(_0=G['hg'], _2=-I), 'D-': e(_0=-G['Dlo'], _3=I), 'D+': e(_0=G['Dhi'], _3=-I)}
    for i, z in enumerate(C.ext):
        c = '_%d' % (4 + i)
        if z[0] == 'step': F['E%d-' % i] = e(**{c: I}); F['E%d+' % i] = e(_0=i0, _1=I, **{c: -I})                                             # 0 <= <E> <= iota
        else:                                                                            # <E> = s^(2k)-moment: s^(2k)/(C v^(2k-2)) <= <E> (Jensen), <E> = <K_k E> <= max U_k
            k_ = z[1]; F['E%d-' % i] = e(_0=-G['u'] ** (2 * k_) / G['v'] ** (2 * k_ - 2) / G['H'], **{c: I}); F['E%d+' % i] = e(_0=G['hg'] * Fk(C.n, k_, G['H'], G['v'], C.kn[-1]), **{c: -I})
    return F
def mean_test(ins, C, G):
    """sum of the means - a - S-procedure >= 0 as a quadratic form in omega.  If the form is >= 0 on a larger range of the means, then also on the true one: the upper end of <D_k> may be replaced by
    any larger number.  (The multipliers in the file belong to a somewhat larger upper end than mine.)  Such numbers are searched in floating point and then tested exactly"""
    lin = linear_forms(C, G); M0 = zero(4 + len(C.ext)); M0[0][0] -= C.a
    for z in ins:
        if z.mean is not None: madd(M0, z.mean)
    for a, b, w in C.sg: need(w >= 0, 'sign sg'); need(a in lin and b in lin, 'unknown linear form')
    up_ = ['E%d+' % i for i, z in enumerate(C.ext) if z[0] == 'D']; hi = {a: lin[a][0] for a in up_}
    def block(h):
        """constant block with the upper ends h"""
        l2 = {k: ([h[k]] + w[1:] if k in h else w) for k, w in lin.items()}; M = [list(r) for r in M0]
        for a, b, w in C.sg: madd(M, sym(l2[a], l2[b], -w))
        return M
    M = block(hi)
    if positive(M): return
    need(up_, 'mean block')
    import numpy as np
    f = lambda q: float(arb(q).mid()); d = 1 / np.sqrt(np.maximum([f(M[i][i]) for i in range(len(M))], 1e-30))
    def low(t): A = np.array([[f(z) for z in r] for r in block({a: hi[a] * fmpq(int(z * 10 ** 7), 10 ** 7) for a, z in zip(up_, t)})]); return np.linalg.eigvalsh(A * d[:, None] * d)[0]
    t = [1.] * len(up_)
    for step in range(3):                                                                # all factors together, then one after the other (the smallest eigenvalue is concave in each upper end)
        for S in ([list(range(len(t)))] if step == 0 else []) + [[i] for i in range(len(t))]:
            a, b = 1., 1.6
            for _ in range(22):
                x, y = a + .382 * (b - a), a + .618 * (b - a); tx, ty = ([z if i in S else t[i] for i in range(len(t))] for z in (x, y)); a, b = (a, y) if low(tx) >= low(ty) else (x, b)
            t = [(a + b) / 2 if i in S else t[i] for i in range(len(t))]
        h = {q: hi[q] * max(I, fmpq(int(z * 10 ** 7), 10 ** 7)) for q, z in zip(up_, t)}
        if positive(block(h)): USED['larger upper end of <D_k>'] = USED.get('larger upper end of <D_k>', 0) + 1; return
    raise Fail('mean block')

@lru_cache(None)
def bern_data(N):
    """b_k = sum_i C(k,i)/C(N,i) c_i = k! sum_i [(N-i)!/N! c_i] / (k-i)!  : a product with the exponential series"""
    f = [fmpq(1)]
    for i in range(1, N + 1): f.append(f[-1] * i)
    return [arb(f[N - i] / f[N]) for i in range(N + 1)], arb_poly([arb(1 / z) for z in f]), [arb(z) for z in f]
def bernstein(c, N):
    """Bernstein coefficients (degree N) of the polynomial with the coefficients c on [0,1]"""
    s1, ex, s2 = bern_data(N); z = arb_poly([a * b for a, b in zip(c, s1)]) * ex; return [z[k] * s2[k] for k in range(N + 1)]
def monomial(a, b, e, K):
    """x^e on [a,b], x = a(1+ds), 0 <= s <= 1:  Bernstein coefficients (degree K) of the Taylor polynomial in s, each enlarged by the Lagrange remainder |C(e,K+1)| d^(K+1) max(1,(1+d)^(e-K-1))"""
    d = arb(b / a - 1); t = [arb(1)]
    for k in range(K + 1): t.append(t[-1] * d * (e - k) / (k + 1))
    rem = (abs(t[K + 1]) * ((1 + d) ** (e - K - 1) if e > K + 1 else 1)).upper(); ae = arb(a) ** e; er = arb(0, rem); return [(z + er) * ae for z in bernstein(t[:K + 1], K)]
@lru_cache(1500)
def table(a, b, E, K): return arb_mat([monomial(a, b, e, K) for e in E])
def order(a, b, e):
    """degree K of the approximation: relative remainder below 2^-70"""
    d = float(int((b / a - 1).p)) / float(int((b / a - 1).q)); z = 1.; K = 0
    while K < 12 or abs(z) * max(1., (1 + d) ** (e - K)) > 1e-21 and K < 90: z *= d * (e - K) / (K + 1); K += 1
    return K - 1
def total(ins):
    """sum of all points: {h: MP}"""
    T = {}
    for z in ins:
        for h, P in z.point.t.items():
            A = T.setdefault(h, {})
            for k, w in P.c.items(): A[k] = A.get(k, O) + w
    return {h: {k: w for k, w in A.items() if w != 0} for h, A in T.items()}
def pointwise_test(ins, C, G, maxdepth=7):
    """-T(x) positive definite on every segment.  Congruence diag(x^(n+4),1,1,x^p,1,1), p = (n+5)//2;  entries = sums of monomials x^e, replaced by Bernstein coefficients with error balls;
    bisection, with the majorants of F_k for the smaller interval"""
    n, kn = C.n, C.kn; T = total(ins); sh = (n + 4, 0, 0, (n + 5) // 2, 0, 0); var = [0, 1, 2, 3] + [i for i in (4, 5) if any(i in PAIR[k] for A in T.values() for k, _ in A)]; ent = [(a, b) for q, b in enumerate(var) for a in var[:q + 1]]
    row = {NUM[q]: i for i, q in enumerate(ent)}; pd = POSDEF[len(var)]; L = []; E = set()
    for h, A in T.items():
        for (k, e), w in A.items(): a, b = PAIR[k]; ee = e + sh[a] + sh[b]; E.add(ee); L.append((h, row[k], ee, arb(-w if a == b else -w / 2)))
    E = tuple(sorted(E)); col = {e: i for i, e in enumerate(E)}; em = max(E[-1], -E[0]); pieces = 0; zero_ = arb(0)
    used = sorted({h for h, *_ in L}); hg = G['v'] ** 2 / G['L']; ks = sorted({k for k, _ in PP.MAJ.values()})
    def matrix(val):
        """coefficients of the monomials for given values of the coefficient vectors"""
        M = [[zero_] * len(E) for _ in ent]; cf = {h: arb(q) for h, q in val.items() if q != 0}
        for h, r, e, w in L:
            if h in cf: M[r][col[e]] = M[r][col[e]] + cf[h] * w
        return arb_mat(M)
    def values(i, a, b):
        """values on the piece [a,b] of the segment i"""
        maj = {}
        for k in ks:
            if C.ul: maj[k, 0], maj[k, 1] = (hg * z for z in line(n, k, G['H'], G['v'], a, b))
            else: maj[k, 0] = hg * Fk(n, k, G['H'], G['v'], b)
        out = {}
        for h in used:
            z = I
            for f in PP.FACT[h]: z = z * (maj[PP.MAJ[f]] if f in PP.MAJ else PP.COEF[f][i])
            out[h] = z
        return out
    for i in range(len(kn) - 1):
        stack = [(kn[i], kn[i + 1], 0)]; M = matrix({h: PP.COEF[h][i] for h in used})
        while stack:
            a, b, dp = stack.pop(); K = order(a, b, em); w = K + 1
            if dp: M = matrix(values(i, a, b))
            Z = (M * table(a, b, E, K)).entries()
            if all(pd(Z[k::w]) for k in range(w)): pieces += 1; continue
            need(dp < maxdepth, 'pointwise test on [%.5f,%.5f]' % (fl(a), fl(b))); mid = (a + b) / 2; stack += [(a, mid, dp + 1), (mid, b, dp + 1)]
    return pieces

def verify(c, V1ok=None, rR=None):
    """one certificate: returns ('empty', reason) or ('ok', a, q, pieces);  0 >= a + q * functional on the box"""
    n = c['n']; G = geometry(n, [dq(z) for z in c['box']], [dq(z) for z in c['iota']] if 'iota' in c else None)
    if isinstance(G, str): return ('empty', G)
    if 'rR' in c: need(rR is not None, 'improved radii without justification'); G['r'], G['R'] = max(G['r'], dq(c['rR'][0])), min(G['R'], dq(c['rR'][1])); need(G['r'] <= rR[0] and G['R'] >= rR[1], 'improved radii')
    C = Cert(c); err = None; G['Dhi'] = G['ln'] * (n + C.ce) / (n + 2) * G['v'] ** 2 / G['L']                      # <D> = <rho^(n+4)>/v^2
    if C.ce != 8: USED['Var|X|^2 <= 5.568 n'] = USED.get('Var|X|^2 <= 5.568 n', 0) + 1
    for k, l in ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2)):     # every r <= min rho, R >= max rho is admissible: the last digit may be weakened (the finder rounds r and R in its own way);  the first error is reported
        G1 = dict(G); G1['r'] = G['r'] - fmpq(k, 10 ** 7); G1['R'] = G['R'] + fmpq(l, 10 ** 7)
        try: ins, F = inequalities(C, G1, V1ok); spectral_test(ins, C); mean_test(ins, C, G1); r = ('ok', C.a, C.q, pointwise_test(ins, C, G1)); USED['r,R weakened by 1e-7'] = USED.get('r,R weakened by 1e-7', 0) + (k + l > 0); return r
        except Fail as e:
            err = err or e
            if str(e).startswith(('sign', 'unknown')): break
    raise err

# =============================================================== local criterion
def Mratio(n, k):
    """(M_k, M_2k/M_k^2 - 1), M_i = <(1-T^2)^i> = prod (n-1+2l)/(n+2l)"""
    M = [arb(1)]
    for l in range(2 * k): M.append(M[-1] * (n - 1 + 2 * l) / (n + 2 * l))
    return M[k], M[2 * k] / M[k] ** 2 - 1
def eps_pm(n, V0, k, entropy):
    """1-e_- <= <Phi z> <= 1+e_+ for Phi ~ T^2k; V0 bounds <(f-1)^2> or (entropy) <f log f>, <f> = 1"""
    Mk, q = Mratio(n, k); V0 = arb(V0)
    if not entropy: e = (V0 * q).sqrt(); return e, e
    s = (2 * q * V0).sqrt(); return s + V0 / 3, s + (1 / Mk - 1) * V0 / 3
def axes_ok(n, V0, B, Lr, kB, kL, entropy):
    """c/R > B and r/c > Lr"""
    need(all(type(k) is int and k >= 1 for k in (kB, kL)) and B > 0 and 0 < Lr < 1, 'moment order >= 1, B > 0, 0 < Lr < 1')            # B and Lr enter below by squares
    B, Lr = arb(B), arb(Lr); em = eps_pm(n, V0, kB, entropy)[0]
    if not (em < 1 and (1 - em) ** 2 * (2 * kB - 1) > B * B * (n + 2 * kB - 2)): return False
    ep = eps_pm(n, V0, kL, entropy)[1]; y = arb(2 * kL + 1) / (n + 2 * kL)
    return bool(y > (B * Lr) ** 2 and (Lr * y.sqrt() + ((1 / B ** 2 - Lr ** 2) * (1 - y)).sqrt()) * (1 + ep) < 1)
def contracts(n, L, H, V0):
    """Proposition contract with L <= rho,h <= H, c >= 1, V <= V0, covariance position"""
    m = n - 1; L, H, V0 = arb(L), arb(H), arb(V0); need(L > 0 and L < 1 and H > 1, '0<L<1<H'); D = lambda z: (1 - z) / (z * (1 - z ** m)); A0 = D(H)               # 1/(z+...+z^m)
    J = ((1 / L - 1) - (1 - L ** (m - 1)) / (m - 1)) / (1 - L ** m); ell = (D(L) - A0) / J; fr = funk(n, 200); d2 = arb(fmpq(9 * m, 2 * (n + 2))) * V0; r2, r6 = abs(fr[2][0]), abs(fr[6][0])
    T2 = arb(fr[4][1]) ** 2 + arb(fr[2][1]) ** 2 * d2; need(ell > 0, 'ell'); q = (r6 + (r2 - r6) * d2 + H ** 2 * J * T2 / (4 * ell)) / A0; contracts.ratio = float(q.upper()); return bool(q < 1)

def ball_record(c):
    """box around (1,1): passes, each giving a bound V0; radii improved by the axis bounds; local criterion.  True or Fail"""
    n = c['n']; m = n - 1; ps = c.get('passes') or [c]; box = [dq(z) for z in c['box']]; L, H, u, v = box; il = 1 / (H * v); cm = up(arb(1 / il) ** (arb(n) / m)); V0 = None; pc = 0; G = geometry(n, box); need(not isinstance(G, str), 'ball box empty?'); bR = [G['r'], G['R']]; ent_ = bool(ps[0].get('gm'))
    if c.get('triv'):                                                                    # without a certificate: f_o = f/iota, rho_o = f_o^(1/m): <f_o log f_o> = m <f_o log rho_o> <= m log <f_o rho_o> = m log(iota^(-n/m)/C) (Jensen)
        need(ent_, 'triv'); V0 = up(m * (arb(1 / il).log() * n / m - arb(L).log()), 10 ** 10)
    for p in ps:
        need(p['n'] == n and p['box'] == c['box'] and 'iota' not in p and 'mu' not in p and bool(p.get('gm')) == ent_ and not p.get('vm'), 'pass')
        if 'rR' in p:
            need(V0 is not None, 'radii in the first pass')
            if ent_: B, Lr, kB, kL = p['ax']
            else: kB, B, Lr = p['ax']; kL = kB
            B = dq(B); Lq = dq(Lr) if Lr is not None else O; need(axes_ok(n, V0, B, Lq if Lr is not None else fmpq(1, 100), kB, kL or kB, ent_), 'axis bounds')
            bR = [max(bR[0], Lq), min(bR[1], 1 / (il * B))]                               # rho <= iota^(1/m) c/B = 1/(iota B),  rho >= iota^(1/m) c Lr = Lr/iota
        z = verify(p, None, bR if 'rR' in p else None); need(z[0] == 'ok' and z[2] > 0, 'pass not ok'); V0 = max(O, -z[1] / z[2]) / (il if ent_ else il * il); pc += z[3]
    if ent_:
        B, Lr, kB, kL = ps[-1]['lx']; B, Lr = dq(B), dq(Lr); need(axes_ok(n, V0, B, Lr, kB, kL, True), 'axis bounds (local)'); Hh = up(arb(cm) / arb(B), 10 ** 6); Fm = arb(Hh) ** m; V0 = up(arb(V0) * (Fm - 1) ** 2 / (Fm * Fm.log() - Fm + 1), 10 ** 10)
    else:
        lo = c['local']; k, B, Lr = int(lo['k']), dq(lo['B']), dq(lo['L']); need(axes_ok(n, V0, B, Lr, k, k, False), 'axis bounds (local)'); Hh = up(arb(cm) / arb(B), 10 ** 6)
    need(contracts(n, Lr, Hh, V0), 'local criterion'); return V0, pc

# =============================================================== cover of the root rectangle, chain of preliminary certificates
def leaf_box(c):
    """(L,H,u,v,i1,i2,key): third coordinate iota (key None) or the mean of m(x) with the reference value s0 = key.  Records 'empty' and 'ball' are verified for the whole box"""
    need(not any(k in z for z in [c] + (c.get('passes') or []) for k in ('mu', 'mm')), 'fields mu, mm: not described in the proof text, not used by any certificate'); b = [dq(z) for z in c['box']]
    if 'mu' in c and c.get('type', 'sdp') == 'sdp': io = [dq(z) for z in c.get('iota', ['0', '2'])]; need(io[0] <= 0 and io[1] >= 2, 'a leaf with a slab must not restrict iota'); m1, m2, s0 = (dq(z) for z in c['mu']); return tuple(b + [m1, m2, s0])
    return tuple(b + [dq(z) for z in c.get('iota', ['0', '2'])] + [None])
def union(iv, lo, hi):
    """closed intervals cover [lo,hi]"""
    for a, b in sorted(iv):
        if a > lo: break
        lo = max(lo, b)
    return lo >= hi
def covers(leaves, root, n):
    """exact: every solution with (C,s) in the root rectangle belongs to a leaf.  Recursive bisection of the (C,s)-rectangle at faces of leaves;  a cell is done if the leaves of ONE kind that contain it cover
    the third axis: iota in [0,2] (or the iota-range of the cell), or <m> in [0,9] for one value s0 (9 = no upper bound; <m> >= 0), or if the cell is empty by geometry()"""
    stack = [(tuple(root), leaves)]; cnt = 0
    while stack:
        B, S = stack.pop(); cnt += 1; T = [z for z in S if z[0] < B[1] and z[1] > B[0] and z[2] < B[3] and z[3] > B[2]]; kinds = {}; best = None
        for z in T:
            if z[0] <= B[0] and z[1] >= B[1] and z[2] <= B[2] and z[3] >= B[3]: kinds.setdefault(z[6], []).append((z[4], z[5]))
        if any(union(iv, O, fmpq(2) if key is None else fmpq(9)) for key, iv in kinds.items()): continue
        for z in T:                                                                      # cut at a face, as central as possible
            for k in range(4):
                a, b = B[2 * (k // 2)], B[2 * (k // 2) + 1]
                if a < z[k] < b: q = abs(2 * (z[k] - a) / (b - a) - 1); best = (q, k // 2, z[k]) if best is None or q < best[0] else best
        if best is None:
            G = geometry(n, B)
            if isinstance(G, str) or union(kinds.get(None, []), G['il'], G['ih']): continue
            return False, [fl(z) for z in B]
        _, k, w = best; B1, B2 = list(B), list(B); B1[2 * k + 1] = w; B2[2 * k] = w; stack += [(tuple(B1), T), (tuple(B2), T)]
    return True, cnt

def chain(n, pre):
    """proved(c) = smallest bound of <(y-iota)^2> on the box of c that follows from the preliminary certificates named by c (each verified once, recursively; a cycle is refused)"""
    ids = {}; memo = {}; active = []
    def inside(b, P):
        """leaf box b contained in the leaf box P (a bound proved on a slab of <m> is inherited only by sub-slabs with the same s0;  slab [0,9] = no restriction)"""
        if not (P[0] <= b[0] and b[1] <= P[1] and P[2] <= b[2] and b[3] <= P[3]): return False
        if P[6] is None: return b[6] is not None and P[4] <= 0 and P[5] >= 2 or b[6] is None and P[4] <= b[4] and b[5] <= P[5]
        return P[4] <= 0 and P[5] >= 9 or b[6] == P[6] and P[4] <= b[4] and b[5] <= P[5]
    for p in pre: ids.setdefault(p['id'], []).append(p)
    def proved(c):
        best = None; b = leaf_box(c)
        for i in c.get('pre', []):
            for p in ids.get(i, []):
                key = id(p)
                if not inside(b, leaf_box({k: z for k, z in p.items() if k != 'type'})): continue
                if key not in memo:
                    need(p['n'] == n and p.get('vm') and not p.get('gm') and 'rR' not in p and key not in active, 'preliminary certificate'); active.append(key); z = verify(p, proved(p)); active.pop()
                    if z[0] == 'ok': need(z[2] > 0, 'preliminary certificate'); memo[key] = max(O, -z[1] / z[2]); proved.pieces += z[3]
                    else: memo[key] = O                                                       # no non-ball in this box
                best = memo[key] if best is None else min(best, memo[key])
        return best
    proved.memo = memo; proved.pieces = 0; return proved

def find(DATA, name):
    """path of a data file, plain or compressed (name + '.xz'), or None"""
    p = os.path.join(DATA, name); return next((q for q in (p, p + '.xz') if os.path.exists(q)), None)
def read(DATA, n, what):
    """records of the file n<n>_<what>: list of json objects (jsonl) or one object (json); [] if there is no file of preliminary certificates"""
    name = 'n%d_%s' % (n, what); p = find(DATA, name)
    if p is None: need(what == 'pre.jsonl', 'file %s is missing' % name); return []
    with (lzma.open(p, 'rt') if p.endswith('.xz') else open(p)) as F: return [json.loads(z) for z in F if z.strip()] if name.endswith('jsonl') else json.load(F)

def dimension(n, DATA):
    """complete verification of one dimension; returns the line of the log, or raises Fail"""
    t0 = time.process_time(); USED.clear(); L = read(DATA, n, 'certs.jsonl'); St = read(DATA, n, 'state.json'); Clo, Chi, slo, shi = root = [dq(z) for z in St['root']]; need(n >= 14 and L, 'n >= 14')
    # the four sides of the root rectangle
    need(Clo < 1 < Chi and slo < shi, 'root'); need(H0(n, Clo) <= 1, 'C < C_lo: max rho <= s = (E_nu rho^2)^(1/2)'); need(shi * L0(n, Clo) >= 1, 's > s_hi: min rho >= 1 >= iota^(1/m)')
    lc = L0(n, Chi); need((lc is not None and lc >= 1) or large_C(n, Chi), 'C > C_hi: neither min rho >= s >= C^(-1/n) >= iota^(1/m) nor the gradient bound'); need(arb(Chi) ** (arb(-1) / n) >= slo, 's < s_lo: s >= 1/(C iota) >= C^(-1/n)')
    ok, info = covers([leaf_box(c) for c in L], root, n); need(ok, 'cover: hole %s' % info)
    proved = chain(n, read(DATA, n, 'pre.jsonl')); stat = dict(empty=0, sdp=0, ball=0, pre=0, pieces=0); amin = None; V = None
    for i, c in enumerate(L):
        try:
            need(c['n'] == n, 'dimension')
            if c['type'] == 'empty': z = geometry(n, [dq(q) for q in c['box']], [dq(q) for q in c['iota']] if 'iota' in c else None, True); need(isinstance(z, str), 'box is not empty')
            elif c['type'] == 'sdp':
                need('rR' not in c, 'rR'); z = verify(c, proved(c))
                if z[0] == 'ok': need(z[1] > 0 and z[2] >= 0, 'a = %s, q = %s' % z[1:3]); amin = z[1] if amin is None else min(amin, z[1]); stat['pieces'] += z[3]
            elif c['type'] == 'ball': V, k = ball_record(c); stat['pieces'] += k
            else: raise Fail('type')
        except Fail as e: raise Fail('record %d (%s, box %s): %s' % (i, c.get('type'), c.get('box'), e))
        stat[c['type']] += 1
    stat['pre'] = len(proved.memo); stat['pieces'] += proved.pieces
    return 'n=%d OK2  records %s  cover cells %d  min a %.3g  ball V0 %.3g ratio %.3f  uses %s  cpu %.0f s' % (n, stat, info, fl(amin) if amin is not None else -1, fl(V) if V is not None else -1, contracts.ratio if V is not None else -1, dict(sorted(USED.items())), time.process_time() - t0)
def run(n, DATA):
    """dimension() with the caches emptied before; every error counts as 'not verified'"""
    for f in list(globals().values()):
        if hasattr(f, 'cache_clear'): f.cache_clear()
    try: return True, dimension(n, DATA)
    except Fail as e: return False, 'n=%d NOT VERIFIED: %s' % (n, e)
    except Exception as e: return False, 'n=%d NOT VERIFIED (program error): %s: %s' % (n, type(e).__name__, e)

if __name__ == '__main__':
    A = sys.argv[1:]; HERE = os.path.dirname(os.path.abspath(__file__)); DATA = next((p for p in (os.path.join(HERE, 'data'), os.path.join(HERE, '..', 'data'), 'data') if os.path.isdir(p)), '.')
    if A and A[0] == '-d': DATA = A[1]; A = A[2:]
    if not A: print(__doc__); sys.exit(2)
    if A[0] == '-selftest':
        import selftest2; selftest2.BETAS = [float(z) for z in A[2:]] or selftest2.BETAS; sys.exit(0 if selftest2.main(A[1:2]) else 1)
    LOG = None
    if A[0] == 'all': NS = range(int(A[1]), int(A[2]) + 1); LOG = A[3] if len(A) > 3 else None
    else: NS = [int(z) for z in A]
    res = {}
    def out(z):
        print(z, flush=True)
        if LOG:
            with open(LOG, 'a') as F: F.write(z + '\n')
    if LOG and not os.path.exists(LOG): open(LOG, 'w').write('Curated by Paata Ivanisvili\n')
    for n in NS:
        if A[0] == 'all' and find(DATA, 'n%d_certs.jsonl' % n) is None: res[n] = None; continue
        res[n], z = run(n, DATA); out(z)
    if A[0] == 'all': out('SUMMARY  OK2: %s   NOT VERIFIED: %s   no data: %s' % tuple([n for n in res if res[n] is v] for v in (True, False, None)))
    sys.exit(0 if all(z is not False for z in res.values()) and any(res.values()) else 1)
