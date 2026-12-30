# Curated by Paata Ivanisvili
# rounding of an SDP solution to a rational certificate (then checked by verify_cov.verify)
from find_cov import *
import verify_cov as V
from find_e import build as build_e
from math import ceil

SC = ('tau', 'taug', 'tauD', 'W1', 'W2', 'W3', 'W4', 'bb', 'p11', 'p12', 'p22', 'k0', 'h1', 'k', 'l', 'P0', 'J', 'a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'G', 'P', 'Qd', 'Qt',
      'U0', 'Ud', 'Ut', 'Bg', 'bg', 'Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD', 'DX', 'Dd', 'Dt', 'DY', 'DD', 'Dg', 'bD')
NONNEG = {'tau', 'taug', 'tauD', 'W1', 'W2', 'W3', 'W4', 'bb', 'p11', 'p22'}


DIG = [9]


def rs(x, nonneg=False, nd=None):
    """short decimal string of a float (nd significant digits)"""
    nd = nd or DIG[0]
    if nonneg and x < 0: x = 0.0
    if abs(x) < 1e-12: return '0'
    s = '%.*g' % (nd, x)
    return s


def expand(p, gc, Dc):
    """g-gc, D-Dc in the basis X,g,D (exact)"""
    z = {k: Q(w) for k, w in p.items()}
    z['h1'] += -2 * gc * z['U0'] - 2 * Dc * z['DX']; z['k'] += -2 * gc * z['Ud'] - 2 * Dc * z['Dd']; z['l'] += -2 * gc * z['Ut'] - 2 * Dc * z['Dt']
    z['P0'] += -gc * z['J'] - Dc * z['DY']
    z['k0'] += gc * gc * z['Bg'] - gc * z['bg'] + Dc * Dc * z['DD'] + 2 * gc * Dc * z['Dg'] - Dc * z['bD']
    z['bg'] += -2 * gc * z['Bg'] - 2 * Dc * z['Dg']; z['bD'] += -2 * Dc * z['DD'] - 2 * gc * z['Dg']
    for k in ('h1', 'k', 'l', 'P0', 'k0', 'bg', 'bD'): p[k] = str_q(z[k])


