# Curated by Paata Ivanisvili
"""Self-test of verify2_cov.py (floating point).  usage: python3 verify2_cov.py -selftest [n [beta ...]]      (default n = 16, 24, 40; beta = .3 2.4 .9 1.08)

Bodies: K = {(|x'|^4 + 2 b |x'|^2 z^2 + c z^4) <= 1}, b = beta sqrt(c), 0 < beta < 3 (convex, smooth), beta = .3, 2.4 and (near the ball, where the transport and parallel-body
inequalities are sharp) .9, 1.08;  c such that the covariance is a multiple of
the identity; dilation such that <rho^m> = <1/h> = iota.  All fields are zonal functions of T = |u.e|; averages by Gauss quadrature; kappa = iota-i0.
For a RANDOM admissible certificate in the file format (all types of terms at once, random signs where allowed) every object Ineq of verify2_cov.inequalities is
evaluated in its three parts (radial functions f, g, D and four extra ones: two steps f theta(x), D_3, D_5; variables phi = K_2 D-c0, kappa):    slack = <point> - mean(omega) - sum_j tr(spec(j) G_j),   G_j = Gram matrix of the degree-j parts from the expansion in zonal polynomials.
 'id'    must give slack = 0 with y = Funk f, t = Lap y (both computed by direct quadrature on the equators, NOT by multipliers)
 'harm'  the coupling (spectral+mean = double integral with the latitude average, the kernel K_k, the Laplacian ... computed directly) must be an identity, and the
         inequality itself must hold with y = 1/h where only geometry is used;         'geom' slack >= 0 with y = 1/h, t = Lap(1/h);     'func': G >= f log f - f + 1.
Then: total() against the sum of the points and against the matrix of the pointwise test; Bernstein matrix; spectral matrices for j > 76 against the tail bound;
linear forms of the S-procedure >= 0 on the body.  The numbers printed are relative errors / slacks."""
import json, sys, numpy as np
from math import lgamma, exp, sqrt, pi, log, comb
import verify2_cov as W
from flint import fmpq, arb
fl = lambda q: float(arb(q).mid()) if isinstance(q, fmpq) else float(q); st = lambda z, d=12: '%.*f' % (d, z)
NQ = 1100; gx, gw = np.polynomial.legendre.leggauss(NQ); T = .5 * (gx + 1); W0 = .5 * gw; S = np.sqrt(1 - T * T); J = 160
ux, uw = np.polynomial.legendre.leggauss(400); U = .5 * (ux + 1); UW = .5 * uw                     # coordinate on the equator / latitude spheres S^(n-2)
def norm(p): return .5 * sqrt(pi) * exp(lgamma((p + 1) / 2) - lgamma(p / 2 + 1))                       # int_0^(pi/2) sin^p

