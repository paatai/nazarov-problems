# Curated by Paata Ivanisvili
# Second, independent check of Theorem B for the angle sets that are multiples of 15 degrees.
# K = Q(sqrt2, sqrt3), tau: sqrt3 -> -sqrt3, sqrt2 fixed; on K: cos(15m) -> cos(17*15m), sin(15m) -> sin(17*15m).
# s_3 = 1, s_4 = t in K, t' = tau(t).  For chi = u^3 and chi = u^9 (values in mu_8, real and imaginary part in Q(sqrt2)):
#   (E) Im l(t) Re l'(t') = Im l'(t') Re l(t)      bilinear in t, t'
#   (F) A(t) |l'(t')|^2 = A'(t') |l(t)|^2
# where ' on a function means tau applied to its coefficients.  (E) for both characters gives a quadratic equation for t,
# so at most two values of t; then the signs of the sides and (F) are tested.  50 digits.
# If the two equations (E) coincide (one order only), t' is a fractional linear function of t, and (F) for each of the two
# characters becomes a polynomial of degree <= 4 in t; the common real roots are listed.
import itertools
from mpmath import mp, mpf
mp.dps = 50
EPS = mpf(10) ** -35


def cs(deg, g):
    r = mp.pi * ((g * deg) % 360) / 180
    return mp.cos(r), mp.sin(r)


def shape(a, g):
    """sides as (constant, coefficient of t), directions; g = 1 or 17 (tau)"""
    d = [0]
    for q in range(1, 4):
        d.append(d[-1] + 180 - a[q])
    C = [cs(x, g) for x in d]
    s2 = tuple(-C[2 + i][1] / C[1][1] for i in (0, 1))
    s1 = tuple(-(s2[i] * C[1][0] + C[2 + i][0]) for i in (0, 1))
    s = [s1, s2, (mpf(1), mpf(0)), (mpf(0), mpf(1))]
    r3 = 2 * cs(30, g)[0]                               # sqrt3 or -sqrt3
    A = [mpf(0)] * 3
    for i, j in itertools.combinations(range(4), 2):
        w = 2 * cs(d[j] - d[i], g)[1] / r3
        A[0] += w * s[i][0] * s[j][0]
        A[1] += w * (s[i][0] * s[j][1] + s[i][1] * s[j][0])
        A[2] += w * s[i][1] * s[j][1]
    return d, s, A


def ell(d, s, k):
    """l for chi(u) = u^k: (Re, Im), each (constant, coefficient of t)"""
    ch = [cs(k * x, 1) for x in d]
    return [tuple(sum(ch[j][q] * s[j][i] for j in range(4)) for i in (0, 1)) for q in (0, 1)]


val = lambda f, t: sum(c * t ** i for i, c in enumerate(f))


def bilinear(d, s, sp, k):
    """(E) as m00 + m10 t + m01 t' + m11 t t' = 0"""
    R, I = ell(d, s, k)
    Rp, Ip = ell(d, sp, k)
    return [[I[i] * Rp[j] - R[i] * Ip[j] for j in (0, 1)] for i in (0, 1)]


