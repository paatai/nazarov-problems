# Curated by Paata Ivanisvili
"""Rigorous verification of the n = 4 certificates (exact rationals; arb balls only for pi, square and cube roots).
Checks for one record, following main.tex Sections 5 and 6:
  geometry        L,H,C_-,C_+,c_-,c_+,z_-,z_+ outward from the box (k,s,c) and, if present, from r_* >= r0
  signs           all multipliers that must be nonnegative
  (matrix)        2x2 matrices at both ends of every segment, both ends of c, z = z_- and z = cx
  spectral        q_j >= theta for j = 2..160 and the tail condition
  axial           G_*(c) <= 2 G_0(c,r_*) - costs  for all r_* in [r0,r1], both ends of c
  Test pd         4x4 matrix in (1,d,t,Y) positive definite on every whole segment, both ends of c (Bernstein + bisection)
Conclusion: V < eps for every nonball with parameters in the box (contradiction if eps = 0).
usage:  python3 n4_verify.py certs.json [first last]
"""
import json, sys, time
from math import comb
from flint import fmpq, fmpq_poly, arb, fmpz
import n4_geom as G, n4_axial as AX

SC = ['As', 'R', 'Ts', 'Ds', 'Es', 'Fs', 'Gs', 'Ps', 'Qd', 'Ws', 'B', 'tau', 'U1', 'U2', 'Z', 'th']
SE = ['Js', 'Os', 'hX', 'hd', 'ht', 'W1', 'W2']
GC = ['psi', 'N', 'b', 'y', 'a0', 'ga', 'eta', 'Hx']
GE = ['mu', 'nu', 'be']
POS_S = ['Ds', 'Es', 'Fs', 'B', 'tau', 'U1', 'U2', 'Z', 'th']
POS_G = ['N', 'b', 'y', 'a0', 'ga', 'eta', 'Hx']
Z0 = fmpq(0)
BIN = [[comb(n, k) for k in range(n + 1)] for n in range(40)]

class Fail(Exception):
    segs = None
def need(c, msg):
    if not c: raise Fail(msg)

def bern_pos(p, depth=0, maxdepth=7):
    """strict positivity of an fmpq_poly on [0,1] by Bernstein coefficients with bisection"""
    n = p.degree()
    if n < 0: return False
    co = [p[i] for i in range(n + 1)]
    if co[0] <= 0 or sum(co, Z0) <= 0: return False
    b = BIN[n]
    ok = True
    for k in range(n + 1):
        s = Z0
        for i in range(k + 1): s += co[i] * fmpq(BIN[k][i], b[i])
        if s <= 0: ok = False; break
    if ok: return True
    if depth >= maxdepth: return False
    half = fmpq_poly([Z0, fmpq(1, 2)]); half2 = fmpq_poly([fmpq(1, 2), fmpq(1, 2)])
    return bern_pos(p(half), depth + 1, maxdepth) and bern_pos(p(half2), depth + 1, maxdepth)

