# Curated by Paata Ivanisvili
# Paper audit 1: a third rigorous verification of Proposition 5.1, written from the printed text only (Sections 3.3, 4.1, 4.2, 5.2, 5.3), in ball arithmetic with 96 bits (python-flint).
# No code of the programs of the paper is used.   Usage: python3 third_verify.py CERTIFICATE_FILE [first last]
import sys, math, time
from flint import arb, ctx
ctx.prec = 96; R4 = range(4)
def read(fn):
    t = [w for l in open(fn) if not l.startswith('#') for w in l.split()]; p = 0; out = []
    def f(m):
        nonlocal p
        v = [float(x) for x in t[p:p+m]]; p += m; return v
    while p < len(t):
        n, k, e, I, J, M = map(int, f(6)); assert k == 4 and e in (0, 1); c = dict(n=n, near=e); c['c1'], c['c2'], c['r'], c['R'] = f(4); c['a'] = [int(x) for x in f(4)]; q = f(16); c['T0'] = [q[4*i:4*i+4] for i in R4]; q = f(16); c['T1'] = [q[4*i:4*i+4] for i in R4]
        c['s'], c['t'] = f(4), f(4); c['eta'], c['Z'], *c['mu'] = f(6); c['om'] = [f(3) for _ in range(I)]; c['h'] = [f(2) for _ in range(J)]; c['F'] = [(int(d), int(m), z) for d, m, z in (f(3) for _ in range(M))]; out.append(c)
    return out
def hull(a, b): return arb(a).union(arb(b))
def posdef(M):                                                # Gaussian elimination, positive pivots
    M = [list(r) for r in M]; k = len(M)
    for i in range(k):
        if not M[i][i] > 0: return False
        for j in range(i + 1, k):
            f = M[j][i]/M[i][i]; M[j] = [M[j][q] - f*M[i][q] for q in range(k)]
    return True
def spectral(C):
    n = C['n']; T0, T1 = ([[arb(x) for x in r] for r in C[k]] for k in ('T0', 'T1')); s, t = [arb(x) for x in C['s']], [arb(x) for x in C['t']]; eta, Z = arb(C['eta']), arb(C['Z']); w = sum((arb(o[2]) for o in C['om']), arb(0))
    cross = lambda v: [[(v[j] if i == 0 else 0) + (v[i] if j == 0 else 0) for j in R4] for i in R4]; S, T = cross(s), cross(t); drop = lambda M, d: [[M[i][j] for j in R4 if j != d] for i in R4 if i != d]
    def M(nu, nu2, u, v):                                     # u (T0 + nu S + eta nu2 E) + v (T1 + nu T - Z nu2 E)
        Q = [[u*(T0[i][j] + nu*S[i][j]) + v*(T1[i][j] + nu*T[i][j]) for j in R4] for i in R4]; Q[0][0] += u*eta*nu2 - v*Z*nu2; return Q
    if not posdef(drop(T0, 0)): return 0
    nu = arb(1); L = 64
    for l in range(2, 200001, 2):
        nu = -nu*(l - 1)/(n + l - 3); la = l*(l + n - 2); Q = M(nu, nu*nu, arb(1), arb(la))
        if l == 2: Q[0][0] += w; Q = drop(Q, 1)
        if not posdef(Q): return 0
        if l == L:
            a = abs(nu).upper(); I, I2 = hull(-a, a), hull(0, (a*a).upper())
            if posdef(M(I, I2, arb(0), arb(1))) and posdef(M(I, I2, 1/arb(la), arb(1))): return L
            L *= 2
    return 0
