"""Paper audit 1 (version 2), scratch check.  Runs cert_theta.py in-process in a scratch copy of code/ and then
re-checks, in exact rational arithmetic on the binary64 data, the steps that cert_theta.py does in floating point:
  (C4)  the ten critical points (Krawczyk squares Q_p) and the zeros a, conj(a), b (disks of radius rho_0) are disjoint
        from P_1 and from every tube piece (separating-axis test);
  (C5)  the marking of squares as defined in the paper (bounding box enlarged by exactly 1e-9 for EVERY piece, disks
        included), the flood fill, W and W+, compared with the program's arrays;
  (C6)  every piece of E_{s1,v} and E_{s1,m} is disjoint from the rectangle [Re a~ -+ rho_0] x [0, Im a~ + rho_0],
        which contains the true segment from Re a to a.
usage: python3 aud_exact_checks.py SCRATCH_COPY_OF_code OUT.txt"""
import sys, os, math
from fractions import Fraction as Fr
from collections import deque

code_dir = os.path.abspath(sys.argv[1]); out_path = os.path.abspath(sys.argv[2])
os.chdir(code_dir)
sys.path.insert(0, code_dir)
sys.argv = ['cert_theta.py', os.path.join(code_dir, 'aud_cert_log.txt')]
G = {'__name__': '__main__'}
exec(open('cert_theta.py').read(), G)
OUT = open(out_path, 'w')


def say(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); OUT.write(s + '\n'); OUT.flush()


crit, zer, CONES, TUBES, TRAP, KR = G['crit'], G['zer'], G['CONES'], G['TUBES'], G['TRAP'], G['KR']
mark, W, EXTRA = G['mark'], G['W'], G['EXTRA']
X0, HG, Y1, NX, NY = G['X0'], G['HG'], G['Y1'], G['NX'], G['NY']
say('certificate rerun inside this check:', 'CERTIFIED' if not G['FAIL'] else 'NOT CERTIFIED', G['FAIL'])
R0 = Fr(KR)
F = lambda z: (Fr(z.real), Fr(z.imag))


def cone_disk(key):
    sc, ep, kap, A, P1 = CONES[key]
    cK = sc + (A / 2) * ep
    rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
    return cK, rK


def poly_rect_disjoint(quad, xl, xh, yl, yh):
    """exact: convex ccw polygon (complex vertices) and closed rectangle are disjoint (separating axis)."""
    P = [F(q) for q in quad]
    if max(p[0] for p in P) < xl or min(p[0] for p in P) > xh or max(p[1] for p in P) < yl or min(p[1] for p in P) > yh:
        return True
    corners = [(xl, yl), (xh, yl), (xh, yh), (xl, yh)]
    n = len(P)
    for i in range(n):
        (ax, ay), (bx, by) = P[i], P[(i + 1) % n]
        nx, ny = by - ay, -(bx - ax)                    # outward normal of a ccw polygon
        lim = ax * nx + ay * ny
        if min(cx * nx + cy * ny for cx, cy in corners) > lim:
            return True
    return False


def disk_rect_disjoint(c, r, xl, xh, yl, yh):
    cx, cy = F(c); r = Fr(r)
    px = min(max(cx, xl), xh); py = min(max(cy, yl), yh)
    return (cx - px) ** 2 + (cy - py) ** 2 > r * r


def point_disk_poly_separated(c, rho, quad):
    """exact sufficient test: the closed disk D(c, rho) lies strictly outside the convex ccw polygon."""
    P = [F(q) for q in quad]; cx, cy = F(c)
    n = len(P)
    for i in range(n):
        (ax, ay), (bx, by) = P[i], P[(i + 1) % n]
        nx, ny = by - ay, -(bx - ax)
        s = (cx - ax) * nx + (cy - ay) * ny
        if s > 0 and s * s > rho * rho * (nx * nx + ny * ny):
            return True
    return False


def fdist(quad, z):
    n = len(quad)
    return min(G['seg_dist'](quad[i], quad[(i + 1) % n], z) for i in range(n))


# ---------------------------------------------------------------- (C4)
say('\n(C4) exact disjointness of P1 and the tube pieces from the Krawczyk squares of the ten critical points')
pts = {}
for k, z in crit.items():
    pts[k] = z
    if z.imag != 0:
        pts[k + '*'] = z.conjugate()
ok4 = True; nchk = 0
for key, pieces in TUBES.items():
    P1 = CONES[key][4]
    for quad in [P1] + pieces:
        for k, z in pts.items():
            x, y = F(z)
            nchk += 1
            if not poly_rect_disjoint(quad, x - R0, x + R0, y - R0, y + R0):
                ok4 = False; say('  NOT disjoint:', key, k)
say('  %d (piece, point) pairs, all disjoint: %s  (ten points: %s)' % (nchk, ok4, sorted(pts)))
say('(C4)+ the zeros a, conj(a), b (closed disks of radius rho_0) versus P1 and the tube pieces')
zpts = {'a': zer['a'], 'a*': zer['a'].conjugate(), 'b': zer['b']}
okz = True; dz = {k: 1e9 for k in zpts}
for key, pieces in TUBES.items():
    P1 = CONES[key][4]
    for quad in [P1] + pieces:
        for k, z in zpts.items():
            dz[k] = min(dz[k], fdist(quad, z))
            if not point_disk_poly_separated(z, R0, quad):
                okz = False; say('  zero disk not separated:', key, k)
say('  all separated: %s; float distances to the nearest piece: %s' % (okz, {k: round(v, 4) for k, v in dz.items()}))

