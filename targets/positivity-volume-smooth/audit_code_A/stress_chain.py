# Curated by Paata Ivanisvili
# End-to-end stress test of the construction of constructor_A.md (hostile audit, not part of any proof).
# A chain of nested cubes is followed through several generations: start cube of Lemma 0 -> corrugation (Lemma R)
# -> ridge cube / cell -> island (Lemma I) -> Whitney cube -> corrugation -> ...
# In every new cube the two conditions of type G(s) are tested at the centre, at the corners and at random points:
#     |D^2 phi_Q| <= s ,     D^2 phi_Q(e_Q,e_Q) + D^2 phi_Q(xi,xi) >= s^{3/2} ,
# with the ACTUAL function (sum of all changes made so far), exact jets, multiprecision arithmetic.
# Auxiliary functions are piecewise polynomial (C^3 or better) instead of C^infinity: only two derivatives are needed.
import os, random, sys, time
from mpmath import mp, mpf, sqrt, floor, exp, log, matrix, eigsy, nint

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3          # dimension
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
CHAINS = int(sys.argv[3]) if len(sys.argv) > 3 else 12
S0EXP = int(sys.argv[4]) if len(sys.argv) > 4 else 60     # s_0 = 10^-S0EXP
mp.dps = int(sys.argv[5]) if len(sys.argv) > 5 else 7000
random.seed(SEED)
CONTROL = os.environ.get('CONTROL', '')                    # 'e2=xi': corrugation in the direction xi (as in dimension 2), must fail; 'a': cut-off of psi too steep, must fail
H12 = mpf(1) / 2

def rnd(a, b): return mpf(a) + (mpf(b) - mpf(a)) * mpf(random.random())
def dot(u, v): return sum(p * q for p, q in zip(u, v))
def norm(u): return sqrt(dot(u, u))
def unit(u):
    r = norm(u); return [p / r for p in u]
def proj_perp(x, e):                                       # normalized projection of x to e^perp
    c = dot(x, e); return unit([p - c * q for p, q in zip(x, e)])
def quad(H, v): return sum(v[i] * H[i][j] * v[j] for i in range(N) for j in range(N))
def opnorm_bound(H):                                       # Frobenius norm >= operator norm
    return sqrt(sum(H[i][j] ** 2 for i in range(N) for j in range(N)))
def pow2_below(x):                                         # largest power of two <= x, returned as (value, exponent)
    k = int(floor(log(x) / log(mpf(2))))
    v = mpf(2) ** k
    while v > x: k -= 1; v /= 2
    while 2 * v <= x: k += 1; v *= 2
    return v, k

# ---------- one-variable functions ----------
c0 = mpf(35) / 32                                          # theta(u) = c0 (1-u^2)^3
def th(u): return c0 * (1 - u * u) ** 3 if abs(u) < 1 else mpf(0)
def T1(u):
    if u <= -1: return mpf(0)
    if u >= 1: return mpf(1)
    return H12 + c0 * (u - u ** 3 + 3 * u ** 5 / 5 - u ** 7 / 7)
def T2(u):                                                 # integral of T1 from -1
    if u <= -1: return mpf(0)
    if u >= 1: return u
    P = lambda u: u / 2 + c0 * (u ** 2 / 2 - u ** 4 / 4 + u ** 6 / 10 - u ** 8 / 56)
    return P(u) - P(mpf(-1))
def g012(t, sig):
    r = t - nint(t)
    g2 = 1 - th(r / sig) / sig
    g1 = r + H12 - T1(r / sig)
    g0 = (r + H12) ** 2 / 2 - sig * T2(r / sig) - mpf(1) / 24   # mean value O(sigma^2); |g0| <= 1
    return g0, g1, g2
def step3(u):                                              # C^3 step from 0 to 1
    if u <= 0: return mpf(0), mpf(0), mpf(0)
    if u >= 1: return mpf(1), mpf(0), mpf(0)
    q = u * (1 - u)
    return (140 * (u ** 4 / 4 - 3 * u ** 5 / 5 + u ** 6 / 2 - u ** 7 / 7), 140 * q ** 3, 420 * q ** 2 * (1 - 2 * u))
