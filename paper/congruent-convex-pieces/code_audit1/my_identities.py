"""Curated by Paata Ivanisvili
Paper audit 1, check 5: the identities of Sections 2, 3, 8 and 9 on explicit dissections (floating point): n = 3, 12, 27, 48 for several theta (copies mirrored at random)
and n = 6, 24 (right trapezoids).  Tested: L^2 = nA(s); (3.3); P l(s) + R lbar(s) = 3L for u -> u^3 and for the
multiplier (-1,Z,1,-Z); N_1 N_-1 = 3n; L = g + h/sqrt3 and (9.2).  Pieces are recognised as direct or reflected copies of the first piece."""
import cmath, math, random
D = math.pi / 180; w = cmath.exp(1j * math.pi / 3); ok = True
def say(c, *t):
    global ok; ok &= bool(c); print("ok   " if c else "FAILS", *t)
near = lambda a, b: abs(a - b) < 1e-8
def data(P):
    """angles and sides of a counterclockwise polygon"""
    k = len(P); s = [abs(P[(i + 1) % k] - P[i]) for i in range(k)]; a = [cmath.phase((P[i - 1] - P[i]) / (P[(i + 1) % k] - P[i])) / D % 360 for i in range(k)]; return a, s
def label(P, ang, sid):
    """(orientation, direction of side 1): P ccw; direct: rotation of the labels; reflected: the ccw order of the sides is reversed"""
    k = len(P); a, s = data(P)
    for r in range(k):
        if all(near(a[(r + j) % k], ang[j]) and near(s[(r + j) % k], sid[j]) for j in range(k)): return 1, (P[(r + 1) % k] - P[r]) / s[r]
    for r in range(k):                                                             # corner j sits at P[r-j]; side j joins P[r-j-1] -> P[r-j] in ccw direction
        if all(near(a[(r - j) % k], ang[j]) and near(s[(r - j - 1) % k], sid[j]) for j in range(k)): return -1, (P[r] - P[(r - 1) % k]) / s[(r - 1) % k]
    raise SystemExit("not congruent")
def mirror(pieces, L):
    """mirror image in the altitude over the first side, counterclockwise again"""
    return [[(L - z.conjugate()) for z in P][::-1] for P in pieces]
def subdivide(pieces, L, m, rnd=None):
    """m^2 copies: the triangle of side mL cut into triangles of side L; with rnd every copy is mirrored with probability 1/2"""
    orig = pieces; pick = lambda: (mirror(orig, L) if rnd and rnd.random() < .5 else orig)
    out = []
    for i in range(m):
        for j in range(m - i):
            o = L * (j + i * w); out += [[o + z for z in P] for P in pick()]
            if j < m - i - 1: o2 = L * (j + 1 + (i + 1) * w); out += [[o2 - z for z in P] for P in pick()]
    return out, m * L
def threepart(theta, L=1.):
    """segments from the centre to the sides, angle theta with the sides"""
    c = L * (1 + w) / 3; r = abs(c.imag); f = c.real - r / math.tan(theta * D); rot = cmath.exp(2j * math.pi / 3); A = f + 0j; B = c + (A - c) * rot; C = c + (A - c) * rot * rot; V = [0j, L + 0j, L * w]
    return [[A, V[1], B, c], [B, V[2], C, c], [C, V[0], A, c]], L
def test(name, pieces, L, chi, order=None):
    n = len(pieces); P0 = pieces[0]; ang, sid = data(P0); k = len(ang)
    r = next(i for i in range(k) if all(near(ang[(i + j) % k], order[j]) for j in range(k))) if order else 0
    ang = [ang[(r + j) % k] for j in range(k)]; sid = [sid[(r + j) % k] for j in range(k)]
    u = [1]
    for a in ang[1:]: u.append(u[-1] * cmath.exp(1j * (180 - a) * D))
    A = 2 / math.sqrt(3) * sum(sid[i] * sid[j] * (complex(u[i]).conjugate() * u[j]).imag for i in range(k) for j in range(i + 1, k))
    P = R = 0; g = h = 0
    for q in pieces:
        o, d = label(q, ang, sid); kap = chi(d)
        if o == 1: P += kap
        else: R += kap
    eta = [chi(x) for x in u]; l = sum(e * s for e, s in zip(eta, sid)); lb = sum(e.conjugate() * s for e, s in zip(eta, sid))
    say(near(n * A, L * L) and near(P * l + R * lb, 3 * L), name, "n=%d: L^2 = nA, P l + R lbar = 3L; P = %s, R = %s" % (n, complex(round(P.real, 6), round(P.imag, 6)), complex(round(R.real, 6), round(R.imag, 6))))
    return P, R, sid, A, ang
