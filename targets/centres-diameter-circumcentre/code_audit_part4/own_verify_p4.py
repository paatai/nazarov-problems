# Curated by Paata Ivanisvili
"""N121, hostile audit of Part 4: OWN exact verifier for the certificates of Section 6 (and of Lemma 24).
Written from Lemma 21, Section 6 and the byte format of the stream; nothing is imported from the constructor's verify3.py.
All numbers are doubles = dyadic rationals; everything that decides is integer / rational arithmetic (no floating point), except
 - floating point numbers that only choose the ORDER of the bisections,
 - ball arithmetic (python-flint) for sin, cos of rational multiples of pi.
For each certificate (direction d, possibly not a unit vector; lam = double near |d|):
 1. every Gram matrix is positive definite: all leading principal minors > 0 (fraction-free elimination over Z);
 2. with R = S + sum_k (4 psi_k + <grad psi_k, x-q_k>) computed exactly: V(Q;d) = lam V(Q;d/lam) <= lam*R_0 + sum_i |d_i + lam*R_i| + lam*sum_{other monomials} |R_a| =: B(d)
    (R_0 constant term, R_i coefficient of x_i; |monomial| <= 1 on the half ball).
For each cell: the half space nu_3 >= 0 is covered by cones over (a,b,c); a cone is settled if
 (i) the exact solution w of <w,a>=B(a), <w,b>=B(b), <w,c>=B(c) has |w|^2 < T^2, T = lower bound of 0.68964 sin(a0 pi/24576), or
 (ii) Lemma 23 applies to every shape of the cell: chord p2p3: |nu_2| <= nu_1/10, 0 <= nu_3 <= 1.88 nu_1 (tan 62 deg > 1.88), pi/2-A <= .02;
      chord p1p3: the same with the normal n = -u(th), for ALL th = (eta-pi+A)/2 of the cell (ball arithmetic), and (A-eta)/2 <= .02 on the cell.
usage: python3 own_verify_p4.py cells STREAM...   |  python3 own_verify_p4.py lemma24 STREAM"""
import sys, struct, math
from fractions import Fraction as Fr
from multiprocessing import Pool
import numpy as np
from flint import arb, fmpq, ctx
ctx.prec = 120
PI = arb.pi(); DEN = 24576
def lower_fr(x):                                   # a rational lower bound of an arb
    f = float(x.lower()); return Fr(*math.nextafter(f, -math.inf).as_integer_ratio())
def mons(k): return [(a, b, c) for a in range(k+1) for b in range(k+1-a) for c in range(k+1-a-b)] if k >= 0 else []

class Struct:
    """index tables for SOS degree parameter n: blocks 1*mons(n), (1-|x|^2)*mons(n-1), x3*mons(n-1), x3(1-|x|^2)*mons(n-2)"""
    def __init__(s, n):
        s.n = n; s.idx = {m: i for i, m in enumerate(mons(2*n))}; s.ml = mons(2*n); s.blocks = []; s.tab = []
        for loc, k in (({(0,0,0): 1}, n), ({(0,0,0): 1, (2,0,0): -1, (0,2,0): -1, (0,0,2): -1}, n-1), ({(0,0,1): 1}, n-1), ({(0,0,1): 1, (2,0,1): -1, (0,2,1): -1, (0,0,3): -1}, n-2)):
            bs = mons(k); s.blocks.append(len(bs))
            for i in range(len(bs)):
                for j in range(i+1):
                    f = 1 if i == j else 2
                    s.tab.append([(s.idx[tuple(bs[i][l]+bs[j][l]+m[l] for l in range(3))], f*c) for m, c in loc.items()])
        s.N = len(s.tab); s.deg = [sum(m) for m in s.ml]
        s.d1 = [(i, m[0], s.idx[(m[0]-1, m[1], m[2])]) for i, m in enumerate(s.ml) if m[0]]
        s.d2 = [(i, m[1], s.idx[(m[0], m[1]-1, m[2])]) for i, m in enumerate(s.ml) if m[1]]
        s.i0 = s.idx[(0,0,0)]; s.lin = [s.idx[(1,0,0)], s.idx[(0,1,0)], s.idx[(0,0,1)]]
ST = {}
def to_int(v):
    """doubles -> (list of integers, exponent E) with v = integer*2^E exactly"""
    m, e = np.frexp(v); mi = (m*2.0**53).astype(np.int64); e = e.astype(int)-53; nz = mi != 0; E = int(e[nz].min()) if nz.any() else 0
    return [int(a) << (int(b)-E) if a else 0 for a, b in zip(mi, e)], E