class Body:
    def __init__(s, n, beta):
        s.n = n; m = n - 1; s.w = W0 * (1 - T * T) ** ((n - 3) / 2) / norm(n - 2); s.av = lambda z: float((s.w * z).sum()); s.wU = UW * (1 - U * U) ** ((n - 4) / 2) / norm(n - 3)
        lo, hi = 1e-3, 1e3
        for _ in range(200):
            c = sqrt(lo * hi); g = s.gauge(T, S, beta * sqrt(c), c) ** -(n + 2.)
            if n * s.av(g * T * T) > s.av(g): lo = c
            else: hi = c
        s.b, s.c = beta * sqrt(c), c; h = s.support(); f = s.gauge(T, S, s.b, s.c) ** -float(m)
        s.lam = (s.av(1 / h[0]) / s.av(f)) ** (1 / n)                                                    # <(lam rho)^m> = <1/(lam h)>
        s.x = s.gauge(T, S, s.b, s.c) / s.lam; s.f = s.x ** -float(m); s.iota = s.av(s.f); q = s.x ** -float(n); g = s.x ** -(n + 2.); s.C = 1 / s.av(q); s.s = sqrt(s.av(g) * s.C)
        h, h1, h2 = (z * s.lam for z in h); s.h = h; ct = T / S; lapl = lambda a, b: b + (n - 2) * ct * a                         # Lap = d^2+(n-2)cot(theta) d, T = cos(theta)
        A = 1 - 2 * s.b + s.c; b_ = 2 * s.b - 2; Q = 1 + b_ * T ** 2 + A * T ** 4; Q1 = 2 * b_ * T + 4 * A * T ** 3; Q2 = 2 * b_ + 12 * A * T * T; X1 = .25 * Q ** -.75 * Q1 / s.lam; X2 = (.25 * Q ** -.75 * Q2 - .1875 * Q ** -1.75 * Q1 ** 2) / s.lam
        s.x1 = -S * X1; s.lx = lapl(s.x1, S * S * X2 - T * X1); s.yg = 1 / h; y1 = -h1 / h ** 2; s.yg1 = y1; s.tg = lapl(y1, -h2 / h ** 2 + 2 * h1 ** 2 / h ** 3)
        a = S[:, None] * U[None, :]; F, F1, F2 = s.F(a); s.yf = F @ s.wU; y1 = (F1 * U) @ s.wU * T; s.tf = (F2 * U * U) @ s.wU * T * T - (F1 * U) @ s.wU * S + (n - 2) * ct * y1; s.dy = y1
        P = [np.ones(NQ), T.copy()]                                                                      # zonal polynomials, normalised in L^2
        for j in range(1, J): P.append(((2 * j + n - 2) * T * P[j] - j * P[j - 1]) / (j + n - 2))
        s.P = [P[j] / sqrt(s.av(P[j] ** 2)) for j in range(J + 1)]; s.co = lambda z: np.array([s.av(z * s.P[j]) for j in range(0, J + 1, 2)])
        s.Y = s.co(s.f)[1] * s.P[2]; s.Ce = s.yf / s.yg * s.C                                             # C_e: half mass a_0/C_e of the marginal in the direction e
    gauge = staticmethod(lambda t, u, b, c: (u ** 4 + 2 * b * u * u * t * t + c * t ** 4) ** .25)
    def support(s):
        """h, h', h'' in the angle theta (normal (sin,cos)) by Newton's method for the boundary point with this normal"""
        b, c = s.b, s.c; th = np.arccos(T); ph = th.copy(); G = lambda p: (np.sin(p) ** 4 + 2 * b * np.sin(p) ** 2 * np.cos(p) ** 2 + c * np.cos(p) ** 4); lo, hi = np.zeros(NQ), np.full(NQ, pi / 2)
        def fn(p): r, z = np.sin(p), np.cos(p); gr, gz = r ** 3 + b * r * z * z, b * r * r * z + c * z ** 3; return gr * np.cos(th) - gz * np.sin(th)     # increasing in p
        for _ in range(80):
            mi = .5 * (lo + hi); v = fn(mi) < 0; lo = np.where(v, mi, lo); hi = np.where(v, hi, mi)
        ph = .5 * (lo + hi); q = G(ph) ** -.25; r, z = q * np.sin(ph), q * np.cos(ph); h = r * S + z * T; h1 = r * T - z * S
        gr, gz = 4 * (r ** 3 + b * r * z * z), 4 * (b * r * r * z + c * z ** 3); a, d, e = 12 * r * r + 4 * b * z * z, 8 * b * r * z, 4 * b * r * r + 12 * c * z * z; ng = np.hypot(gr, gz)
        k = (a * gz ** 2 - 2 * d * gr * gz + e * gr ** 2) / ng ** 3; return h, h1, 1 / k - h                                             # radius of curvature = h+h''
    def F(s, z):
        """f as a function of |u.e| = z, with two derivatives"""
        b, c, m = s.b, s.c, s.n - 1; A = 1 - 2 * b + c; B = 2 * b - 2; Q = 1 + B * z * z + A * z ** 4; Q1 = 2 * B * z + 4 * A * z ** 3; Q2 = 2 * B + 12 * A * z * z; p = -m / 4; k = s.lam ** m
        return k * Q ** p, k * p * Q ** (p - 1) * Q1, k * (p * (p - 1) * Q ** (p - 2) * Q1 ** 2 + p * Q ** (p - 1) * Q2)
    def rad(s, z): return s.gauge(z, np.sqrt(1 - z * z), s.b, s.c) / s.lam                                                # x at |u.e| = z
    def lat(s, xi, fun):
        """latitude average (M_xi w)(T), w = fun(|u.e|)"""
        e = sqrt(1 - xi * xi); r = 0
        for sg in (1, -1): r = r + .5 * fun(np.abs(xi * T[:, None] + sg * e * S[:, None] * U[None, :])) @ s.wU
        return r
    def kern(s, k, z):
        """(K_k z)(T), kernel (u.w)^(2k)/E, by u.w = T T' + S S' U and the moments of U"""
        n = s.n; r = 0; mu = 1.; nor = 1.
        for l in range(k + 1): r = r + comb(2 * k, 2 * l) * T ** (2 * k - 2 * l) * S ** (2 * l) * mu * s.av(z * T ** (2 * k - 2 * l) * S ** (2 * l)); mu *= (2 * l + 1) / (n - 1 + 2 * l)
        for l in range(k): nor *= (2 * l + 1) / (n + 2 * l)
        return r / nor