def cut1(x, sig):                                          # 1 for |x|<=(1-sig)/2, 0 for |x|>=(1-sig/2)/2
    d = ((1 - sig / 2) / 2 - abs(x)) * 4 / sig
    f, f1, f2 = step3(d); s = -1 if x > 0 else 1
    return f, f1 * s * 4 / sig, f2 * (4 / sig) ** 2

# ---------- the profile as a list of operations; jets of order two ----------
EPS1 = mpf(1) / 2
def jet0(x):
    r2 = x[0] ** 2 + x[1] ** 2; r = sqrt(r2); f = sqrt(r)          # EPS1 = 1/2
    a = EPS1 * f / r; G = [mpf(0)] * N; H = [[mpf(0)] * N for _ in range(N)]
    rh = [x[0] / r, x[1] / r]; t = [-rh[1], rh[0]]
    for i in range(2):
        G[i] = a * rh[i]
        for j in range(2):
            H[i][j] = a / r * ((EPS1 - 1) * rh[i] * rh[j] + t[i] * t[j])
    return f, G, H

class R:                                                   # corrugation of Lemma R
    def __init__(s, xq, l, A, e1, e2, xi, q): s.x, s.l, s.A, s.e1, s.e2, s.xi, s.s = xq, l, A, e1, e2, xi, q; s.sig = q ** mpf('0.1'); s.w = q ** mpf('0.75'); s.p1, s.p2 = q * s.w, q / s.w      # s^{7/4}, s^{1/4}
    def add(o, x, J):
        z = [(p - q) / o.l for p, q in zip(x, o.x)]
        if max(abs(t) for t in z) >= (1 - o.sig / 2) / 2: return J
        f, G, H = J; e = o.e2
        g0, g1, g2 = g012(dot(z, e) / o.w, o.sig)
        P0 = o.p1 * g0; P1 = o.s * g1; P2 = o.p2 * g2
        cs = [cut1(t, o.sig) for t in z]
        def pr(orders):
            v = mpf(1)
            for c, k in zip(cs, orders): v *= c[k]
            return v
        chi = pr([0] * N); d = [pr([1 if i == j else 0 for j in range(N)]) for i in range(N)]
        G = [G[i] + o.A * (P0 * d[i] + chi * P1 * e[i]) for i in range(N)]
        Hn = [[None] * N for _ in range(N)]
        for i in range(N):
            for j in range(N):
                dd = pr([(1 if k == i else 0) + (1 if k == j else 0) for k in range(N)])
                Hn[i][j] = H[i][j] + o.A / o.l * (P0 * dd + P1 * (d[i] * e[j] + d[j] * e[i]) + chi * P2 * e[i] * e[j])
        return f + o.A * o.l * chi * P0, G, Hn

C0CONST = mpf(60)                                          # bound for the second derivatives of k on [1,2] (see main)
def k012(t, eps):
    q = t * t + eps * eps; q4 = sqrt(sqrt(q))
    h, h1, h2 = 2 * (q4 - 1), t / q4 ** 3, (eps * eps - t * t / 2) / q4 ** 7
    if t <= 1: return h, h1, h2
    if t >= 2: return mpf(0), mpf(0), mpf(0)
    a, b, c = step3(2 - t)
    return a * h, a * h1 - b * h, a * h2 - 2 * b * h1 + c * h

