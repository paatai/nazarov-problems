"""Paper audit 1 (version 2), scratch check of the code change proposed in required fix R2: the floating-point test of
(C6) in cert_theta_W.py is replaced by an exact test.  Runs the patched certificate (must give CERTIFIED) and the
patched certificate with (C6) moved to the vertical line through s1 (must give NOT CERTIFIED).
usage: python3 test_fix_c6.py PATH_TO_code SCRATCH_DIR OUT.txt"""
import sys, os, shutil, subprocess, time

src, scratch, out_path = (os.path.abspath(x) for x in sys.argv[1:4])
OLD_FIRST = "x0 = zer['a'].real; ytop = zer['a'].imag + 2 * KR\n"
OLD_LAST = "(vertical gap to the nearest piece %.4f)' % (x0, not hit, DMIN[0]))\n"
NEW_BLOCK = '''x0 = zer['a'].real
RX0, RX1 = Fraction(x0) - Fraction(KR), Fraction(x0) + Fraction(KR)
RY0, RY1 = Fraction(0), Fraction(zer['a'].imag) + 2 * Fraction(KR)
CORNERS = [(RX0, RY0), (RX1, RY0), (RX1, RY1), (RX0, RY1)]


def disk_misses_rect(c, r):
    cx, cy = Fraction(c.real), Fraction(c.imag)
    dx = max(RX0 - cx, Fraction(0), cx - RX1); dy = max(RY0 - cy, Fraction(0), cy - RY1)
    return dx * dx + dy * dy > Fraction(r) ** 2


def poly_misses_rect(quad):
    P = [(Fraction(q.real), Fraction(q.imag)) for q in quad]
    n = len(P)
    if (max(p[0] for p in P) < RX0 or min(p[0] for p in P) > RX1 or
            max(p[1] for p in P) < RY0 or min(p[1] for p in P) > RY1):
        return True
    sg = 1 if sum(P[k][0] * P[(k + 1) % n][1] - P[(k + 1) % n][0] * P[k][1] for k in range(n)) > 0 else -1
    for k in range(n):
        (ax, ay), (bx, by) = P[k], P[(k + 1) % n]
        if all(sg * ((by - ay) * (x - ax) - (bx - ax) * (y - ay)) > 0 for (x, y) in CORNERS):
            return True
    return False


hit = False
for key in CKEYS:
    sc, ep, kap, A, P1 = CONES[key]
    cK = sc + (A / 2) * ep
    rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
    if not disk_misses_rect(cK, rK) or not all(poly_misses_rect(q) for q in [P1] + TUBES[key]):
        hit = True
for (zc, r) in [(crit['v'], TRAP['v']), (crit['m'], TRAP['m'])]:
    if not disk_misses_rect(zc, r):
        hit = True
check(not hit, 'segment from Re a to a avoids e1')
log('  rectangle [Re a~ - %g, Re a~ + %g] x [0, Im a~ + %g], which contains the segment from Re a to a: '
    'disjoint from all pieces of the e1 enclosure (exact test): %s' % (KR, KR, 2 * KR, not hit))
'''
txt = open(os.path.join(src, 'cert_theta_W.py')).read()
i0 = txt.index(OLD_FIRST); i1 = txt.index(OLD_LAST) + len(OLD_LAST)
assert txt.count(OLD_FIRST) == 1 and txt.count(OLD_LAST) == 1 and i0 < i1
patched = txt[:i0] + NEW_BLOCK + txt[i1:]
OUT = open(out_path, 'w')
OUT.write('replaced characters %d..%d of cert_theta_W.py (the old floating-point test of (C6)) by the exact test\n' % (i0, i1))
for name, body in [('patched', patched),
                   ('patched, (C6) on the line through s1', patched.replace("x0 = zer['a'].real\nRX0", "x0 = crit['s1'].real\nRX0"))]:
    d = os.path.join(scratch, 'fixc6_' + str(len(name)))
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for f in ('ballg.py', 'cert_theta.py', 'g125_coeffs.txt'):
        shutil.copy(os.path.join(src, f), d)
    open(os.path.join(d, 'cert_theta_W.py'), 'w').write(body)
    t0 = time.time()
    r = subprocess.run(['timeout', '900', sys.executable, 'cert_theta.py', 'log.txt'], cwd=d, capture_output=True, text=True)
    log = open(os.path.join(d, 'log.txt')).read() if os.path.exists(os.path.join(d, 'log.txt')) else ''
    keep = [l for l in log.splitlines() if 'rectangle [Re a~' in l or l.startswith('RESULT') or l.startswith('ALL FAILURES')]
    OUT.write('%s: exit %d, %.0f s\n' % (name, r.returncode, time.time() - t0) + ''.join('   ' + l + '\n' for l in keep))
    if not keep:
        OUT.write('   stderr tail: ' + (r.stderr.strip().splitlines() or [''])[-1] + '\n')
    OUT.flush()