def random_certificate(B, rng, gm=False, vm=False, near=False):
    """random multipliers of every type, box around the body"""
    n = B.n; m = n - 1; e = 1e-6; L, H = min(B.C, B.Ce.min()) * (1 - e), max(B.C, B.Ce.max()) * (1 + e); u, v = B.s * (1 - e), B.s * (1 + e); box = [st(z) for z in (L, H, u, v)]; G = W.geometry(n, [W.dq(z) for z in box])
    assert not isinstance(G, str), G
    r, R = fl(G['r']), fl(G['R']); assert r <= B.x.max() ** -1 and R >= B.x.min() ** -1 and B.iota <= fl(G['ih']) and B.iota >= fl(G['il']), 'geometry() does not contain the body'
    N = 15; kn = sorted(set([floor_(1 / R)] + [round(z, 5) for z in np.linspace(1 / R, 1 / r, N + 1)[1:-1]] + [1.0] + [ceil_(1 / r)])); N = len(kn) - 1; hh = np.diff(kn); g = rng.normal; ab = lambda *a: np.abs(rng.normal(size=a if a else None))
    def pd(k): A = g(size=(k, k)); return A @ A.T
    p = {k: st(g()) for k in 'k0 h1 k l a1 a2 a3 a4 a5 a6 G P Qd Qt P0 J DY U0 Ud Ut Bg bg DX Dd Dt DD Dg bD'.split()}
    for k in 'tau taug tauD W1 W2 W3 W4 bb'.split(): p[k] = st(ab())
    A = pd(2); p['p11'], p['p12'], p['p22'] = st(A[0, 0] + 1e-6), st(A[0, 1]), st(A[1, 1] + 1e-6); tri = lambda A: [st(z) for z in (A[0, 0] + 1e-6, A[0, 1], A[1, 1] + 1e-6, A[0, 2], A[1, 2], A[2, 2] + 1e-6)]
    p.update(zip('Bff Bfg Bgg BfD BgD BDD'.split(), tri(pd(3)))); i0 = B.iota * (1 + .02 * g()); sc = 1e-3 if near else 1.; psi, y1, Nx, eta = .1 * np.cumsum(g(size=N + 1)), .2 * sc * ab(N + 1), ab(N + 1) + .05, ab(N); b = float(p['bb'])
    c_ = eta + b - np.diff(psi) / hh; dN = np.diff(Nx) / hh; need = np.zeros(N)
    for i in range(N):
        for k in (i, i + 1):
            for yy in (1 / R, kn[k]): need[i] = max(need[i], (c_[i] - dN[i] * (yy - i0)) ** 2 / (4 * Nx[k]))
    Hx = np.maximum(0, need - b - np.diff(y1) / hh) + 1e-4
    p.update(psi=[st(z) for z in psi], y1=[st(z) for z in y1], N=[st(z) for z in Nx], eta=[st(z) for z in eta], H=[st(z) for z in Hx], la=[st(z) for z in ab(2 * N)], ga=[st(z) for z in ab(2 * N)], be=[st(z) for z in ab(2 * N)])
    fam = ['f', 'g', 'D', 'gr', 'fR', 'Dr', 'gR', 'T0.9', 'T1.05', 'T1.2']; lat = [[fam[rng.integers(10)], fam[rng.integers(10)], xi, st(ab())] for xi in ('-0.35', '0.1', '0.3', '0.55', '0.8', '0.95')]
    c = dict(n=n, type='sdp', box=box, i0=st(i0), kn=[st(z, 7) for z in kn], a='0', q=st(ab() + .1), p=p, lat=lat, wu=[[z, st(ab())] for z in ('f', 'g', 'gr', 'fR', 'T1.05')], zl=[[fam[rng.integers(10)], xi, st(ab())] for xi in ('0.2', '0.45', '0.7', '0.93')],
             Bk={str(k): tri(pd(3)) for k in range(3, min(9, (n - 3) // 2 + 1))}, tr=[[st(B.iota * z, 6), st(ab())] for z in (.8, .95, 1., 1.05, 1.3)], pb=[['0.05', 'L', '0.3', st(ab())], ['0.2', st(L ** (1 / n) * .9, 6), '0.2', st(ab())], ['0.01', st(L ** (1 / n) * .98, 6), '0.6', st(ab())]], cap=[], sg=[])
    caps = 0
    for k in range(1, N):                                                                                  # smallest admissible radius on a list (Markov)
        if 1 / kn[k] * fl(G['il']) <= 1.02: continue
        for b1 in np.arange(.2, 1.6, .05):
            if W.kappa(n, 1 / W.dq(c['kn'][k]), G['il'], G['ih'], None, W.dq(st(b1, 2))) > 0: c['cap'].append([k, st(b1, 2), st(ab())]); break
    c['kap'] = {k: st(g()) for k in 'k1 kk kX kG kD kd kt kY'.split()}; c['vD'] = st(ab()); c.update({k: [st(z) for z in ab(2 * N)] for k in ('ks', 'l-', 'l+', 'g-', 'g+')})
    s0 = B.s * (1 + .03 * g()); mb = B.av(B.f * (1 / B.x / s0 - 1) ** 2 * (1 / B.x / s0 + 2) / 2); c['mu'] = [st(.9 * mb, 14), st(1.2 * mb, 14), st(s0, 14)]; c['mm'] = {k: st(ab()) for k in ('m-', 'm-a', 'm-b', 'm+', 'm+a', 'm+b')}      # slab around the body
    # extra functions, phi: fields as in parse_new
    kk = c['kn']; kf_ = np.array(kn, float); x0, x1 = B.x.min(), B.x.max(); a1, a2 = (int(np.searchsorted(kf_, x0 + q * (x1 - x0))) - 1 for q in (.35, .6)); M = 4; c['ext'] = [['step', kk[a1], kk[a1 + 1]], ['D', 3], ['step', kk[a2], kk[min(a2 + 2, N)]], ['D', 5]]; E = ['E0', 'E1', 'E2', 'E3']; base = ['1', 'X', 'g', 'D', 'd', 't', 'Y', 'kappa', 'phi']
    c['eid'] = [[E[i], b_, st(g())] for i in range(4) for b_ in base + E[:i + 1]] + [['phi', b_, st(g())] for b_ in base]; triu = lambda A: [st(A[i, j] + (1e-6 if i == j else 0)) for j in range(len(A)) for i in range(j + 1)]
    kmx = (n - 3) // 2; c['Be'] = {str(k): triu(pd(7)) for k in (2, 3, 6, 11) if k <= kmx}; c['Bphi'] = triu(pd(7)); c['phi0'] = st(.9 + .1 * g()); c['ce'] = '5.568'; c['ul'] = int(rng.random() < .6); c['pe'] = st(ab()); c['ph'] = {k: [st(z) for z in ab(2 * N)] for k in ('mu', 'nu', 'om')}
    c['lat'] += [[a, b_, xi, st(ab())] for a, b_, xi in (('E0', 'E0', '0.2'), ('E0', 'f-E0', '0.35'), ('f-E2', 'f-E2', '0.5'), ('E1', 'E2', '-0.15'), ('gr', 'E3', '0.6'))]; c['wu'] += [[z, st(ab())] for z in ('E0', 'f-E0', 'E1', 'f-E2', 'E3')]; c['zl'] += [['E2', '0.4', st(ab())], ['f-E0', '0.25', st(ab())], ['E1', '0.5', st(ab())]]
    if gm: c['gm'] = 1
    if vm: c['vm'] = 1
    AP = W.apriori(n, G['L'], G['v'], G['il'], G['ih']); c.update(V1='%d/%d' % (AP[0].p, AP[0].q), V1ap=1, vV=st(ab()), vG=st(ab()), vY=st(ab())); return json.loads(json.dumps(c)), G
floor_ = lambda z: np.floor(z * 1e5 - 1) / 1e5
ceil_ = lambda z: np.ceil(z * 1e5 + 1) / 1e5

BETAS = (.3, 2.4, .9, 1.08)
def main(args):
    ns = [int(z) for z in args] or [16, 24, 40]; allok = True
    for n in ns:
        for beta in BETAS:
            B = Body(n, beta); rng = np.random.default_rng(n); m = n - 1; res = {}
            c, G = random_certificate(B, rng, gm=(beta < .5), near=(abs(beta - 1) < .2)); C = W.Cert(c); ins, F = W.inequalities(C, G, None); kn = C.kn; i0 = fl(C.i0); COEF = [[fl(q) for q in w] for w in W.PP.COEF]; kf = np.array([fl(z) for z in kn]); seg = np.clip(np.searchsorted(kf, B.x, side='left') - 1, 0, len(kn) - 2); v = fl(G['v']); kp = B.iota - i0
            print('n=%d beta=%.1f: C %.4f s %.4f iota %.4f, rho in [%.3f,%.3f], h in [%.3f,%.3f], box %s, %d inequalities, majorants %s' % (n, beta, B.C, B.s, B.iota, 1 / B.x.max(), 1 / B.x.min(), B.h.min(), B.h.max(), c['box'], len(ins), 'linear' if C.ul else 'constant'), flush=True)
            c0 = fl(C.phi0); ths = [None if z[0] == 'D' else (fl(z[1]), fl(z[2])) for z in C.ext]; exf = [(lambda x, z=z, th=th: x ** -(n + 2. * z[1]) / v ** (2 * z[1] - 2) if z[0] == 'D' else x ** -float(m) * np.clip((th[1] - x) / (th[1] - th[0]), 0, 1)) for z, th in zip(C.ext, ths)]
            val = {'f': B.f, 'g': B.x ** -(n + 2.), 'D': B.x ** -(n + 4.) / v ** 2}; val.update({'E%d' % i: q(B.x) for i, q in enumerate(exf)}); RN = ['f', 'g', 'D', 'E0', 'E1', 'E2', 'E3']; om = np.array([1, B.iota - i0] + [B.av(val[k]) for k in RN[1:]]); co = [B.co(val[k]) for k in RN]; PHI = B.kern(2, val['D']) - c0; rj = {j: float(z[0]) for j, z in W.funk(n, 200).items()}
            print('   Funk transform: quadrature against r_j %.1e, Laplacian against t_j %.1e, last coefficient %.1e;  <1/h> = <f>: %.1e;  Gram: Pi_2 g %.1e' % (abs(B.co(B.yf)[1:] - np.array([rj[j] for j in range(2, J + 1, 2)]) * co[0][1:]).max(), abs(B.co(B.tf)[1:] - np.array([float(W.funk(n, 200)[j][1]) for j in range(2, J + 1, 2)]) * co[0][1:]).max(), abs(co[0][-1]), abs(B.av(B.yg) - B.iota), abs(co[1][1])))
            def pol(P, y, t):
                """MP at all nodes"""
                r = np.zeros(NQ); s_ = np.zeros(NQ); V_ = [np.ones(NQ), y - i0, t, B.Y, PHI, np.full(NQ, kp)]
                for (mo, e), z in P.c.items(): a, b = W.PAIR[mo]; q = fl(z) * V_[a] * V_[b] * B.x ** float(e); r = r + q; s_ = s_ + abs(q)
                pol.a = s_; return r
            def ppol(Q, y, t):
                """PP at all nodes"""
                r = np.zeros(NQ); s_ = np.zeros(NQ)
                for h, P in Q.t.items(): w = np.array(COEF[h])[seg]; r = r + pol(P, y, t) * w; s_ = s_ + pol.a * abs(w)
                ppol.a = s_; return r
            cl = lambda z, a: np.where(abs(z) <= 1e-13 * a, 0., z)                                # values of the size of the rounding error count as 0
            def point(z, y, t):
                return ppol(z.point, y, t)
            def parts(z):
                M = 0. if z.mean is None else float(om @ np.array([[fl(q) for q in w] for w in z.mean]) @ om); Sg = 0.
                sp_ = z.spec
                if z.kind == 'id' and ('E0' in z.name or 'E2' in z.name):      # kinked functions: slowly convergent series; sum over all j of <A_j,B_j> = covariance (Parseval), the terms with r_j, t_j, lambda_2j as before
                    sp_ = [(fac, {k: q for k, q in T_.items() if fac is not None or k[2:] != (0, 0)}) for fac, T_ in z.spec]; Sg += sum(fl(q) * (B.av(val[RN[k[0]]] * val[RN[k[1]]]) - B.av(val[RN[k[0]]]) * B.av(val[RN[k[1]]])) for fac, T_ in z.spec if fac is None for k, q in T_.items() if k[2:] == (0, 0))
                for a in range(1, J // 2 + 1):
                    if sp_: sp = W.spec_matrix(sp_, n, 2 * a, 7); g = np.array([co[k][a] for k in range(7)]); Sg += float(g @ np.array([[fl(q) for q in w] for w in sp]) @ g)
                return M, Sg
            hv = lambda A: [fl(A.h.get((k, 0), W.O)) for k in range(7)]                                         # W = h.(f,g,D,E..)+const
            radf = [lambda x: x ** -float(m), lambda x: x ** -(n + 2.), lambda x: x ** -(n + 4.) / v ** 2] + exf; fam = lambda A: sum(q * val[k] for q, k in zip(hv(A), RN)) + fl(A.m[0]) - hv(A)[0] * i0
            size = lambda A: sum(abs(q) * sqrt(B.av(val[k] ** 2)) for q, k in zip(hv(A), RN)) + abs(fl(A.m[0]) - hv(A)[0] * i0)              # f-E can be tiny (1e-6) and is then a difference of terms of size 1 in double precision
            famz = lambda A: (lambda z: (lambda x: sum(q * w(x) for q, w in zip(hv(A), radf) if q) + fl(A.m[0]) - hv(A)[0] * i0)(B.rad(z)))
            def rec(key, err=None, slack=None):
                e, s_ = res.get(key, (0., 9e9)); res[key] = (max(e, err) if err is not None else e, min(s_, slack) if slack is not None else s_)
            for z in ins:
                M, Sg = parts(z); nm = z.name.split()[0].split('*')[0] if z.kind != 'id' else 'products' + (' (steps)' if any(q in z.name for q in ('E0', 'E2')) else ' (D_k, phi)' if 'E' in z.name or 'phi' in z.name else ''); nm = nm if not nm.startswith('-<') else 'tau'
                if z.kind == 'id': pt = point(z, B.yf, B.tf); rec(nm, abs(B.av(pt) - M - Sg) / B.av(abs(pt)))
                elif z.kind == 'geom':
                    pt = point(z, B.yg, B.tg); rec(z.name, None, B.av(pt) / (1e-300 + B.av(abs(pt))))
                    if z.name == 'S' or z.name.startswith('pointwise'): pt = cl(pt, ppol.a); rec(z.name, None, pt.min() / (abs(pt).max() + 1e-300))
                    if z.name == '-B':                                   # <-B> = sum of four nonnegative brackets (integration by parts), each checked pointwise
                        p = {k: ([float(q) for q in w] if isinstance(w, list) else float(w)) for k, w in c['p'].items()}; hh = np.diff(kf); la = (B.x - kf[seg]) / hh[seg]; li = lambda w: np.array(w)[seg] + la * np.diff(w)[seg]; sl = lambda w: (np.diff(w) / hh)[seg]
                        gxy, gxx, gyy, d = B.x1 * B.yg1, B.x1 ** 2, B.yg1 ** 2, B.yg - i0; r_ = fl(G['r']); br = [gxy - B.yg * (B.x - B.yg), r_ ** -2 - B.x ** 2 - gxx, B.lx + m * B.x, (p['bb'] + sl(p['y1']) + np.array(p['H'])[seg]) * gxx - (np.array(p['eta'])[seg] + p['bb'] - sl(p['psi']) - sl(p['N']) * d) * gxy + li(p['N']) * gyy]
                        su = B.av(np.array(p['eta'])[seg] * br[0]) + B.av(np.array(p['H'])[seg] * br[1]) + B.av(br[2] * (li(p['y1']) + p['bb'] * (B.x - B.yg))) + B.av(br[3])
                        rec('-B by parts (kinks: 1e-3)', None, 2e-3 - abs(B.av(pt) - su) / B.av(abs(pt))); rec('-B brackets pointwise', None, min(q.min() / abs(q).max() for q in br))
                elif z.kind == 'func': pt = point(z, B.yf, B.tf); G_ = fl(W.dq(c['q'])) * (B.f * np.log(B.f) - B.f + 1); df = cl(pt - G_, ppol.a + fl(W.dq(c['q'])) * (B.f + 1)); rec('G-mode pointwise', None, (df / (abs(pt) + 1e-300)).min())
                elif z.name.startswith('pointwise phi'): pt = point(z, B.yf, B.tf); pt = cl(pt, ppol.a); rec(z.name, None, pt.min() / (abs(pt).max() + 1e-300))
                elif nm == 'tau': _, A, w = z.extra; D_ = fl(w) * B.av(val[A] * B.tf); rec('tau', abs(-D_ - Sg) / (abs(D_) + fl(w) * B.av(val[A] * abs(B.tf))), B.av(val[A] * B.tg) / B.av(val[A] * abs(B.tg)))
                elif nm in ('W1', 'W2', 'W3', 'W4'): pt = point(z, B.yg, B.tg); rec('W1-W4', None, B.av(pt) / B.av(abs(pt)))
                elif z.name == 'mu slab':
                    m1, m2, s0 = (float(q) for q in c['mu']); mb = B.iota - 1.5 / (B.C * s0) + .5 * B.s ** 2 / (B.C * s0 ** 3); q_ = {k: float(w) for k, w in c['mm'].items()}; a_, b_ = kp - (fl(G['il']) - i0), (fl(G['ih']) - i0) - kp
                    dm = (mb - m1) * (q_['m-'] + q_['m-a'] * a_ + q_['m-b'] * b_) + (m2 - mb) * (q_['m+'] + q_['m+a'] * a_ + q_['m+b'] * b_); pt = point(z, B.yf, B.tf); rec(z.name, abs(B.av(pt) - dm) / B.av(abs(pt)), dm / B.av(abs(pt)))
                elif z.name == 'fourth moment': pt = point(z, B.yf, B.tf); rec('<rho^(n+4)>, constant 5.568', None, B.av(pt) / B.av(abs(pt)))
                elif nm == 'Letwin': pt = point(z, B.yf, B.tf); rec(nm, None, (B.av(pt) - Sg) / B.av(abs(pt)))
                elif nm.startswith('K') or nm == 'WU':
                    _, k, core, BB = z.extra; Dk = B.x ** -(n + 2. * k) / v ** (2 * k - 2); KD = B.kern(k, Dk)
                    sW = np.zeros(NQ)
                    if nm == 'WU': dm = B.av(ppol(core, B.yf, B.tf) * KD); sW = ppol.a                                   # <W K_2 D> directly
                    else:
                        V = [val[q] for q in RN]; KV = [B.kern(k, q) for q in V]; dm = sum(fl(BB[i][j]) * B.av(V[i] * KV[j]) for i in range(7) for j in range(7))      # <V' B K V> directly
                        rec('K_k: <(KD/D)V\'BV> - <V\'BKV>', None, (B.av(ppol(core, B.yf, B.tf) * KD) - dm) / dm)
                    sc = abs(dm) + 1e-9 * B.av(sW * KD); rec(nm if nm in ('WU', 'Kphi') else 'K_k', abs(dm - M - Sg) / sc, (B.av(point(z, B.yf, B.tf)) - dm) / sc)
                    ln_ = W.lines(n, k, G['H'], G['v'], tuple(kn)) if C.ul else [(W.Fk(n, k, G['H'], G['v'], q), 0) for q in kn[1:]]; Uk = v ** 2 / fl(G['L']) * (np.array([fl(q[0]) for q in ln_])[seg] + np.array([fl(q[1]) for q in ln_])[seg] * B.x); rec('U_k >= K_k D_k pointwise', None, (Uk / KD - 1).min())
                elif nm == 'lat':
                    _, A, B_, xi, w = z.extra; dm = fl(w) * B.av(fam(A) * B.lat(fl(xi), famz(B_))); rec('lat' + (' (steps)' if any(hv(A)[k] or hv(B_)[k] for k in (3, 5)) else ''), abs(-dm - M - Sg) / (fl(w) * (sqrt(B.av(fam(A) ** 2) * B.av(fam(B_) ** 2)) + 1e-9 * size(A) * size(B_))), min(fam(A).min() / fam(A).max(), fam(B_).min() / fam(B_).max()))
                elif nm == 'zl':
                    _, A, xi, w = z.extra
                    # M_xi y (y = Funk f) through a Chebyshev interpolation of y in T^2; M_xi (1/h) for the inequality
                    My = B.lat(fl(xi), interp(B.yf)); dm = fl(w) * B.av(fam(A) * My); pt = point(z, B.yf, B.tf); wt = fl(w) * fam(A); ok_ = wt > 1e-12 * wt.max(); rec('zl', abs(dm - M - Sg) / abs(dm), ((pt[ok_] / wt[ok_] / B.lat(fl(xi), interp(B.yg))[ok_] - 1).min()))
                elif nm in ('V1', 'G1', 'Y1'):
                    kind, w = z.extra; dm = {'V1': B.av((B.yf - B.iota) ** 2), 'G1': B.av(B.dy ** 2), 'Y1': B.av(B.Y ** 2)}[nm]; rec(nm, abs(fl(w) * dm - Sg) / (fl(w) * dm), -(M / fl(w)) / dm - 1); rec(nm, None, -(M / fl(w)) / {'V1': B.av((B.yg - B.iota) ** 2), 'G1': dm, 'Y1': dm}[nm] - 1)
                elif nm == 'D4':                                       # |Pi_4 D|^2 = N_4 <D P_4>^2;  QD: |STF E X^(4)|^2 from phi(u) = E (X.u)^4 = STF.u^(4)+(degrees 0, 2)
                    _, w = z.extra; k4 = (n + 2) * (n + 4) / ((n - 1) * (n + 1)); N4 = n * (n - 1) * (n + 1) * (n + 6) / 24; P4 = ((n + 2) * (n + 4) * T ** 4 - 6 * (n + 2) * T ** 2 + 3) / ((n - 1) * (n + 1)); dm = N4 * B.av(val['D'] * P4) ** 2
                    rec(nm, abs(fl(w) * dm - Sg) / (fl(w) * dm), -(M / fl(w)) / dm - 1); phi = n * (n + 1) * (n + 2) * (n + 3) * B.C / ((n + 1) ** 2 * B.s ** 4) * 3 / (n * (n + 2)) * B.kern(2, B.x ** -(n + 4.)); stf = (N4 * B.av(phi * P4)) ** 2 * k4
                    rec('QD: constant', abs(fl(W.QD(n, W.dq(st(B.C, 15)), W.dq(st(B.s, 15)))) / (28.223 * n) * stf * (B.s / v) ** 4 / dm - 1), None); rec('|STF E X^4|^2 <= 28.223 n', None, 28.223 * n / stf - 1); rec('<phi> = 3E|X|^4/(n(n+2))', abs(B.av(phi) / (3 * (n + 3) * B.C * B.av(B.x ** -(n + 4.)) / ((n + 1) * B.s ** 4)) - 1), None)
                else: raise ValueError(z.name)
            # geometry constants: L_0(C_e) <= h(e)/s <= H_0(C_e), entropy bound, epsilons of the axis bounds, caps
            for i in range(0, NQ, 60):
                if B.w[i] > 0: Cq = W.dq(st(B.Ce[i], 9)); rec('L_0 <= h/s <= H_0', None, min(B.h[i] / B.s / fl(W.L0(n, Cq)) - 1, fl(W.H0(n, Cq)) / (B.h[i] / B.s) - 1) + 1e-8)
            rec('entropy cut', None, float(W.ent(n)) - n * log(B.s) - log(B.C)); z = B.f / B.iota; V_, H_ = B.av((z - 1) ** 2), B.av(z * np.log(z))
            for k in (3, 10, 30):
                ph = T ** (2. * k) / B.av(T ** (2. * k)); e = B.av(ph * B.yf) / B.iota - 1; Mk = float(W.Mratio(n, k)[0]); rec('E(1-T^2)^k', abs(Mk / B.av(S ** (2. * k)) - 1)); a_, b_ = W.eps_pm(n, V_, k, False); rec('eps (variance)', None, 1 - abs(e) / float(b_)); a_, b_ = W.eps_pm(n, H_, k, True); rec('eps (entropy)', None, min(1 + e / float(a_), 1 - e / float(b_)))
            rk, il = W.fmpq(13, 10), W.fmpq(24, 25); th = np.linspace(0, pi, 200001); de = np.sin(th) ** (n - 2); cu = np.concatenate([[0], np.cumsum(.5 * (de[1:] + de[:-1]))]); cu /= cu[-1]            # caps: E = cap of radius b
            for b0 in (.3, .5, .8):
                bq = W.dq(st(b0, 1)); mass = np.interp(b0, th, cu); rec('capm', abs(float(W.capm(n, bq)) / mass - 1) * 1e-3); D_ = np.maximum(th - b0, 0); q = fl(il) - 1 / (fl(rk) * np.where(D_ < 1.5, np.cos(np.minimum(D_, 1.5)), .07)); q = np.where(q > 0, q * q, 0.); tr = np.interp(b0, th, cu) * q[0] + float((.5 * (q[1:] + q[:-1]) * np.diff(cu))[th[:-1] >= b0].sum())
                kp = fl(W.kappa(n, rk, il, W.I, W.fmpq(1, 10 ** 12), bq)) * mass; rec('caps: exact value/lower bound - 1', None, tr / kp - 1)
            # total(), matrix of the pointwise test, Bernstein matrix
            e1 = e2 = e3 = 0.; TT = W.total(ins); sh = (n + 4, 0, 0, (n + 5) // 2, 0, 0)
            for i in range(0, len(kn) - 1, 3):                            # sum of the points = quadratic form with the entries -(coefficients), monomials x^e replaced by the Bernstein tables
                x = kf[i] + rng.random() * (kf[i + 1] - kf[i]); V_ = np.array([1.] + list(rng.normal(size=5) * (.1, 2, .3, .2, .2))); ev = lambda A: sum(fl(q) * V_[W.PAIR[mo][0]] * V_[W.PAIR[mo][1]] * x ** float(e) for (mo, e), q in A.items()); tv = sum(COEF[h][i] * ev(A) for h, A in TT.items())
                sm = sum(COEF[h][i] * ev(P.c) for z in ins for h, P in z.point.t.items()); sc = sum(abs(COEF[h][i] * ev(P.c)) for z in ins for h, P in z.point.t.items()); e1 = max(e1, abs(tv - sm) / sc)
                Mx = np.zeros((6, 6)); w_ = V_ * np.array([x ** -float(q) for q in sh]); s_ = (x - kf[i]) / (kf[i + 1] - kf[i]); K = W.order(kn[i], kn[i + 1], 2 * n + 30); bb = np.array([comb(K, k) * s_ ** k * (1 - s_) ** (K - k) for k in range(K + 1)])
                for h, A in TT.items():
                    for (mo, e), q in A.items(): a, b = W.PAIR[mo]; z = -COEF[h][i] * fl(q) * (1 if a == b else .5) * float(np.dot(bb, [float(y_.mid()) for y_ in W.monomial(kn[i], kn[i + 1], e + sh[a] + sh[b], K)])); Mx[a, b] += z; Mx[b, a] = Mx[a, b]
                e2 = max(e2, abs(-tv - w_ @ Mx @ w_) / sc)
            for_ = [(e, kn[i], kn[i + 1]) for e in (-9, 0, 3, n, 2 * n + 7) for i in (0, len(kn) // 2, len(kn) - 2)]
            for e, a_, b_ in for_:                                            # Bernstein tables of the monomials: the enclosure contains x^e and is sharp
                K = W.order(a_, b_, 2 * n + 11); q = W.monomial(a_, b_, e, K); s_ = W.fmpq(37, 100); x = a_ + s_ * (b_ - a_); en = sum((q[k] * comb(K, k) * s_ ** k * (1 - s_) ** (K - k) for k in range(K + 1)), arb(0)); ex = arb(x) ** e
                e3 = max(e3, 0. if en.overlaps(ex) else 1., float(((en - ex) / ex).abs_upper()))
            pdok = True
            for k in (2, 3, 4, 5, 6, 7, 8) * 8: Z = rng.normal(size=(k, k)); Z = Z @ Z.T + .01 * np.eye(k); e_ = np.linalg.eigvalsh(Z)[0]; ut = lambda A: [arb(float(A[a, b])) for b in range(k) for a in range(b + 1)]; ex = lambda A: [[W.fmpq(int(round(z * 2 ** 40)), 2 ** 40) for z in w] for w in (A + A.T) / 2]; good, bad_ = Z - .99 * e_ * np.eye(k), Z - 1.01 * e_ * np.eye(k); pdok &= W.POSDEF[k](ut(good)) and not W.POSDEF[k](ut(bad_)) and W.psd(ex(good)) and not W.psd(ex(bad_))
            # tail of the spectral matrices, in the three modes
            tail = True
            for mode in ({}, {'vm': 1}, {'gm': 1}):
                c2 = {k: q for k, q in c.items() if k not in ('gm', 'vm')}; c2.update(mode); C2 = W.Cert(c2); Tt = W.spectral_total(ins, C2)
                for J1 in (30, 44, 78):
                    Sl = W.spectral_limit(Tt, n, J1, 7)
                    for j in (J1, J1 + 2, J1 + 12, 120, 180): Sj = W.spec_matrix(Tt, n, j, 7); tail &= W.psd([[Sj[a][b] - Sl[a][b] for b in range(7)] for a in range(7)])
            lin = {k: sum(fl(q) * o for q, o in zip(w, om)) for k, w in W.linear_forms(C, G).items()}
            ok = True
            for k, (e, s_) in res.items():
                g = e < (1e-5 if k == 'lat (steps)' else 1e-7 if k in ('WU', 'QD: constant') else 1e-8) and s_ > -1e-9; ok &= g; print('   %-32s identity error %-8s slack %s%s' % (k, '%.1e' % e if e or s_ == 9e9 else '-', '%.3g' % s_ if s_ < 8e9 else '-', '' if g else '   <<<<<< WRONG'))
            g = e1 < 1e-9 and e2 < 1e-9 and e3 < 1e-12 and pdok and tail and min(lin.values()) > -1e-9; ok &= g
            print('   sum of points %.1e, matrix %.1e, Bernstein %.1e, posdef %s, spectral tail %s, S-procedure forms min %.2e%s' % (e1, e2, e3, pdok, tail, min(lin.values()), '' if g else '   <<<<<< WRONG')); print('   ' + ('ok' if ok else 'NOT OK'), flush=True); allok &= ok
    print('SELFTEST ' + ('OK' if allok else 'NOT OK')); return allok

def interp(vals):
    """function of |u.e| from its values at the nodes: polynomial of degree 40 in 2T^2-1 (least squares, weight 1)"""
    cf = np.polynomial.chebyshev.chebfit(2 * T * T - 1, vals, 60); return lambda q: np.polynomial.chebyshev.chebval(2 * q * q - 1, cf)