class I:                                                   # island of Lemma I
    def __init__(s, xq, l, A, f0, E, s1):
        s.x, s.l, s.A, s.f0, s.E, s.s1 = xq, l, A, f0, E, s1
        s.a = (mpf(2) if CONTROL == 'a' else 1 / (20 * C0CONST)); s.R = mpf(1) / 2000; s.Lam = 1 / (s.a * s.R * s1); s.eps = (4 * s.Lam) ** -2
        # critical points: k'(t) = Lam
        # with t = eps*T this is T/(T^2+1)^{3/4} = Lam*eps^{1/2} = 1/4 : two solutions T_- < sqrt2 < T_+ (independent of s1)
        with mp.workdps(900):
            def root(T):
                for _ in range(60):
                    q = T * T + 1; h = T ** 4 - q ** 3 / 256; T = T - h / (4 * T ** 3 - 6 * T * q * q / 256)
                return T
            Tm, Tp = root(mpf('0.26')), root(mpf('15.9'))
            assert abs(Tm / (Tm * Tm + 1) ** mpf('0.75') - mpf(1) / 4) < mpf(10) ** -800 and abs(Tp / (Tp * Tp + 1) ** mpf('0.75') - mpf(1) / 4) < mpf(10) ** -800 and Tm < 1.4 < 1.5 < Tp
        s.tm, s.tp = s.eps * Tm, s.eps * Tp
        s.Fm = s.F([-s.R * s.tm] + [mpf(0)] * (N - 1))[0]; s.Fp = s.F([-s.R * s.tp] + [mpf(0)] * (N - 1))[0]
        s.c = (s.Fm + s.Fp) / 2
    def F(o, y):
        r2 = 64 * dot(y[2:], y[2:]); t = sqrt(y[0] ** 2 + y[1] ** 2) / o.R
        G = [mpf(0)] * N; G[0] = mpf(1); H = [[mpf(0)] * N for _ in range(N)]
        if r2 >= 1 or t >= 2: return y[0], G, H, mpf(0)
        d = 1 - r2; mu = exp(1 - 1 / d); m1 = [-128 * v / d ** 2 * mu for v in y[2:]]
        M2 = [[mu * (128 * y[2 + i] * 128 * y[2 + j] / d ** 4 - (128 / d ** 2 if i == j else 0) - 4 * 64 * 128 * y[2 + i] * y[2 + j] / d ** 3)
               for j in range(N - 2)] for i in range(N - 2)]
        k, k1, k2 = k012(t, o.eps); m = o.a * o.R ** 2 * o.s1
        psi = m * k; u = [y[0] / (o.R * t), y[1] / (o.R * t)] if t > 0 else [mpf(1), mpf(0)]
        p1 = [m / o.R * k1 * v for v in u]; kt = k1 / t if t > 0 else k2; w = [-u[1], u[0]]
        for i in range(2):
            G[i] += mu * p1[i]
            for j in range(2): H[i][j] = mu * m / o.R ** 2 * (k2 * u[i] * u[j] + kt * w[i] * w[j])
            for j in range(N - 2): H[i][2 + j] = H[2 + j][i] = m1[j] * p1[i]
        for i in range(N - 2):
            G[2 + i] = m1[i] * psi
            for j in range(N - 2): H[2 + i][2 + j] = M2[i][j] * psi
        b = mu * o.a * o.s1 * kt if t <= 1 else mpf(0)                       # kt = kappa(t) for t <= 1
        return y[0] + mu * psi, G, H, b
    def y(o, x, f): return [(f - o.f0) / (o.A * o.l)] + [dot([(p - q) / o.l for p, q in zip(x, o.x)], e) for e in o.E[1:]]
    def add(o, x, J):
        if max(abs(p - q) for p, q in zip(x, o.x)) >= o.l / 2: return J
        f, G, H = J; y = o.y(x, f); V, F1, F2, b = o.F(y)
        dy = [[g / o.A for g in G]] + o.E[1:]
        Gn = [o.A * sum(F1[k] * dy[k][i] for k in range(N)) for i in range(N)]
        Hn = [[F1[0] * H[i][j] + o.A / o.l * sum(F2[k][m] * dy[k][i] * dy[m][j] for k in range(N) for m in range(N) if F2[k][m] != 0) for j in range(N)] for i in range(N)]
        return o.f0 + o.A * o.l * V, Gn, Hn

def jet(ops, x):
    J = jet0(x)
    for o in ops: J = o.add(x, J)
    return J

def subcube(xq, l, x, k):                                  # dyadic subcube of side 2^k l that contains x
    h = mpf(2) ** k * l; n = 2 ** (-k)
    out = []
    for c, p in zip(xq, x):
        i = int(floor((p - (c - l / 2)) / h)); i = max(0, min(n - 1, i))
        out.append(c - l / 2 + (i + H12) * h)
    return out, h