class Fun:                                                    # the functions of Section 4.1 and their first derivatives with respect to (rho, D, c)
    def __init__(s, C, num):
        s.C = C; s.num = num; s.T0, s.T1 = ([[num(x) for x in r] for r in C[k]] for k in ('T0', 'T1')); s.s, s.t = [num(x) for x in C['s']], [num(x) for x in C['t']]; s.eta, s.Z = num(C['eta']), num(C['Z']); s.mu = [num(x) for x in C['mu']]
        s.om = [[num(x) for x in o] for o in C['om']]; s.h = [(x, num(x), num(y)) for x, y in C['h']]; s.F = [(d, m, num(z)) for d, m, z in C['F']]; s.r2, s.R2 = num(C['r'])**2, num(C['R'])**2; s.rows0 = s.T0; s.rows1 = s.T1
    def hats(s, lo): return sum((g for x, t, g in s.h if x > lo), s.num(0)), sum((g*t for x, t, g in s.h if x > lo), s.num(0))      # active nodes on an interval (lo, next node)
    def phi(s, x, D, c, G, Gt, grad):
        C = s.C; n = C['n']; a = C['a']; ix = 1/x; p = [x**k for k in a]; g = [q - 1 for q in p]; dg = [k*q for k, q in zip(a, p)]; E = 1 - D; b = c*E*ix; b1 = b - 1; c1 = c - 1; m1, m2 = s.mu[0] + s.mu[2]*c1, s.mu[1] + s.mu[3]*c1
        t0 = [sum(s.T0[i][j]*g[j] for j in R4) for i in R4]; t1 = [sum(s.T1[i][j]*dg[j] for j in R4) for i in R4]; sg = sum(s.s[i]*g[i] for i in R4); td = sum(s.t[i]*dg[i] for i in R4)
        P0 = sum(t0[i]*g[i] for i in R4) + 2*b1*sg + s.eta*b1*b1 - m1*g[0] - m2*b1 + (n - 1)*(Gt*ix - G); P1 = sum(t1[i]*dg[i] for i in R4) - G; P2 = -2*b*td; oo = []
        for al, be, w in s.om: q = g[0] - al*g[1] + be; P0 += w*q*q; oo.append(2*w*q)
        xs = [x**(d - 1) for d, m, z in s.F]
        for (d, m, z), y in zip(s.F, xs): Dm = D**(m - 1); zy = z*y; P0 += (n - 1)*zy*Dm*D; P1 += zy*(d*Dm*D - m*Dm*E); P2 += zy*m*Dm*E
        if not grad: return b, P0, P1, P2
        d1 = [q*ix for q in dg]; d2 = [k*q for k, q in zip(a, d1)]; bx, bD, bc = -b*ix, -c*ix, E*ix; q = 2*sg + 2*s.eta*b1 - m2
        A0 = [2*sum(t0[i]*d1[i] for i in R4) + 2*b1*sum(s.s[i]*d1[i] for i in R4) - m1*d1[0] - (n - 1)*Gt*ix*ix + q*bx, q*bD, q*bc - s.mu[2]*g[0] - s.mu[3]*b1]
        for (al, be, w), o in zip(s.om, oo): A0[0] += o*(d1[0] - al*d1[1])
        A1 = [2*sum(t1[i]*d2[i] for i in R4), s.num(0), s.num(0)]; A2 = [-2*bx*td - 2*b*sum(s.t[i]*d2[i] for i in R4), -2*bD*td, -2*bc*td]
        for (d, m, z), y in zip(s.F, xs):
            zy = z*y; zx = zy*(d - 1)*ix; Dm = D**(m - 1); Dn = (m - 1)*D**(m - 2) if m > 1 else 0; A0[0] += (n - 1)*zx*Dm*D; A0[1] += (n - 1)*zy*m*Dm; A1[0] += zx*(d*Dm*D - m*Dm*E); A1[1] += zy*(d*m*Dm - m*Dn*E + m*Dm); A2[0] += zx*m*Dm*E; A2[1] += zy*m*(Dn*E - Dm)
        return b, P0, P1, P2, A0, A1, A2, [bx, bD, bc]
    def two(s, x, D, c, G, Gt, th, t2, grad):
        q = s.phi(x, D, c, G, Gt, grad); b, P0, P1, P2 = q[:4]; K = s.Z*b*b + t2; A = x*x/s.r2 - 1; y = (1 - D)/x; B = s.R2*y*y - 1; u = P2 + th; v = u/(2*K); E = P1 + u*v/2; F1 = P0 - th*D + t2*B; F2 = F1 + A*E
        if not grad: return F1, F2
        A0, A1, A2, db = q[4:]; dB = [-2*s.R2*y*y/x, -2*s.R2*y/x, 0]; dA = [2*x/s.r2, 0, 0]; d1 = [A0[i] - (th if i == 1 else 0) + t2*dB[i] for i in range(3)]; d2 = [d1[i] + dA[i]*E + A*(A1[i] + v*A2[i] - v*v*2*s.Z*b*db[i]) for i in range(3)]; return F1, F2, d1, d2