def spectral(S, eps):
    th = S['th']
    q = {}
    for j in range(2, 161, 2):
        r = fmpq((-1)**(j // 2), j + 1); la = j * (j + 2); t = -la * r
        v = S['As'] + S['R'] * r + (S['Ts'] - S['tau']) * t - S['Ds'] * r * r + S['Es'] * r * t - S['Fs'] * t * t + S['B'] * la
        if j == 2: v += -S['Gs'] + S['Z'] + 2 * (S['Ps'] + S['Qd'] * r + S['Ws'] * t)
        need(v >= th, f'q_{j}'); q[j] = v
    r = fmpq(1, 161); la = 160 * 162
    sg = S['B'] - S['Fs'] - abs(S['Ts'] - S['tau']) * r - S['Ds'] * r * r / la - S['Es'] * r * r
    need(sg >= 0, 'sigma'); need(S['As'] - abs(S['R']) * r + sg * la >= th, 'tail')
    return q, sg

def tP(p, h):
    """int_0^pi P |xi|^-3 / int_0^pi P, P = sin^2 cos^(2p) sin^(2h), p >= 2 (own test: K lies in the slab |y.e| <= r_*, so f <= r_*^3/|xi|^3)"""
    a = arb(p + h) + arb(1) / 2; b = arb(p) + arb(1) / 2
    return arb(p - 1).gamma() * arb(p + h + 2).gamma() / (a.gamma() * b.gamma())

def axial_ok(ax, S, q, sg, g, r0, r1, cs, Gs, fix=None):
    """returns nothing, raises Fail if G_*(c) is not justified on [r0,r1]"""
    w0, w1, qq, b = ax['w0'], ax['w1'], ax['q'], ax['b'] + [Z0]
    need(w0 >= 0 and w1 >= 0 and qq >= 0, 'axial signs')
    need(qq > 0 or all(x == 0 for x in b), 'q=0 but b != 0')
    L, H, th = g['L'], g['H'], S['th']
    Dst = 3 + 12 * H**3 * (H * H / L**2 - 1) / (H**3 - L**3)
    d = {j: w0 * (-1)**(j // 2) - w1 / (j + 1) for j in range(2, 161, 2)}
    sM = sN = Z0; sU = Z0; sT = arb(0)
    for typ, p, h, w in ax['wt']:
        need(w >= 0 and p + h <= 80 and (typ == 4 or (typ == 5 and h >= 1) or (typ == 6 and p >= 2)), 'axial weight')
        M, SS = AX.rows(p, h)
        if typ == 4:
            sM += w
            for i, m in enumerate(M): d[2 * i + 2] += w * m
        elif typ == 6:
            sU += w; sT += arb(w) * tP(p, h)
            for i, m in enumerate(M): d[2 * i + 2] -= w * m
        else:
            sN += w
            for i, m in enumerate(M): d[2 * i + 2] += w * (Dst * m - SS[i])
    for i in range(1, 13): d[2 * i] += (b[i - 1] if i - 1 < 12 else Z0) - (b[i] if i < 12 else Z0)
    d[2] += qq
    cost = sum((x * x for x in b), Z0) / qq if qq > 0 else Z0
    for j in d:
        if d[j] != 0:
            need(q[j] > th, 'q_j > theta in axial cost'); cost += d[j]**2 / (q[j] - th)
    if w0 > 0 or w1 > 0:
        need(sg > 0 and S['As'] - abs(S['R']) / 161 >= th, 'axial tail'); cost += (w0 + w1 / 163)**2 / (324 * sg)
    for e, c in enumerate(cs):
        const = -2 * w0 + 2 * w1 - 2 * sM + 2 * sU + 2 * sN * (-Dst + (Dst - 3) * L**3) - cost - Gs[e]
        best = None; PC = 6 if sU > 0 else 1
        for pc in range(PC):               # on each piece the concave term -2 sT r^3 is replaced by its chord
            ra, rb = r0 + (r1 - r0) * pc / PC, r0 + (r1 - r0) * (pc + 1) / PC
            sl = -2 * sT * (rb * rb + ra * rb + ra * ra)            # slope of the chord
            F = lambda r: 2 * w0 * c / r + 2 * sM * r**3 - arb(2 * w1 * (1 + 2 * c) / 3) * arb(r).root(3) - 2 * sT * ra**3 + sl * (r - ra)
            dF = lambda r: -2 * w0 * c / r**2 + 6 * sM * r**2 - arb(2 * w1 * (1 + 2 * c) / 9) * arb(r).root(3) / r + sl
            a, z = ra, rb                  # convex in r: minimise by bisection on the sign of dF, then use the tangent there
            for _ in range(40):
                m = (a + z) / 2; m = fmpq(int((m * 10**14).p // (m * 10**14).q), 10**14)
                if dF(m) > 0: z = m
                else: a = m
            rt = min(max(a, ra), rb)
            low = arb(F(rt)) + min((arb(dF(rt)) * (ra - rt)).lower(), (arb(dF(rt)) * (rb - rt)).lower())
            if best is None or bool(low < best): best = low
        if fix is not None: fix.append(best + const + Gs[e]); continue
        need(bool(best + const >= 0), f'axial right side at endpoint {e}: {(best + const).str(5)}')

def zlow(g, xs, useJ):
    """lower bound of z on the segments (values at both ends of an affine function): z_- or c_- * minorant of 1/J"""
    if not useJ: return [(g['zm'], g['zm'])] * (len(xs) - 1)
    return [(g['cm'] * a, g['cm'] * b) for a, b in G.inv_J_minorant(g['L'], g['H'], xs)]

def entries(S, E, F, FE, xs, g, cs, Gs, eps, q3, zl, i, e):
    """entries of the symmetric matrix of D (Test pd) in (1,d,t,Y) on segment i for c = cs[e], after the congruence diag(x^6,1,1,1); fmpq_poly in x"""
    H, u, v = g['H'], g['u'], g['v']; zp = g['zp']; K2 = 9 * (v**3 - 1) / 4; th = S['th']
    x = fmpq_poly([0, 1]); one = fmpq_poly([1]); x2 = x * x; x3 = x2 * x; x6 = x3 * x3; X6 = x3 - x6                   # x^6 X = x^3 - x^6
    a, bb = xs[i], xs[i + 1]; h = bb - a; c = cs[e]
    zm = fmpq_poly([zl[i][0] - (zl[i][1] - zl[i][0]) * a / h, (zl[i][1] - zl[i][0]) / h])       # affine lower bound of z on this segment
    lin = lambda f: fmpq_poly([f[i] - (f[i + 1] - f[i]) * a / h, (f[i + 1] - f[i]) / h])         # affine function of x
    f = {k: lin(F[k]) for k in GC}
    if 'phi' in F: f['psi'] = F['psi'][i] + F['phi'][i] * (x - a) + (F['phi'][i + 1] - F['phi'][i]) / (2 * h) * (x - a)**2
    fe = {k: lin(FE[e][k]) for k in GE}; se = E[e]; ee = c * x - 1; Sx = 1 + 2 * H * H * x2
    c0 = f['eta'] * ee - 3 * x * f['b'] * ee - 3 * x * f['y'] - f['Hx'] * (1 / g['L']**2 - x2) \
        + (eps * th + Gs[e]) - (f['a0'] + f['ga'] * (1 - zm)) * ee - fe['mu'] * (1 - zm) - fe['nu'] * (zp - 1) - fe['be'] * Sx \
        + S['U1'] * c / g['Cp'] - S['U2'] * c / g['Cm']
    D00 = x6 * x6 * c0 - (S['As'] + S['Z'] * K2 + 3 * q3) * X6 * X6 - se['hX'] * X6 * x6 \
        + (S['U2'] - S['U1'] + se['W1'] * u * u - se['W2'] * v * v) * x6 * x2 + (se['W2'] - se['W1']) * x6
    D01 = (x6 * (f['eta'] * (ee - 1) + 3 * x * f['b'] - se['hd'] + f['a0'] + f['ga'] * (1 - zm) - f['ga'] * ee - fe['mu'] + fe['nu'] - fe['be'] * Sx) - S['R'] * X6) / 2
    D02 = (x6 * (-f['psi'] - se['ht'] + fe['be']) - S['Ts'] * X6) / 2
    D03 = -(S['Ps'] * X6 + se['Js'] * (one - x6) + se['Os'] * x6)
    D11 = -f['eta'] + S['Ds'] + f['ga']; D12 = (f['N'] - S['Es']) / 2
    return D00, D01, D02, D03, D11, D12, -S['Qd'], S['Fs'], -S['Ws'], S['Gs']

def pointwise(S, E, F, FE, xs, g, cs, Gs, eps, q3, nseg_stats, zl):
    GG = S['Gs']; need(GG > 0, 'G_s'); FF = S['Fs'] - S['Ws']**2 / GG; need(FF > 0, 't pivot'); badseg = set()
    for i in range(len(xs) - 1):
        a, bb = xs[i], xs[i + 1]; sub = fmpq_poly([a, bb - a])
        for e in range(len(cs)):
            D00, D01, D02, D03, D11, D12, D13, _, D23, _ = entries(S, E, F, FE, xs, g, cs, Gs, eps, q3, zl, i, e)
            # eliminate Y, then t
            A00 = D00 - D03 * D03 / GG; A01 = D01 - D03 * D13 / GG; A02 = D02 - D03 * D23 / GG
            A11 = D11 - D13 * D13 / GG; A12 = D12 - D13 * D23 / GG
            B00 = A00 - A02 * A02 / FF; B01 = A01 - A02 * A12 / FF; B11 = A11 - A12 * A12 / FF
            # B11 is a concave quadratic on the segment: endpoints suffice
            det = B00 * B11 - B01 * B01
            if not (B11(a) > 0 and B11(bb) > 0 and bern_pos(det(sub))): badseg.add(i)
            nseg_stats[0] += 1
    if badseg:
        ex = Fail(f'pointwise test on segments {sorted(badseg)}'); ex.segs = sorted(badseg); raise ex

def matrix_cond(S, F, xs, g, cs, zl):
    for i in range(len(xs) - 1):
        h = xs[i + 1] - xs[i]; db, dy, dN = ((F[k][i + 1] - F[k][i]) / h for k in ('b', 'y', 'N')); dpc = None if 'phi' in F else (F['psi'][i + 1] - F['psi'][i]) / h
        for n in (i, i + 1):
            x = xs[n]
            for c in cs:
                for z in (zl[i][n - i], c * x):
                    M11 = c * F['b'][n] + db * (c * x - z) + dy + F['Hx'][n] - 9 * S['B'] / x**8
                    dp = F['phi'][n] if dpc is None else dpc
                    M12 = (c * F['eta'][n] + F['b'][n] + dp - dN * (z - 1)) / 2
                    need(M11 >= 0 and F['N'][n] >= 0 and M11 * F['N'][n] >= M12**2, f'matrix seg {i}')

def verify(rec):
    """rec: decoded certificate (see decode)"""
    bx = rec['box']; r0 = rec.get('r0'); r1 = rec.get('r1')
    g = G.box_geom(*bx, r0=r0)
    if g is None: return True, 'empty', None
    eps = rec['eps']
    S, E, F, FE, xs = rec['S'], rec['E'], rec['F'], rec['FE'], rec['xs']
    cs = [g['cm']] if g['cm'] == g['cp'] else [g['cm'], g['cp']]
    if len(cs) != len(E): return False, 'endpoint count', g
    try:
        need(xs[0] <= 1 / g['H'] and xs[-1] >= 1 / g['L'] and all(xs[i] < xs[i + 1] for i in range(len(xs) - 1)), 'grid')
        for k in POS_S: need(S[k] >= 0, 'sign ' + k)
        for k in POS_G: need(all(t >= 0 for t in F[k]), 'sign ' + k)
        for e in range(len(cs)):
            need(E[e]['W1'] >= 0 and E[e]['W2'] >= 0, 'sign W')
            for k in GE: need(all(t >= 0 for t in FE[e][k]), 'sign ' + k)
        zl = zlow(g, xs, rec.get('J', False)); matrix_cond(S, F, xs, g, cs, zl)
        q, sg = spectral(S, eps)
        Gs = [Z0] * len(cs); q3 = Z0
        if rec.get('ax'):
            Gs = rec['ax']['G']; q3 = rec['ax']['q']
            lo = max(r0, g['L']) if r0 is not None else g['L']
            if r1 < lo: return True, 'empty', g
            axial_ok(rec['ax'], S, q, sg, g, lo, r1, cs, Gs)
        if eps > 0: need(g['L'] >= fmpq(84, 100) and g['H'] <= fmpq(122, 100), 'radii for the local theorem')
        st = [0]; pointwise(S, E, F, FE, xs, g, cs, Gs, eps, q3, st, zl)
    except Fail as ex:
        return False, (ex.segs if ex.segs else str(ex)), g
    return True, st[0], g

def best_G(rec):
    """largest G_*(c) at the endpoints justified by the axial data (list of arb), or None"""
    g = G.box_geom(*rec['box'], r0=rec['r0']); cs = [g['cm']] if g['cm'] == g['cp'] else [g['cm'], g['cp']]; out = []
    try:
        q, sg = spectral(rec['S'], rec['eps']); axial_ok(rec['ax'], rec['S'], q, sg, g, max(rec['r0'], g['L']), rec['r1'], cs, [Z0] * len(cs), fix=out)
    except Fail as ex: return None
    return out

# ---------------- compact storage: integers in units 10^-u ---------------------
def decode(r):
    u = 10**r['u']; f = lambda n: fmpq(int(n), u); fl = lambda a: [f(n) for n in a]
    q = lambda s: fmpq(*map(int, s.split('/'))) if '/' in s else fmpq(int(s))
    o = dict(box=[q(s) for s in r['box']], eps=q(r['eps']), S=dict(zip(SC, fl(r['S']))), E=[dict(zip(SE, fl(e))) for e in r['E']],
             F={k: fl(a) for k, a in zip(GC, r['F'])}, FE=[{k: fl(a) for k, a in zip(GE, e)} for e in r['FE']], xs=[fmpq(int(n), 10**7) for n in r['x']])
    o['J'] = bool(r.get('J', 0))
    if 'psi0' in r:                   # psi' = phi piecewise linear: F['psi'] holds phi, psi is rebuilt exactly
        ph = o['F']['psi']; xs = o['xs']; ps = [f(r['psi0'])]
        for i in range(len(xs) - 1): ps.append(ps[-1] + (xs[i + 1] - xs[i]) * (ph[i] + ph[i + 1]) / 2)
        o['F']['phi'], o['F']['psi'] = ph, ps
    if 'r' in r: o['r0'], o['r1'] = (q(s) for s in r['r'])
    if 'ax' in r:
        a = r['ax']; o['ax'] = dict(w0=f(a['w'][0]), w1=f(a['w'][1]), q=f(a['q']), b=fl(a['b']), G=fl(a['G']), wt=[(t, p, h, f(w)) for t, p, h, w in a['wt']])
    return o

if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); R = d['records']; a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else len(R)
    t = time.time(); bad = 0; seg = 0
    for i in range(a, min(b, len(R))):
        ok, info, g = verify(decode(R[i]))
        if not ok: bad += 1; print(i, R[i]['box'], R[i].get('r'), 'FAILS:', info)
        elif isinstance(info, int): seg += info
    print(f'records {a}..{min(b, len(R)) - 1}: failures {bad}, determinant polynomials {seg}, time {time.time() - t:.1f}s')