D3 = []
def test_type(ops, xq, l, xi, s, label, stats, npts=2):
    f, G, H = jet(ops, xq); A = norm(G); e = [g / A for g in G]
    pts = [xq] + [[c + l * H12 * random.choice([-1, 1]) for c in xq] for _ in range(2)] + [[c + l * rnd(-.5, .5) for c in xq] for _ in range(npts)]
    wn, ws, wj = mpf(0), None, None; s15 = s * sqrt(s)
    for x in pts:
        f1, G1, H1 = jet(ops, x)
        wn = max(wn, opnorm_bound(H1) * l / A / s)
        q = (quad(H1, e) + quad(H1, xi)) * l / A / s15
        ws = q if ws is None else min(ws, q)
        nu = unit(G1); v = proj_perp(xi, nu)
        j = (quad(H1, nu) + quad(H1, v)) * l / A / s15; wj = j if wj is None else min(wj, j)
    ok = wn <= 1 and ws >= 1 and wj >= H12
    x = pts[-1]; d = unit([rnd(-1, 1) for _ in range(N)]); h = l * mpf(10) ** (-min(900, mp.dps // 8))
    Ha, Hb = jet(ops, x)[2], jet(ops, [c + h * t for c, t in zip(x, d)])[2]
    d3 = sqrt(sum((Hb[i][j] - Ha[i][j]) ** 2 for i in range(N) for j in range(N))) / h * l ** 2 / A
    D3.append(d3)
    old = stats.setdefault(label, [0, 0, mpf(0), mpf('inf'), mpf('inf')])
    old[0] += 1; old[1] += (not ok); old[2] = max(old[2], wn); old[3] = min(old[3], ws); old[4] = min(old[4], wj)
    return f, A, e, ok

def ortho_rest(vs):
    out = list(vs)
    while len(out) < N:
        v = [rnd(-1, 1) for _ in range(N)]
        for u in out:
            c = dot(v, u); v = [p - c * q for p, q in zip(v, u)]
        if norm(v) > mpf('0.1'):
            v = unit(v)
            for u in out:
                c = dot(v, u); v = [p - c * q for p, q in zip(v, u)]
            out.append(unit(v))
    return out

def main():
    s0 = mpf(10) ** (-S0EXP); s00 = s0 ** mpf('1.25'); stats = {}; r0 = mpf(1) / 8; t0 = time.time()
    # bound for k'' on [1,2]
    print('sup |D^2 k| on [1,2] ~', mp.nstr(max(max(abs(k012(1 + mpf(i) / 200, mpf('1e-9'))[2]), abs(k012(1 + mpf(i) / 200, mpf('1e-9'))[1])) for i in range(201)), 5), ' C0 used:', C0CONST, flush=True)
    for ch in range(CHAINS):
        # ---- start cube (Lemma 0): eta = eps1^2/2, omega = l/A, s = (eta omega)^{2/3}
        ang = rnd(0, 6.28); rr = rnd(.2, .9)
        x = [rr * mp.cos(ang), rr * mp.sin(ang)] + [rnd(-.8, .8) for _ in range(N - 2)]
        target = s0 * mpf(10) ** (-random.choice([0.5, 5, 20])); l, k = pow2_below((target ** mpf('1.5')) / (EPS1 ** 2 / 2))
        xq = [(floor(p / l) + H12) * l for p in x]
        ops = []; f, G, H = jet(ops, xq); A = norm(G); e = [g / A for g in G]
        s = (EPS1 ** 2 / 2 * l / A) ** (mpf(2) / 3); th0 = [-e[1], e[0]] + [mpf(0)] * (N - 2)
        f, A, e, ok = test_type(ops, xq, l, th0, s, 'start', stats); xi = th0; hist = ['start s=1e%d' % int(mp.log10(s))]
        for gen in range(4):
            fr = ortho_rest([e, xi]); e2 = xi if CONTROL == 'e2=xi' else fr[2]
            op = R(xq, l, A, e, e2, xi, s); ops = ops + [op]; sig, w = op.sig, op.w
            qc, kc = pow2_below(s ** mpf('0.9')); qr, kr = pow2_below(s ** mpf('2.9'))
            mode = random.choice(['ridge', 'ridge', 'ridge+cut', 'corner', 'face', 'cell', 'cell', 'edge'])
            for attempt in range(50):
                z = [rnd(-.49, .49) for _ in range(N)]
                if mode == 'ridge+cut': z[random.randrange(N)] = random.choice([-1, 1]) * (1 - sig * rnd(.5, 1)) / 2
                if mode == 'corner': z = [random.choice([-1, 1]) * (1 - sig * rnd(.5, 1)) / 2 for _ in range(N)]
                if mode == 'face': z[random.randrange(N)] = random.choice([-1, 1]) * (1 - sig * rnd(0, .02)) / 2
                t = dot(z, e2) / w; want = {'cell': sig * rnd(1.2, 3) if random.random() < .5 else rnd(.1, .5), 'edge': sig * (1 + rnd(-.01, .01))}.get(mode, sig * rnd(-1, 1))
                sh = (nint(t) + want - t) * w; z = [p + sh * q for p, q in zip(z, e2)]
                if max(abs(p) for p in z) < H12: break
            x = [c + l * p for c, p in zip(xq, z)]
            # is the q_c-subcube a cell?
            xc, lc = subcube(xq, l, x, kc); zc = [(p - q) / l for p, q in zip(xc, xq)]; tc = dot(zc, e2) / w
            half = sum(abs(p) for p in e2) * qc / 2 / w
            cell = max(abs(p) for p in zc) + qc / 2 <= (1 - sig) / 2 and abs(tc - nint(tc)) - half >= sig
            if not cell:
                xn, ln = subcube(xq, l, x, kr); sn = s ** 3; f1, G1, H1 = jet(ops, xn); en = unit(G1); xin = proj_perp(xi, en)
                f, A, e, ok = test_type(ops, xn, ln, xin, sn, 'ridge cube (%s)' % mode, stats); hist.append('%s s=1e%d %s' % (mode, int(mp.log10(sn)), 'ok' if ok else 'FAIL'))
                xq, l, xi, s = xn, ln, xin, sn
            else:
                f1, G1, H1 = jet(ops, xc); en = unit(G1); xin = proj_perp(e2, en); sn = s ** mpf('0.8')
                f, A, e, ok = test_type(ops, xc, lc, xin, sn, 'cell', stats); hist.append('cell s=1e%d %s' % (int(mp.log10(sn)), 'ok' if ok else 'FAIL'))
                xq, l, xi = xc, lc, xin
                if s < s00: s = sn
                else:
                    s1 = s ** mpf('0.25') * qc; fr = ortho_rest([e, xi]); E = [fr[0], fr[2], fr[1]] + fr[3:]
                    isl = I(xq, l, A, f, E, s1); base = ops; ops = ops + [isl]
                    where = random.choice(['saddle', 'island', 'tip', 'ring', 'equal', 'mu-edge', 'far'])
                    Rr, tp = isl.R, isl.tp; yy = [mpf(0)] * N; an = rnd(0, 6.28)
                    def setp(rad, h):
                        yy[0], yy[1] = rad * mp.cos(an), rad * mp.sin(an); d = unit([rnd(-1, 1) for _ in range(N - 2)]) if N > 3 else [mpf(random.choice([-1, 1]))]
                        for j in range(N - 2): yy[2 + j] = h * d[j]
                    if where == 'saddle':
                        setp(Rr * tp * mpf(10) ** rnd(-9, -.5), Rr * tp * mpf(10) ** rnd(-9, -.5)); yy[0] -= Rr * tp
                    if where == 'island': setp(Rr * tp * rnd(.9, 1.6), rnd(0, .12))
                    if where == 'tip': setp(Rr * tp * mpf(10) ** rnd(-2, 1), mpf(1) / 8 * (1 - mpf(10) ** rnd(-4, -1)))
                    if where == 'ring': setp(Rr * rnd(1, 2), rnd(0, .124))
                    if where == 'equal': setp(Rr * (isl.a) ** (mpf(2) / 3) * rnd(.5, 2), rnd(0, .1))
                    if where == 'mu-edge': setp(Rr * mpf(10) ** rnd(-5, 0), mpf(1) / 8 * (1 - mpf(10) ** rnd(-4, -1.5)))
                    if where == 'far': setp(rnd(.2, .35), rnd(0, .1))
                    # invert y(z): fixed point iteration z = y - (y(z)-z)
                    zz = list(yy)
                    for _ in range(60):
                        X = [c + l * sum(zz[m] * E[m][i] for m in range(N)) for i, c in enumerate(xq)]
                        ycur = isl.y(X, jet(base, X)[0]); dz = [p - q for p, q in zip(yy, ycur)]; zz = [p + q for p, q in zip(zz, dz)]
                        if norm(dz) < mpf(10) ** (-mp.dps // 4): break
                    x = [c + l * sum(zz[m] * E[m][i] for m in range(N)) for i, c in enumerate(xq)]
                    f1, G1, H1 = jet(ops, x)
                    with mp.workdps(900):
                        ev = eigsy(matrix(H1) * (l / A), eigvals_only=True); lam = (ev[0] + ev[N - 1])
                    b = isl.F(isl.y(x, jet(base, x)[0]))[3]; beta = max(s1, b); q = lam / beta
                    st = stats.setdefault('(6.3) ratio (lmax+lmin)/beta at ' + where, [0, 0, mpf(0), mpf('inf'), mpf('inf')]); st[0] += 1; st[1] += q < mpf(1) / 80; st[3] = min(st[3], q)
                    # Whitney cube: side so small that omega = l_W/A_W <= eta^2/C5^3 (normalized), here C5 := normalized |D^2| near x
                    eta = s1 / 160; C5 = 10 * max(opnorm_bound(H1) * l / A, s1, mpf(1)); Aw = norm(G1) / A
                    lw, kw = pow2_below(min(Aw * min(eta ** 2 / C5 ** 3, s0 ** mpf('1.5') / eta) / 100, mpf(1) / 4))
                    if where in ('saddle', 'island', 'tip'): lw, kw = pow2_below(lw * Rr * tp ** 2 * mpf('1e-3'))   # well inside the local scale
                    V = isl.F(isl.y(x, jet(base, x)[0]))[0]
                    if V <= isl.c and norm(yy[:2]) < Rr * tp: hist.append('point inside island, skipped'); break
                    xw, lW = subcube(xq, l, x, kw); f1, G1, H1 = jet(ops, xw); Aw = norm(G1); ew = unit(G1)
                    with mp.workdps(900):
                        EV, QQ = eigsy(matrix(H1) * (l / A)); zt = [QQ[i, N - 1] for i in range(N)]
                    zt = [mpf(p) for p in zt]; v = proj_perp(zt, ew) if abs(dot(zt, ew)) < 1 - mpf(10) ** -30 else proj_perp(E[2], ew)
                    v = proj_perp(v, ew); om = (lW / l) / (Aw / A); sw = (eta * om) ** (mpf(2) / 3)
                    f, A2, e, ok = test_type(ops, xw, lW, v, sw, 'Whitney cube (%s)' % where, stats); hist.append('island step, Whitney at %s s=1e%d %s' % (where, int(mp.log10(sw)), 'ok' if ok else 'FAIL'))
                    xq, l, xi, s, A = xw, lW, v, sw, A2
            if -mp.log10(l) + 3 * -mp.log10(s) > mp.dps * 0.8: hist.append('precision limit'); break
        print('chain %d (%.0fs):' % (ch, time.time() - t0), ' -> '.join(hist), flush=True)
    print('largest normalized third derivative |D^3 phi| l^2/A over all cubes tested:', mp.nstr(max(D3), 4))
    print('%-52s %6s %6s %14s %14s %14s' % ('test', 'count', 'fail', 'max |H|/s', 'min sum/s^1.5', 'min J/s^1.5'))
    for k, v in sorted(stats.items()): print('%-52s %6d %6d %14s %14s %14s' % (k, v[0], v[1], mp.nstr(v[2], 4), mp.nstr(v[3], 4), mp.nstr(v[4], 4)))

main()