def choose(f, x, D, c, G, Gt):                                # floating point: for each theta' of a list the best theta; no influence on the rigour
    b, P0, P1, P2 = f.phi(x, D, c, G, Gt, False); A = max(x*x/f.r2 - 1, 1e-13); B = max(f.R2*(1 - D)**2/x**2 - 1, 0.); k = f.Z*b*b; best = (1e300, 0., 0.); cand = [0.]
    if P1 < 0 and B > 0: cand.append(max(-P1*D*D/(B*B) - k, 0.))
    if P2 > 0:
        cand += [max(P2*math.sqrt(A*q/max(B, e))/2 - k, 0.) for q in (1., .3, .1) for e in (1e-8, 1e-3)]
        if P1 < 0: cand.append(max(1.0001*P2*P2/(-4*P1) - k, 0.))
    for t2 in cand:
        K = k + t2; ths = [0., max(2*K*D/A - P2, 0.), max(-P2, 0.)] + ([max(2*math.sqrt(-P1*K) - P2, 0.)] if P1 < 0 else [])
        for th in ths:
            u = -th*D + t2*B + A*max(P1 + (P2 + th)**2/(4*K), 0.) + 1e-7*t2
            if u < best[0]: best = (u, th, t2)
    return best[1], best[2]
def near(C, F, f):                                            # condition (P') on N: returns delta
    n = C['n']; tm = max([x for x, y in C['h']], default=0.)
    for k in range(7, 15):
        dl = 2.**-k
        if tm > 1 - dl: continue
        _, _, p1, p2 = f.phi(1., 0., 1., 0., 0., False); w = f.phi(1., 0., 1., 0., 0., True)[4][1]
        if p1 >= 0: return None
        up = 2*math.sqrt(-p1*f.Z) - p2; lo = max(w, 0., -p2 - 2*math.sqrt(-p1*f.Z))
        if up <= lo: return None
        for lam in (.5, .3, .7):
            th = lo + lam*(up - lo); N = 4; ok = True; z = arb(0)
            for i in range(-N, N):
                x = hull(1 + dl*i/N, 1 + dl*(i + 1)/N)
                for j in range(N):
                    c = hull(1 + dl*j/N, 1 + dl*(j + 1)/N)
                    for m in range(N):
                        D = hull(dl*m/N, dl*(m + 1)/N); q = F.phi(x, D, c, z, z, True)
                        if not (q[2] + (q[3] + th)**2/(4*F.Z*q[0]**2) < 0 and q[4][1] < th): ok = False; break
                    if not ok: break
                    H = hess(C, F, x, c)
                    if not (H[0] < 0 and H[2] < 0 and H[0]*H[2] - H[1]*H[1] > 0): ok = False
                    if not ok: break
                if not ok: break
            if ok: return dl
    return None
def hess(C, F, x, c):                                         # second derivatives of Phi_0(rho,0,c): rho rho, rho c, c c  (no gamma, no zeta, beta = 0)
    a = C['a']; g = [x**k - 1 for k in a]; g1 = [k*x**(k - 1) for k in a]; g2 = [k*(k - 1)*x**(k - 2) for k in a]; b = c/x; bx, bc, bxx, bxc = -c/x**2, 1/x, 2*c/x**3, -1/x**2; m1, m2 = F.mu[2]*(c - 1), F.mu[3]*(c - 1); dot = lambda u, v: sum((u[i]*v[i] for i in R4), arb(0)); T = lambda u: [sum((F.T0[i][j]*u[j] for j in R4), arb(0)) for i in R4]
    s0, s1, s2 = dot(F.s, g), dot(F.s, g1), dot(F.s, g2); xx = 2*dot(g1, T(g1)) + 2*dot(g2, T(g)) + 2*bxx*s0 + 4*bx*s1 + 2*(b - 1)*s2 + 2*F.eta*(bx*bx + (b - 1)*bxx) - m1*g2[0] - m2*bxx
    for al, be, w in F.om: q, q1, q2 = g[0] - al*g[1], g1[0] - al*g1[1], g2[0] - al*g2[1]; xx += 2*w*(q1*q1 + q*q2)
    return xx, 2*bxc*s0 + 2*bc*s1 + 2*F.eta*(bc*bx + (b - 1)*bxc) - F.mu[2]*g1[0] - F.mu[3]*bx - m2*bxc, 2*F.eta*bc*bc - 2*F.mu[3]*bc