def pd(A):
    n = len(A); prev = 1
    for k in range(n):
        Ak = A[k]; p = Ak[k]
        if p <= 0: return False
        for i in range(k+1, n):
            Ai = A[i]; f = Ak[i]
            if f:
                for j in range(i, n): Ai[j] = (p*Ai[j]-f*Ak[j])//prev
            else:
                for j in range(i, n): Ai[j] = p*Ai[j]//prev
        prev = p
    return True
def check_cert(st, v, Q, d):
    """v: 4*N doubles; Q: 6 doubles; d: direction (3 doubles).  Returns B(d) (Fraction) or None"""
    V, E = to_int(v); N = st.N
    for t in range(4):
        p = t*N
        for n in st.blocks:
            A = [[0]*n for _ in range(n)]
            for i in range(n):
                for j in range(i+1): A[j][i] = V[p]; p += 1            # upper triangle is used
            if not pd(A): return None
    polys = []
    for t in range(4):
        c = [0]*len(st.ml); p = t*N
        for k, L in enumerate(st.tab):
            x = V[p+k]
            if x:
                for i, f in L: c[i] += f*x
        polys.append(c)
    qi, Eq = to_int(np.array(Q)); qs = 1 << (-Eq) if Eq < 0 else 1
    if Eq > 0: qi = [q << Eq for q in qi]; Eq = 0; qs = 1
    R = [qs*x for x in polys[0]]                                         # scale 2^(E+Eq)
    for k in range(3):
        c = polys[1+k]; qx, qy = qi[2*k], qi[2*k+1]
        for i, x in enumerate(c): R[i] += (4+st.deg[i])*qs*x
        if qx:
            for i, a, j in st.d1: R[j] -= a*qx*c[i]
        if qy:
            for i, a, j in st.d2: R[j] -= a*qy*c[i]
    sc = Fr(2)**(E+Eq); lam = Fr(*math.sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]).as_integer_ratio()); B = lam*sc*R[st.i0]; lin = set(st.lin)
    for l in range(3): B += abs(Fr(*d[l].as_integer_ratio())+lam*sc*R[st.lin[l]])
    B += lam*sc*sum(abs(x) for i, x in enumerate(R) if i != st.i0 and i not in lin)
    return B

def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def settle(a, b, c, Ba, Bb, Bc, T2):
    bc = cross(b, c); det = a[0]*bc[0]+a[1]*bc[1]+a[2]*bc[2]
    if det == 0: return None
    ca, ab = cross(c, a), cross(a, b); w = [Ba*bc[i]+Bb*ca[i]+Bc*ab[i] for i in range(3)]; q = (w[0]**2+w[1]**2+w[2]**2)/det**2
    return q if q < T2 else None