def round_e(P, md, d, c, exact):
    """solution of find_e.build -> exact multipliers in the basis (1,X,g,D,E_1,..): M=T Sh T', v=T r with T=A*Ts, A = centring (g-gc, D-Dc, E_a-c_a)"""
    gc, Dc = gcD(md['box'][3]); M_x = len(md['XF']); m = 4 + M_x; nd = 12 if md['n'] < 36 else 17; R = range(m); cen = [fmpq(0), fmpq(0), gc, Dc] + list(P.EXc)
    Tq = [[Q('%.9g' % z) for z in rw] for rw in P.Ts]; T = [[Tq[a][i] - (sum((cen[b] * Tq[b][i] for b in R), fmpq(0)) if a == 0 else 0) for i in R] for a in R]
    for a in range(1, m): d['Sh:%d:%d' % (a, a)] += getattr(P, 'e1', 0.0)            # repair of the spectral blocks S_j
    Sq = [[Q('%.*g' % (nd, d['Sh:%d:%d' % (min(a, b), max(a, b))])) for b in R] for a in R]; H = [[sum((T[a][i] * Sq[i][j] for i in R if T[a][i] != 0), fmpq(0)) for j in R] for a in R]
    M = [[sum((H[a][j] * T[b][j] for j in R if T[b][j] != 0), fmpq(0)) for b in R] for a in R]; shift = d.get('k0', 0.0)
    exact.update(k0=M[0][0] + Q('%.6g' % shift), h1=2 * M[0][1], bg=2 * M[0][2], bD=2 * M[0][3], a1=M[1][1], U0=M[1][2], Bg=M[2][2], DX=M[1][3], Dg=M[2][3], DD=M[3][3])
    vec = lambda nm: [sum((T[a][i] * Q('%.*g' % (nd, d['r%s:%d' % (nm, i)])) for i in R if T[a][i] != 0), fmpq(0)) for a in R]
    vd, vt, vY, vk = vec('d'), vec('t'), vec('Y'), vec('k'); vp = vec('p') if md['ph'] else None; r12 = lambda z: str_q(Q('%.12g' % d[z]))
    exact.update(k=2 * vd[0], a2=2 * vd[1], Ud=vd[2], Dd=vd[3], l=2 * vt[0], a3=2 * vt[1], Ut=vt[2], Dt=vt[3], P0=vY[0], P=vY[1], J=vY[2], DY=vY[3])
    # repair of the constant block: the multipliers of (X-lo)(hi-X)>=0 are raised a little for every mean X: +e0 in the scaled diagonal entry of X, -e0 in the entry (1,1), which has slack .25a (a>0) resp. .02|a|
    e0 = ((0.015 * d['a'] if d['a'] > 0 else 1e-4) if md.get('vm') else 5e-4) * getattr(P, 'e0m', 1.0)
    for i_, X in enumerate('kgDabcd'[:3 + M_x]):
        nm = 'sg:%s-:%s+' % (X, X)
        if nm in d: d[nm] += e0 / P.cs_[i_ + 1] ** 2
    c['kap'] = dict(k1=str_q(2 * vk[0]), kX=str_q(vk[1]), kG=str_q(vk[2]), kD=str_q(vk[3]), kk=r12('kk'), kd=r12('kd'), kt=r12('kt'), kY=r12('kY'))
    for nm in ('Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD'): exact[nm] = fmpq(0); d[nm] = 0.0
    if M_x:
        c['xf'] = md['XF']; c['xm'] = []
        for a in range(4, m):
            z = dict(ee=M[a][a], e1=2 * M[0][a], eX=M[1][a], eG=M[2][a], eD=M[3][a], ed=vd[a], et=vt[a], eY=vY[a], ek=vk[a]); z.update({'x%d' % b: M[a][4 + b] for b in range(a - 4)})
            if vp: z['ep'] = vp[a]
            c['xm'].append({k_: str_q(w) for k_, w in z.items()})
    def psdm(T4, pre):
        r = range(3 + M_x); Sh = np.array([[d['%s:%d:%d' % (pre, min(a, b), max(a, b))] for b in r] for a in r]); e0 = max(0.0, -np.linalg.eigvalsh(Sh)[0]) + 2e-8; t = [[Q('%.9g' % z) for z in rw] for rw in T4]
        q_ = [[Q('%.*g' % (nd, Sh[a][b] + (e0 if a == b else 0))) for b in r] for a in r]; h_ = [[sum((t[a][i] * q_[i][j] for i in r if t[a][i] != 0), fmpq(0)) for j in r] for a in r]
        return [[sum((h_[a][j] * t[b][j] for j in r if t[b][j] != 0), fmpq(0)) for b in r] for a in r]
    BB = {k_: psdm(P.Tk[k_], 'Bh%d' % k_) for k_ in P.Tk}
    if M_x: c['BE'] = {str(k_): [[str_q(z) for z in rw] for rw in B] for k_, B in BB.items()}
    else:
        z6 = lambda B: (B[0][0], B[0][1], B[1][1], B[0][2], B[1][2], B[2][2]); exact.update(zip(('Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD'), z6(BB[2]))); c['Bk'] = {str(k_): [str_q(z) for z in z6(B)] for k_, B in BB.items() if k_ > 2}
        for nm in ('Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD'): d[nm] = fl(exact[nm])
    if vp:
        N = len(md['knots']) - 1; c['phi'] = dict(Dc=str_q(Dc), p1=str_q(vp[0]), pX=str_q(vp[1]), pG=str_q(vp[2]), pD=str_q(vp[3]), pp=r12('phpp'), pd=r12('phd'), pt=r12('pht'), pY=r12('phY'), pk=r12('phk'), BP=[[str_q(z) for z in rw] for rw in psdm(P.Tk[2], 'Bp2')],
                                                  **{nm: [rs(d['%s:%d:%d' % (nm, i, e)], True, 10) for i in range(N) for e in range(2)] for nm in ('pu', 'pl', 'pq')})