def verify(C, limit=400000):
    n = C['n']; T0, T1 = C['T0'], C['T1']; ok = C['a'][:2] == [n - 1, n + 2] and all(T0[i][j] == T0[j][i] and T1[i][j] == T1[j][i] for i in R4 for j in R4) and C['Z'] > 0 and 0 < C['r'] < C['R'] and 1 <= C['c1'] <= C['c2'] and all(o[2] >= 0 for o in C['om']) and all(y >= 0 < x for x, y in C['h']) and all(m >= 1 and z >= 0 for d, m, z in C['F'])
    if C['near']: ok = ok and C['c1'] == 1 and C['mu'][:2] == [0, 0] and all(o[1] == 0 for o in C['om'])
    if not ok: return False, 'structure', 0, 0
    L = spectral(C)
    if not L: return False, '(S) not proved', 0, 0
    F, f = Fun(C, arb), Fun(C, float); r, R = C['r'], C['R']; dl = 0.; nodes = {r, R} | {x for x, y in C['h'] if r < x < R}
    if C['near']:
        dl = near(C, F, f)
        if dl is None: return False, '(P\') on N not proved', L, 0
        nodes |= {x for x in (1 - dl, 1., 1 + dl) if r < x < R}
    nodes = sorted(nodes); cnt = 0; ar2, aR2 = F.r2, F.R2
    def Dsup(x1, x2):                                         # upper bound of 1 - rho/H(rho) on [x1, x2]
        x = hull(x1, x2); q = (1 - ar2/(x*x)).upper(); H = ar2/x + ((q*(aR2 - ar2)).sqrt() if q > 0 else 0); v = float(max((1 - x1/H).upper(), (1 - x1/arb(R)).upper()) if not H < R else (1 - x1/H).upper()) + 1e-15; assert v == v; return v
    for x1, x2 in zip(nodes, nodes[1:]):
        G, Gt = F.hats(x1); gf, gtf = f.hats(x1); st = [(x1, x2, 0., min(max(Dsup(x1, x2), 0.), 1.), C['c1'], C['c2'])]
        while st:
            B = st.pop(); l1, u1, l2, u2, l3, u3 = B
            if l2 > Dsup(l1, u1): continue
            if C['near'] and l1 >= 1 - dl and u1 <= 1 + dl and u2 <= dl and u3 <= 1 + dl: continue
            cnt += 1
            if cnt > limit: return False, 'too many boxes at %r' % (B,), L, cnt
            m = [(l1 + u1)/2, (l2 + u2)/2, (l3 + u3)/2]; th, t2 = choose(f, *m, gf, gtf); Q = [hull(l1, u1), hull(l2, u2), hull(l3, u3)]; F1, F2, d1, d2 = F.two(*Q, G, Gt, arb(th), arb(t2), True); w1, w2 = F.two(*[arb(y) for y in m], G, Gt, arb(th), arb(t2), False); sp = []
            for i in range(3): dq = Q[i] - m[i]; e1, e2 = d1[i]*dq, d2[i]*dq; w1 += e1; w2 += e2; y = [float(e1.upper()), float(e2.upper())]; sp.append(max(y) if math.isfinite(sum(y)) else math.inf)
            if (F1 < 0 or w1 < 0) and (F2 < 0 or w2 < 0): continue
            if not all(math.isfinite(y) for y in sp): sp = [B[2*i+1] - B[2*i] for i in range(3)]
            i = max(R4[:3], key=lambda i: sp[i] if B[2*i] < m[i] < B[2*i+1] else -1.); p, q = list(B), list(B); p[2*i+1] = m[i]; q[2*i] = m[i]
            if p == list(B) or q == list(B): return False, 'box cannot be divided', L, cnt
            st += [tuple(p), tuple(q)]
    return True, ('delta = %g' % dl if C['near'] else '(P)'), L, cnt
if __name__ == '__main__':
    Cs = read(sys.argv[1]); lo, hi = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(Cs)); print('# Curated by Paata Ivanisvili'); good = tot = Lm = 0; t0 = time.time()
    for i in range(lo, min(hi, len(Cs))):
        ok, msg, L, cnt = verify(Cs[i]); good += ok; tot += cnt; Lm = max(Lm, L)
        if not ok or Cs[i]['near'] or len(sys.argv) > 3: print('%d n=%d %s: %s, L = %d, %d boxes' % (i, Cs[i]['n'], msg, 'PROVED' if ok else 'NOT PROVED', L, cnt), flush=True)
    print('n = %d: %d sets of multipliers, %d proved, %d boxes, largest L = %d, %.0f s' % (Cs[0]['n'], min(hi, len(Cs)) - lo, good, tot, Lm, time.time() - t0))