class Cell:
    def __init__(s, a0, a1, e0, e1, n, Q):
        s.key = (a0, a1, e0, e1); s.n = n; s.Q = Q; s.B = {}; s.bad = 0
        T = arb(fmpq(68964, 100000))*(PI*a0/DEN).sin(); s.T2 = lower_fr(T)**2; s.chords = []
        if PI/2-PI*a0/DEN <= arb(fmpq(2, 100)): s.chords.append('23')
        if PI*(a1-e0)/DEN/2 <= arb(fmpq(2, 100)):
            lo, hi = PI*(e0-DEN+a0)/DEN/2, PI*(e1-DEN+a1)/DEN/2; k = 16; s.th = []        # th-range in k balls
            for i in range(k): x, y = lo+(hi-lo)*i/k, lo+(hi-lo)*(i+1)/k; s.th.append((x+y)/2+(y-x)/2*arb(0, 1))
            s.chords.append('13')
        s.ncache = {}
    def in_chord(s, d):
        """set of the chord cones that contain the generator d for every shape of the cell"""
        if d in s.ncache: return s.ncache[d]
        r = set()
        if '23' in s.chords and d[0] >= 0 and 10*abs(d[1]) <= d[0] and 100*d[2] <= 188*d[0]: r.add('23')
        if '13' in s.chords:
            D = [arb(fmpq(x.numerator, x.denominator)) for x in d]; ok = True
            for th in s.th:
                cs, sn = th.cos(), th.sin(); x = -(D[0]*cs+D[1]*sn); y = -D[0]*sn+D[1]*cs
                if not (x > 0 and abs(y)*10 <= x and D[2]*100 <= 188*x): ok = False; break
            if ok: r.add('13')
        s.ncache[d] = r; return r
    def rec(s, a, b, c, dep):
        """True if the cone over (a,b,c) can be divided by bisections into settled cones.  The order of the bisections (largest angle first, then the
        others) has no influence on the validity: every way of dividing the cone that ends in settled cones is a proof.  Failed cones are remembered."""
        key = frozenset((a, b, c))
        if key in s.memo: return s.memo[key]
        if s.chords and (s.in_chord(a) & s.in_chord(b) & s.in_chord(c)): s.skip += 1; s.memo[key] = True; return True
        if a in s.B and b in s.B and c in s.B:
            q = settle(a, b, c, s.B[a], s.B[b], s.B[c], s.T2)
            if q is not None: s.leaf += 1; s.wmax = max(s.wmax, float(q/s.T2)**.5); s.memo[key] = True; return True
        if dep >= 26: return False
        f = lambda p, q: float(p[0]*q[0]+p[1]*q[1]+p[2]*q[2])/math.sqrt(float((p[0]**2+p[1]**2+p[2]**2)*(q[0]**2+q[1]**2+q[2]**2)))
        ed = sorted([(round(f(b, c), 9), 0), (round(f(a, c), 9), 1), (round(f(a, b), 9), 2)])
        for _, k in ed:
            p, q, r = ((c, b, a), (a, c, b), (a, b, c))[k]; m = tuple((x+y)/2 for x, y in zip(p, q))
            if m not in s.B and not (s.chords and s.in_chord(m)): continue                    # no information at the new direction
            if s.rec(p, m, r, dep+1) and s.rec(m, q, r, dep+1): s.memo[key] = True; return True
            s.backtrack += 1
        s.memo[key] = False; return False
    def finish(s):
        s.leaf = s.skip = s.backtrack = 0; s.memo = {}; s.wmax = 0.; o, z = Fr(1), Fr(0); X, Y, T, MX, MY = (o, z, z), (z, o, z), (z, z, o), (-o, z, z), (z, -o, z)
        return s.bad == 0 and s.rec(X, Y, T, 0) and s.rec(Y, MX, T, 0) and s.rec(MX, MY, T, 0) and s.rec(MY, X, T, 0)
    # ---- Q in conv{p1,p2,p3} for every shape of the closed cell: every side function F of a fixed point q satisfies F_AA = -F/4, F_ee = -F/4
    #      (F is a linear combination of cos, sin of (A+eta)/2 and (A-eta)/2 only), so F >= 0 on the rectangle follows from the four corners.
    def inside(s):
        a0, a1, e0, e1 = s.key
        for k in range(3):
            x, y = arb(fmpq(*s.Q[2*k].as_integer_ratio())), arb(fmpq(*s.Q[2*k+1].as_integer_ratio()))
            if not x+(PI*a1/DEN).cos() >= 0: return False
            for a in (a0, a1):
                for e in (e0, e1):
                    sg, dl = PI*(e+a)/DEN/2, PI*(e-a)/DEN/2
                    if not (sg.sin()+x*dl.sin()-y*dl.cos() >= 0 and -dl.sin()-x*sg.sin()+y*sg.cos() >= 0): return False
        return True

def run(fn):
    f = open(fn, 'rb'); out = []; cell = None; nc = 0; npd = 0; rd = lambda k: struct.unpack('<%dd' % k, f.read(8*k))
    while True:
        t = f.read(1)
        if t in (b'', b'Z'): out.append(('end', t == b'Z')); break
        if t == b'C':
            h = rd(12); cell = Cell(*[int(x) for x in h[:4]], int(h[4]), h[5:11]); assert all(float(int(x)) == x for x in h[:5])
        elif t == b'N':
            d = rd(4); n = int(d[3]); st = ST.setdefault(n, None) or ST.update({n: Struct(n)}) or ST[n]; v = np.frombuffer(f.read(8*st.N*4), dtype='<f8')
            assert n == cell.n and d[2] >= 0; B = check_cert(st, v, cell.Q, d[:3]); nc += 1
            if B is None: cell.bad += 1; npd += 1
            else: cell.B[tuple(Fr(*x.as_integer_ratio()) for x in d[:3])] = B
        elif t in (b'E', b'F'):
            if t == b'E': ok = cell.finish(); out.append((cell.key, 2*cell.n, len(cell.B), ok, cell.inside(), cell.leaf, cell.skip, cell.wmax, cell.backtrack, cell.Q)); print(fn[-6:], cell.key, 'deg', 2*cell.n, 'nodes', len(cell.B), 'settled (i)', cell.leaf, '(ii)', cell.skip, 'max |w|/T %.7f' % cell.wmax, 'cones', ok, 'Q inside', out[-1][4], flush=True)
            else: out.append((cell.key, 'F'))
    return fn, nc, npd, out