def to_cert(P, asafe=0.5, qsafe=0.5):
    md = P.meta; N = len(md['knots']) - 1; DIG[0] = 9 if md['n'] < 36 else 12
    d = dict(zip(P.names, P.x))
    c = dict(n=md['n'], box=[str_q(b) for b in md['box']], i0=str_q(md['iota0']), kn=[str_q(k) for k in md['knots']])
    if md.get('vm'): c['a'] = rs(d['a'] * 0.5 if d['a'] > 0 else (1.2 if not md.get('big_') else 1.04) * d['a'] - (1e-5 if not md.get('big_') else 3e-6), nd=5)
    else: c['a'] = rs(max(0.0, d['a']) * asafe, nd=3) if md.get('afix') is None else rs(1.25 * float(md['afix']), nd=4)
    if md.get('rR') is not None: c['rR'] = [str_q(md['geo']['r']), str_q(md['geo']['R'])]
    if md.get('vm'): c['q'] = rs(d['q'] * 0.98, nd=6)
    else: c['q'] = rs(max(0.0, d['q']) * (qsafe if md.get('afix') is None else 0.9), nd=3)
    # move part of the slack of the constant block into the pointwise test (k0 enters E with -1 and Omega with +1)
    if hasattr(P, 'EXc'): d['k0'] = 0.0
    if md.get('vm'): d['k0'] -= 0.25 * d['a'] if d['a'] > 0 else -(0.1 if not md.get('big_') else 0.02) * d['a'] + (5e-6 if not md.get('big_') else 1e-6)
    else: d['k0'] -= 0.25 * max(0.0, d['a']) if md.get('afix') is None else 0.12 * abs(float(md['afix']))
    exact = {}
    full = hasattr(P, 'EXc')
    if full: round_e(P, md, d, c, exact)
    elif hasattr(P, 'Ts'):                                            # hat variables: S = T Sh T', B_k = T_k Bh_k T_k' in exact arithmetic
        def back(T, Sh, bump):
            k0 = range(len(T)); Tq = [[Q('%.6g' % z) for z in rw] for rw in T]; e0 = max(0.0, -np.linalg.eigvalsh(Sh)[0]) + bump if bump else 0.0
            Sq = [[Q('%.*g' % (12 if md['n'] < 36 else 17, Sh[min(a, b)][max(a, b)] + (e0 if a == b else 0))) for b in k0] for a in k0]
            return [[sum((Tq[a][i] * Sq[i][j] * Tq[b][j] for i in k0 for j in k0 if Tq[a][i] != 0 and Tq[b][j] != 0), fmpq(0)) for b in k0] for a in k0]
        sym = lambda pre, k0=3: np.array([[d['%s:%d%d' % (pre, min(a, b), max(a, b))] for b in range(k0)] for a in range(k0)])
        XF = md.get('XF') or []; M_x = len(XF)
        M_ = back(P.Ts, sym('Sh'), 0)
        exact.update(a1=M_[0][0], U0=M_[0][1], Bg=M_[1][1], DX=M_[0][2], Dg=M_[1][2], DD=M_[2][2])
        if M_x:                                                     # extra step functions: kernels on the long vector (f,g,D,E..); expansion of the identities with respect to the centring constants of g and D
            c['xf'] = XF; c['BE'] = {}; c['xm'] = []; gc, Dc = gcD(md['box'][3])
            for k_ in P.Tk:
                T4 = np.zeros((3 + M_x, 3 + M_x)); T4[:3, :3] = P.Tk[k_]
                for a_ in range(M_x): T4[3 + a_, 3 + a_] = P.txk[k_][a_]
                c['BE'][str(k_)] = [[str_q(z) for z in rw] for rw in back(T4, sym('Bh%d' % k_, 3 + M_x), 2e-8)]
            for a_ in range(M_x):
                z = {nm: Q(rs(d['e%s%s' % ('ab'[a_], nm)], nd=12)) for nm in ['E', '1', 'X', 'G', 'D', 'd', 't', 'Y', 'k'] + ['x%d' % b_ for b_ in range(a_)]}
                z['1'] += -2 * gc * z['G'] - 2 * Dc * z['D']; c['xm'].append({(nm if nm[0] == 'x' else 'ee' if nm == 'E' else 'e' + nm): str_q(w) for nm, w in z.items()})
            for nm in ('Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD'): d[nm] = 0.0; exact[nm] = '0'
        for k_ in P.Tk if not M_x else ():
            M_ = back(P.Tk[k_], sym('Bh%d' % k_), 2e-8); z = [M_[0][0], M_[0][1], M_[1][1], M_[0][2], M_[1][2], M_[2][2]]
            if k_ == 2: exact.update(zip(('Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD'), z))
            else: exact['BK%d' % k_] = z
        for q in exact:
            if not isinstance(exact[q], (list, str)): d[q] = fl(exact[q])
    # diagonal repair of the small PSD blocks (float eigenvalues, the exact test follows in the verifier)
    Bm = np.array([[d['Bff'], d['Bfg'], d['BfD']], [d['Bfg'], d['Bgg'], d['BgD']], [d['BfD'], d['BgD'], d['BDD']]])
    e_ = max(0.0, -np.linalg.eigvalsh(Bm)[0]) + 2e-8
    if not exact:
        for z in ('Bff', 'Bgg', 'BDD'): d[z] += e_
    e_ = max(0.0, -np.linalg.eigvalsh(np.array([[d['p11'], d['p12']], [d['p12'], d['p22']]]))[0]) + 2e-8
    for z in ('p11', 'p22'): d[z] += e_
    p = {k: (str_q(exact[k]) if k in exact else rs(d[k], k in NONNEG)) for k in SC}; gc, Dc = gcD(md['box'][3])
    if not full: expand(p, gc, Dc)
    # expand g-gc, D-Dc exactly
    for nm, L_ in (('psi', N + 1), ('y1', N + 1), ('N', N + 1), ('eta', N)):
        p[nm] = [rs(d['%s:%d' % (nm, i)], nm != 'psi') for i in range(L_)]
    if md.get('big_'):                                               # keep N(x) strictly positive (relative to 1+f), so that H below is finite
        p['N'] = [rs(max(d['N:%d' % i], 0.0) + 1e-9 * (1 + fl(kq) ** (1 - md['n'])) ** 0.5) for i, kq in enumerate(md['knots'])]
    for nm in ('la', 'ga', 'be'):
        p[nm] = [rs(d['%s:%d:%d' % (nm, i, e)], True, 7 if md['n'] < 36 else 10) for i in range(N) for e in range(2)]
    # H: smallest admissible value, rounded up
    kn = md['knots']; H_ = []
    bb = Q(p['bb']); Nx = [Q(z) for z in p['N']]; iR = 1 / md['geo']['R']; i0 = md['iota0']
    for i in range(N):
        h = kn[i + 1] - kn[i]; c_ = Q(p['eta'][i]) + bb - (Q(p['psi'][i + 1]) - Q(p['psi'][i])) / h; dN = (Nx[i + 1] - Nx[i]) / h
        need = max((c_ - dN * d_) ** 2 / (4 * Nx[k]) for k in (i, i + 1) for d_ in (iR - i0, kn[k] - i0)) if min(Nx[i], Nx[i + 1]) > 0 else fmpq(0)
        need -= bb + (Q(p['y1'][i + 1]) - Q(p['y1'][i])) / h
        H_.append(str_q(fmpq((need * 10 ** 9).ceil(), 10 ** 9)) if need > 0 else '0')
    p['H'] = H_
    c['p'] = p
    if full:
        for nm in ('ks', 'l-', 'l+', 'g-', 'g+'):
            if nm + ':0:0' in d:                                     # small bump of ks: the entry (kappa,kappa) of E must stay strictly positive where f is huge (cost 2e-6(1+f) in the entry (1,1), covered by epso)
                bp = 2e-6 / max(1e-6, 0.5 * (fl(md['geo']['ih']) - fl(md['geo']['il']))) ** 2 if nm == 'ks' else 0.0
                c[nm] = [rs(d['%s:%d:%d' % (nm, i, e)] + bp * (1 + fl(kn[i + e]) ** (1 - md['n'])), True) for i in range(N) for e in range(2)]
        if md.get('mur') is not None: c['mu'] = [str_q(z) for z in md['mur']]; c['mm'] = {z: rs(d[z], True) for z in ('m-', 'm-a', 'm-b', 'm+', 'm+a', 'm+b') if z in d}
    elif md.get('kp'):                                                # kappa multipliers, expanded with respect to the centring constants of g and D
        kz = {z: Q(rs(d[z])) for z in ('kk', 'k1', 'kX', 'kG', 'kD', 'kd', 'kt', 'kY')}; kz['k1'] += -2 * gc * kz['kG'] - 2 * Dc * kz['kD']; c['kap'] = {z: str_q(w) for z, w in kz.items()}
        if md.get('mur') is not None: c['mu'] = [str_q(z) for z in md['mur']]; c['mm'] = {z: rs(d[z], True) for z in ('m-', 'm-a', 'm-b', 'm+', 'm+a', 'm+b') if z in d}
        for nm in ('ks', 'l-', 'l+', 'g-', 'g+'):
            if nm + ':0:0' in d: c[nm] = [rs(d['%s:%d:%d' % (nm, i, e)], True) for i in range(N) for e in range(2)]
    c['zl'] = [nm.split(':')[1:] + [rs(v, True)] for nm, v in d.items() if nm.startswith('zl:') and v > 1e-9]
    if md.get('gm'): c['gm'] = 1
    if md.get('vm'): c['vm'] = 1
    if md.get('irange') is not None: c['iota'] = [str_q(z) for z in md['irange']]
    if md.get('ce'): c['ce'] = md['ce']; c['pe'] = rs(d['pe'], True)
    if md.get('ul'): c['ul'] = 1
    if 'vV' in d: c['vV'] = rs(d['vV'], True)
    for z in ('vG', 'vY', 'vD'):
        if z in d: c[z] = rs(d[z], True)
    c['cap'] = [[int(nm.split(':')[1]), nm.split(':')[2], rs(v, True)] for nm, v in d.items() if nm.startswith('cap:') and v > 1e-12]
    if md.get('V1') is not None: c['V1'] = str_q(md['V1'])
    if md.get('V1ap'): c['V1ap'] = 1
    c['tr'] = [[nm.split(':')[1], rs(v, True)] for nm, v in d.items() if nm.startswith('tT:') and v > 1e-9]
    c['pb'] = [nm.split(':')[1:] + [rs(v, True)] for nm, v in d.items() if nm.startswith('pb:') and v > 1e-9]
    bk = sorted(set(int(nm[2:].split(':')[0]) for nm in d if nm.startswith('BK')))
    if any(isinstance(w, list) for w in exact.values()): c['Bk'] = {q[2:]: [str_q(z) for z in w] for q, w in exact.items() if isinstance(w, list)}
    if bk:
        c['Bk'] = {}
        for k_ in bk:
            z = {q: d['BK%d:%s' % (k_, q)] for q in ('ff', 'fg', 'gg', 'fD', 'gD', 'DD')}
            Mx = np.array([[z['ff'], z['fg'], z['fD']], [z['fg'], z['gg'], z['gD']], [z['fD'], z['gD'], z['DD']]])
            e_ = max(0.0, -np.linalg.eigvalsh(Mx)[0]) + 2e-8
            for q in ('ff', 'gg', 'DD'): z[q] += e_
            c['Bk'][str(k_)] = [rs(z[q]) for q in ('ff', 'fg', 'gg', 'fD', 'gD', 'DD')]
    c['lat'] = [nm.split(':')[1:] + [rs(v, True)] for nm, v in d.items() if nm[:4] in ('lat:', 'lt:e', 'lt:r') and v > 1e-9]
    c['wu'] = [[nm.split(':')[1], rs(v, True)] for nm, v in d.items() if nm[:3] in ('WU:', 'wu:') and v > 1e-9]
    c['sg'] = [nm.split(':')[1:] + [rs(v, True)] for nm, v in d.items() if nm.startswith('sg:') and v > 1e-9]
    return c