# ---------------------------------------------------------------- (C6)
say('\n(C6) exact: pieces of E_{s1,v}, E_{s1,m} versus [Re a~ -+ rho_0] x [0, Im a~ + rho_0]')
ax_, ay_ = F(zer['a'])
xl6, xh6, yl6, yh6 = ax_ - R0, ax_ + R0, Fr(0), ay_ + R0
ok6 = True; npc = 0; near = []
for key in [('s1', 'v'), ('s1', 'm')]:
    cK, rK = cone_disk(key)
    npc += 1
    ok6 &= disk_rect_disjoint(cK, rK, xl6, xh6, yl6, yh6)
    for quad in [CONES[key][4]] + TUBES[key]:
        npc += 1
        if not poly_rect_disjoint(quad, xl6, xh6, yl6, yh6):
            ok6 = False; say('  piece meets the rectangle:', key)
        xs = [Fr(q.real) for q in quad]
        for xe in (min(xs), max(xs)):
            if abs(xe - ax_) < Fr(1, 10 ** 6):
                near.append(float(xe - ax_))
for k in ('v', 'm'):
    npc += 1
    ok6 &= disk_rect_disjoint(crit[k], TRAP[k], xl6, xh6, yl6, yh6)
say('  %d pieces, all disjoint: %s; pieces whose x-range ends within 1e-6 of Re a~: %d' % (npc, ok6, len(near)))

# ---------------------------------------------------------------- (C5)
say('\n(C5) marking as defined in the paper (exact), flood fill, W and W+')
DELTA = Fr(1, 10 ** 9); FX0, FHG, FY1 = Fr(X0), Fr(HG), Fr(Y1)


def boxes(keys, discs):
    out = []
    for key in keys:
        cK, rK = cone_disk(key)
        cx, cy = F(cK); r = Fr(rK)
        out.append((cx - r, cx + r, cy - r, cy + r))
        for quad in [CONES[key][4]] + TUBES[key]:
            P = [F(q) for q in quad]
            out.append((min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)))
    for (zc, rr) in discs:
        cx, cy = F(zc); r = Fr(rr)
        out.append((cx - r, cx + r, cy - r, cy + r))
    return out + [(a, b, -d, -c) for (a, b, c, d) in out]


def squares_meeting(bbs, delta):
    S = set()
    for (a, b, c, d) in bbs:
        a, b, c, d = a - delta, b + delta, c - delta, d + delta
        i0 = math.ceil((a - FX0) / FHG - 1); i1 = math.floor((b - FX0) / FHG)
        j0 = math.ceil((c + FY1) / FHG - 1); j1 = math.floor((d + FY1) / FHG)
        for i in range(i0, i1 + 1):
            for j in range(j0, j1 + 1):
                S.add((i, j))
    return S


Tb = boxes([('t1', 'u'), ('t1', 'm'), ('t2', 'u')], [(crit['m'], TRAP['m']), (crit['u'], TRAP['u'])])
Cb = boxes([('s1', 'v'), ('s1', 'm')], [(crit['v'], TRAP['v']), (crit['m'], TRAP['m'])])
Mp = squares_meeting(Tb, DELTA); M0 = squares_meeting(Tb, Fr(0))
code_mark = {(int(i), int(j)) for i, j in zip(*mark.nonzero())}
frame = lambda i, j: i <= 0 or j <= 0 or i >= NX - 1 or j >= NY - 1
say('  marked squares: paper definition %d, without enlargement %d, program %d; paper == program: %s; unenlarged <= program: %s'
    % (len(Mp), len(M0), len(code_mark), Mp == code_mark, M0 <= code_mark))
say('  marked squares meeting the frame of R (paper definition): %d' % sum(frame(i, j) for i, j in Mp))
seen = set(); dq = deque()
for i in range(NX):
    for j in range(NY):
        if frame(i, j) and (i, j) not in Mp:
            seen.add((i, j)); dq.append((i, j))
while dq:
    i, j = dq.popleft()
    for (a, b) in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= a < NX and 0 <= b < NY and (a, b) not in seen and (a, b) not in Mp:
            seen.add((a, b)); dq.append((a, b))
Wp = {(i, j) for i in range(NX) for j in range(NY)} - seen
code_W = {(int(i), int(j)) for i, j in zip(*W.nonzero())}
say('  W: own BFS on the paper marking %d squares, program %d, equal: %s' % (len(Wp), len(code_W), Wp == code_W))
Cp = squares_meeting(Cb, DELTA)
Wplus = Wp | Cp
code_Wplus = code_W | {(int(i), int(j)) for i, j in zip(*EXTRA.nonzero())}
say('  W+ (paper definition) %d squares, program W u EXTRA %d, equal: %s; E_{s1} squares meeting the frame: %d'
    % (len(Wplus), len(code_Wplus), Wplus == code_Wplus, sum(frame(i, j) for i, j in Cp)))
for (i, j) in sorted(Wplus - Wp):
    c = complex(X0 + (i + 0.5) * HG, -Y1 + (j + 0.5) * HG)
    say('    square of W+ not in W: centre %.4f%+.4fi, distance to m~ %.3f, to s1~ %.3f, to conj(s1~) %.3f'
        % (c.real, c.imag, abs(c - crit['m']), abs(c - crit['s1']), abs(c - crit['s1'].conjugate())))
say('\nSUMMARY (C4) %s, (C4) zeros %s, (C6) %s, (C5) marking equal %s, W equal %s, W+ equal %s'
    % (ok4, okz, ok6, Mp == code_mark, Wp == code_W, Wplus == code_Wplus))