cube = lambda z: complex(z) ** 3
for th in (90, 60): p, L = threepart(th); test("n=3, theta=%d, u^3" % th, p, L, cube, (60, th, 120, 180 - th))
# right trapezoids: halves of the three trapezoids for theta = 60
p, L = threepart(60); half = []
for T in p:
    a, s = data(T); r = next(i for i in range(4) if near(a[i], 60) and near(a[(i + 1) % 4], 60)); T = T[r:] + T[:r]; M, N = (T[0] + T[1]) / 2, (T[2] + T[3]) / 2; half += [[T[0], M, N, T[3]], [M, T[1], T[2], N]]
for m in (1, 2):
    q, LL = subdivide(half, L, m); f = 6. ; q = [[f * z for z in t] for t in q]; LL *= f                         # scale: s = (x+1, sqrt3, x, 2)
    P, R, sid, A, ang = test("(60,90,90,120), m=%d" % m, q, LL, cube, (60, 90, 90, 120)); lam = 2 / sid[3]; x = sid[2] * lam; g, h = (P + R).real, (P - R).imag; n = len(q)
    say(near(LL * lam, g + h / math.sqrt(3)) and near(x, (3 * g * g + h * h) / (12 * n) - .5 + g * h / (6 * n) * math.sqrt(3)), "   L = g + h/sqrt3 and the formula for x, x = %.4f, g = %.0f, h = %.0f" % (x, g, h))
# multipliers for general theta: N_1 N_-1 = 3n
def signs(pieces, theta, Z, L):
    """values of the multiplier (-1,Z,1,-Z): transported from the boundary through common edges"""
    a, s = data(pieces[0]); r = next(i for i in range(4) if near(a[i], 60) and near(a[(i + 2) % 4], 120)); ang0 = tuple(a[(r + j) % 4] for j in range(4)); sid = [s[(r + j) % 4] for j in range(4)]
    eta = (1, -Z, Z, 1); sides = []
    for i, T in enumerate(pieces):
        a, s = data(T)
        q = next((q for q in range(4) if all(near(a[(q + j) % 4], ang0[j]) and near(s[(q + j) % 4], sid[j]) for j in range(4))), None); o = 1
        if q is None: q = next(q for q in range(4) if all(near(a[(q - j) % 4], ang0[j]) and near(s[(q - j - 1) % 4], sid[j]) for j in range(4))); o = -1
        for j in range(4): A, B = (T[(q + j) % 4], T[(q + j + 1) % 4]) if o == 1 else (T[(q - j - 1) % 4], T[(q - j) % 4]); sides.append((i, j, A, B))
    V = [0j, L + 0j, L * w]; kap = {}
    onb = lambda A, B: any(abs(((A - V[i]) / (V[i - 2] - V[i])).imag) < 1e-9 and abs(((B - V[i]) / (V[i - 2] - V[i])).imag) < 1e-9 for i in range(3))
    for i, j, A, B in sides:
        if onb(A, B): assert kap.setdefault(i, eta[j]) == eta[j]
    def common(A, B, C_, D_):                                                       # opposite directions, overlap of positive length
        d = (B - A) / abs(B - A)
        if abs((D_ - C_) / abs(D_ - C_) + d) > 1e-9 or abs(((C_ - A) / d).imag) > 1e-9: return False
        x = [((z - A) / d).real for z in (C_, D_)]; return min(max(x), abs(B - A)) - max(min(x), 0) > 1e-9
    ch = True
    while ch:
        ch = False
        for i, j, A, B in sides:
            if i not in kap: continue
            for i2, j2, C_, D_ in sides:
                if i2 != i and common(A, B, C_, D_):
                    v = -kap[i] * eta[j] * eta[j2]
                    if i2 not in kap: kap[i2] = v; ch = True
                    else: assert kap[i2] == v
    return sum(kap.values()), sum(e * s for e, s in zip(eta, sid))
rnd = random.Random(3)
for th in (47., 73., 90.):
    for m, mir in ((1, None), (2, None), (2, rnd), (3, rnd), (4, rnd)):
        p, L = threepart(th); q, LL = subdivide(p, L, m, mir); r = [signs(q, th, Z, LL) for Z in (1, -1)]
        say(all(near(N * l, 3 * LL) for N, l in r) and r[0][0] * r[1][0] == 3 * len(q), "theta=%g n=%d%s: multiplier consistent, N_1 = %d, N_-1 = %d, product 3n" % (th, len(q), " (mirrored copies)" if mir else "", r[0][0], r[1][0]))
        if th == 90: test("   theta=90, u^3", q, LL, cube, (60, 90, 120, 90))
print("ALL OK" if ok else "SOMETHING FAILS")