def str_q(q):
    """fmpq with terminating decimal expansion -> string"""
    if isinstance(q, str): return q
    d = int(q.q); k = 0
    while (10 ** k) % d: k += 1
    v = int(q.p) * (10 ** k // d); s = '-' if v < 0 else ''; v = abs(v)
    return s + str(v) if k == 0 else '%s%d.%0*d' % (s, v // 10 ** k, k, v % 10 ** k)


def attempt(n, box, theta, verbose=False, **kw):
    """returns (status, cert or reason)"""
    t0 = time.time()
    P = (build_e if kw.pop('new', False) else build)(n, box, theta, **kw)
    if isinstance(P, str): return 'empty', P, None
    tb = time.time() - t0
    P.solve()
    d = dict(zip(P.names, P.x)); P.tb = tb
    if P.meta['vm']:
        if not np.isfinite(P.x).all() or P.status in ('PrimalInfeasible', 'DualInfeasible') or d['mv'] < 0.02: return 'fail', 'sdp %s' % P.status, P
    elif P.meta.get('amar') is not None:
        if not np.isfinite(P.x).all() or P.status in ('PrimalInfeasible', 'DualInfeasible') or d['mv'] < 0.02: return 'fail', 'sdp mv=%.2g %s' % (d['mv'], P.status), P
    elif not np.isfinite(P.x).all() or max(d['a'] if P.meta['afix'] is None else 0, d['q']) < 1e-7: return 'fail', 'sdp a=%.2g q=%.2g %s' % (d['a'], d['q'], P.status), P
    t1 = time.time(); todo = [(1.0, 0.0)]; seen = set(); msg = ''
    while todo:                                                     # rounding; if the constant or a spectral block fails by a little, repeat with a larger repair (these checks come first and are cheap)
        P.e0m, P.e1 = todo.pop(0); seen.add((P.e0m, P.e1)); c = to_cert(P)
        try:
            st = {}
            res = V.verify(c, theta, stats=st, V1=P.meta.get('V1'))
            P.tv = time.time() - t1; P.stats = st
            if res[0] == 'ok' and (res[1] > 0 or res[2] > 0): return 'ok', c, P
            return 'fail', 'verify gives ' + str(res), P
        except V.Fail as e:
            msg = msg or str(e); P.tv = time.time() - t1; m_ = str(e)
            if hasattr(P, 'EXc') and len(seen) < 6:
                e1a, e1b = (1e-5, 1e-2) if d['mv'] > 10 else (1e-6, 5e-4) if P.meta['vm'] and d['a'] > .02 else (1e-7, 1e-6)          # a solution with a large margin allows larger repairs
                nx = (min(P.e0m * 8, 64.0), P.e1) if 'constant' in m_ else (P.e0m, max(e1a, 10 * P.e1)) if 'spectral' in m_ and P.e1 < e1b else None
                if nx is not None and nx not in seen: todo.append(nx)
    return 'fail', 'verify: ' + msg, P


if __name__ == '__main__':
    th = Q('1')
    for n, box in ((16, ('1', '1.02', '1.08', '1.1')), (16, ('1', '1.04', '1.08', '1.12')), (16, ('1.1', '1.18', '1', '1.08')), (16, ('0.96', '1', '1.13', '1.17')), (16, ('1', '1.04', '1.2', '1.24')), (16, ('1', '1.08', '1.4', '1.48')),
                   (25, ('0.996', '1', '1.004', '1.008')), (25, ('0.98', '1', '1.02', '1.04')), (25, ('0.95', '0.97', '1.05', '1.07'))):
        for N, sub in ((20, 5), (18, 7), (14, 7)):
            st, c, P = attempt(n, [Q(b) for b in box], th, N=N, sub=sub)
            print(n, box, 'N', N, st, c if isinstance(c, str) else 'cert %d bytes' % len(json.dumps(c)), '' if P is None else (P.status, 'a %.4g q %.4g' % (P.x[0], P.x[1]), 'tb %.2f ts %.2f tv %.2f' % (P.tb, P.time, getattr(P, 'tv', 0)), getattr(P, 'stats', '')), flush=True)