for S in ((15, 90, 120, 135), (30, 45, 120, 165), (45, 60, 105, 150), (60, 75, 90, 135)):
    for rest in ((S[1], S[2], S[3]), (S[1], S[3], S[2]), (S[2], S[1], S[3])):
        a = (S[0],) + rest
        d, s, A = shape(a, 1)
        _, sp, Ap = shape(a, 17)
        M, N = bilinear(d, s, sp, 3), bilinear(d, s, sp, 9)
        # t' = -(m00 + m10 t)/(m01 + m11 t) for both characters
        q0 = M[0][0] * N[0][1] - N[0][0] * M[0][1]
        q1 = M[0][0] * N[1][1] + M[1][0] * N[0][1] - N[0][0] * M[1][1] - N[1][0] * M[0][1]
        q2 = M[1][0] * N[1][1] - N[1][0] * M[1][1]
        big = max(abs(q0), abs(q1), abs(q2))
        if big < EPS:
            print(a, 'the two equations (E) coincide')
            num, den = (-M[0][0], -M[1][0]), (M[0][1], M[1][1])      # t' = num(t)/den(t)
            assert abs(num[0] * den[1] - num[1] * den[0]) > EPS       # not constant
            mul = lambda f, g: [sum(f[i] * g[m - i] for i in range(len(f)) if 0 <= m - i < len(g)) for m in range(len(f) + len(g) - 1)]
            add = lambda *fs: [sum(f[i] for f in fs if i < len(f)) for i in range(max(map(len, fs)))]
            sc = lambda k, f: [k * v for v in f]
            hom = lambda q: add(sc(q[0], mul(den, den)), sc(q[1], mul(num, den)), sc(q[2], mul(num, num)))   # q(t') den^2
            sq = lambda f: mul(f, f)
            rts = []
            for k in (3, 9):
                R, I = ell(d, s, k)
                Rp, Ip = ell(d, sp, k)
                F = add(mul(A, hom(add(sq(Rp), sq(Ip)))), sc(-1, mul(hom(Ap), add(sq(R), sq(I)))))
                top = max(abs(v) for v in F)
                assert top > EPS, '(F) is an identity'
                while abs(F[-1]) < EPS * top:
                    F.pop()
                r = mp.polyroots(F[::-1], maxsteps=500, extraprec=400)
                real = sorted(mp.re(v) for v in r if abs(mp.im(v)) < mpf(10) ** -12)
                rts.append(real)
                print('    chi = u^%d: (F) has degree %d in t, real roots %s' % (k, len(F) - 1, [mp.nstr(v, 12) for v in real]))
                for v in real:
                    side = [val(x, v) for x in s]
                    print('        t = %s sides %s positive: %s' % (mp.nstr(v, 12), [mp.nstr(x, 6) for x in side], all(x > mpf(10) ** -12 for x in side)))
            common = [v for v in rts[0] if any(abs(v - w) < mpf(10) ** -12 for w in rts[1])]
            pos = [v for v in common if all(val(x, v) > mpf(10) ** -12 for x in s)]
            print('    common real roots:', [mp.nstr(v, 12) for v in common], ' with positive sides:', len(pos))
            continue
        if abs(q2) > EPS:
            disc = q1 * q1 - 4 * q0 * q2
            roots = [(-q1 + e * mp.sqrt(disc)) / (2 * q2) for e in (1, -1)] if disc > -EPS else []
        else:
            roots = [-q0 / q1] if abs(q1) > EPS else []
        print(a, 'quadratic for t:', [mp.nstr(q / big, 8) for q in (q0, q1, q2)], 'real roots:', len(roots))
        for t in roots:
            t = mp.re(t)
            side = [val(x, t) for x in s]
            positive = all(x > EPS for x in side)
            line = '    t = %s sides %s positive: %s' % (mp.nstr(t, 12), [mp.nstr(x, 6) for x in side], positive)
            if positive:
                den = [(m[0][1] + m[1][1] * t) for m in (M, N)]
                good = [(m[0][0] + m[1][0] * t, e) for m, e in zip((M, N), den) if abs(e) > EPS]
                if not good:
                    line += '  no t\' determined (pole)'
                else:
                    tp = -good[0][0] / good[0][1]
                    res = []
                    for k in (3, 9):
                        R, I = ell(d, s, k)
                        Rp, Ip = ell(d, sp, k)
                        E = val(I, t) * val(Rp, tp) - val(Ip, tp) * val(R, t)
                        F = val(A, t) * (val(Rp, tp) ** 2 + val(Ip, tp) ** 2) - val(Ap, tp) * (val(R, t) ** 2 + val(I, t) ** 2)
                        res += [mp.nstr(E, 3), mp.nstr(F, 8)]
                    line += "  t' = %s; E3, F3, E9, F9 = %s" % (mp.nstr(tp, 12), res)
            print(line)