def covering(cells):
    """closed rectangles cover {8192<=x<=12288, 0<=y<=3x-24576, (x+y)pi/24576 <= pi-.04}: every open rectangle of the common grid that meets the domain lies in a cell"""
    X = sorted({8192, 12288} | {t for c in cells for t in c[:2]}); Y = sorted({0, 12288} | {t for c in cells for t in c[2:]}); lim = -lower_fr(-(DEN-arb(fmpq(4, 100))*DEN/PI)); miss = []
    for x0, x1 in zip(X, X[1:]):
        if x1 <= 8192 or x0 >= 12288: continue
        for y0, y1 in zip(Y, Y[1:]):
            if y0 < 0 or y0 >= 3*x1-DEN or x0+y0 >= lim: continue
            if not any(c[0] <= x0 and x1 <= c[1] and c[2] <= y0 and y1 <= c[3] for c in cells): miss.append((x0, x1, y0, y1))
    return miss

if __name__ == '__main__':
    if sys.argv[1] == 'cells':
        files = sys.argv[2:]
        with Pool(min(8, len(files))) as pool: res = pool.map(run, files, chunksize=1)
        good = []; bad = 0; nc = npd = 0; wm = 0; leaf = skip = 0
        for fn, a, b, out in res:
            nc += a; npd += b
            for r in out:
                if r[0] == 'end':
                    if not r[1]: print('stream not complete', fn); bad += 1
                    continue
                if r[1] == 'F': continue
                leaf += r[5]; skip += r[6]; wm = max(wm, r[7])
                if r[3] and r[4]: good.append(r[0])
                else: bad += 1; print('FAILED', r[:9])
        miss = covering(good)
        print('certificates %d, not positive definite %d, cells verified %d, cells failed %d, cones settled by (i) %d, by Lemma 23 %d, max |w|/T = %.9f' % (nc, npd, len(good), bad, leaf, skip, wm))
        print('uncovered rectangles of the grid: %d %s' % (len(miss), miss[:5])); print('PROPOSITION 26 VERIFIED' if not miss and not bad else 'NOT VERIFIED')
    else:
        f = open(sys.argv[2], 'rb'); rd = lambda k: struct.unpack('<%dd' % k, f.read(8*k)); B = []; s0 = 1-3e-4
        while True:
            t = f.read(1)
            if t in (b'', b'Z'): break
            if t == b'C': h = rd(12); Q = h[5:11]; n = int(h[4]); st = Struct(n); assert Q[0] == Q[1] == Q[2] == Q[4] == 0 and abs(Q[3]) == abs(Q[5]) == s0 and Q[3] == -Q[5]
            if t == b'N': d = rd(4); v = np.frombuffer(f.read(8*st.N*4), dtype='<f8'); assert d[0] == 0 and d[1] >= 0 and d[2] >= 0; b = check_cert(st, v, Q, d[:3]); assert b is not None; B.append((Fr(*d[1].as_integer_ratio()), Fr(*d[2].as_integer_ratio()), b))
        # directions in increasing angle from the axis nu_3; first one with tan <= .075, last one = (0,1,0)
        B.sort(key=lambda z: math.atan2(float(z[0]), float(z[1]))); assert Fr(s0) <= Fr(9997, 10000)+Fr(1, 10**15); assert B[0][0]*1000 <= 75*B[0][1] and B[-1][1] == 0
        T2 = lower_fr(arb(fmpq(68964, 100000))*arb(fmpq(1, 100)).cos())**2; w = 0; ok = True
        for a, b in zip(B, B[1:]):
            det = a[0]*b[1]-a[1]*b[0]; w1 = (a[2]*b[1]-b[2]*a[1])/det; w2 = (a[0]*b[2]-b[0]*a[2])/det; q = (w1*w1+w2*w2)/T2; ok = ok and q < 1; w = max(w, float(q)**.5)
        print('Lemma 24: %d directions, all matrices positive definite, max |w|/T = %.7f: %s' % (len(B), w, 'VERIFIED' if ok else 'NOT VERIFIED'))
