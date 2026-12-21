# Curated by Paata Ivanisvili
"""Hostile audit A, independent check of Sections 4-8 at finite degree (EVIDENCE ONLY, floating point with 60 digits).

Own implementation (not based on code_A).  For alpha = p/2, n = 2m:
  type m+1 : best approximation of t^alpha on [0,1] in degree m (unknown error),
  type m   : polynomial of degree m with m+1 alternation points and PRESCRIBED scaled error Estar = n^p e.
In the second case the alternation system is a pure interpolation problem at fixed nodes; the nodes are then exchanged.
Checks: (1) sign pattern of the coefficients (Lemmas 4.2, 4.3); (2) number of zeros of g - c e in C \\ (-inf,0]
(Lemma 4.1), counted exactly from the roots of a polynomial in w = t^{1/q}; (3) max |g| on a fine grid;
(4) Step 1 of Lemma 7.1 in the exact form
      Theta(sin^2 a) - 2 M a = (1/pi) int_R v_m(n sinh s) sin 2a / (cosh 2s - cos 2a) ds,   0 < a < pi/2,
    where v_m = Re Theta on the slit; at the nodes the left side is pi j - 2 M a_j.
Usage: python3 poly_structure.py p_num p_den m [Estar]
"""
import sys
from mpmath import mp, mpf, mpc, matrix, lu_solve, sin, cos, pi, acos, floor, cosh, sinh, quad, linspace

mp.dps = 60


def polyval(r, t):
    s = mpf(0)
    for c in reversed(r):
        s = s * t + c
    return s


def dpoly(r):
    return [k * r[k] for k in range(1, len(r))]


def alternation(p, m, Estar=None, start=None, tol=mpf(10) ** (-40), maxit=80):
    al = mpf(p) / 2
    n = 2 * m
    sg = (-1) ** int(floor(al))
    M = m + 1 if Estar is None else m
    ang = start or [pi * j / (2 * M) for j in range(M + 1)]
    for it in range(maxit):
        ts = [sin(a) ** 2 for a in ang]
        ts[0], ts[-1] = mpf(0), mpf(1)
        N = m + 2 if Estar is None else m + 1
        A, b = matrix(N, N), matrix(N, 1)
        for j, t in enumerate(ts):
            pw = mpf(1)
            for k in range(m + 1):
                A[j, k] = pw
                pw *= t
            b[j] = t ** al if t > 0 else mpf(0)
            if Estar is None:
                A[j, m + 1] = -sg * (-1) ** j
            else:
                b[j] += sg * (-1) ** j * Estar / mpf(n) ** p
        x = lu_solve(A, b)
        r = [x[k] for k in range(m + 1)]
        e = x[m + 1] if Estar is None else Estar / mpf(n) ** p
        d1 = dpoly(r)
        dg = lambda a: polyval(d1, sin(a) ** 2) - al * sin(a) ** (2 * al - 2)   # g'(t), t = sin^2 a
        new = list(ang)
        for j in range(1, M):
            lo, hi = (ang[j - 1] + ang[j]) / 2, (ang[j] + ang[j + 1]) / 2
            flo, fhi = dg(lo), dg(hi)
            if flo * fhi < 0:
                a0, a1, f0, f1 = lo, hi, flo, fhi
                for _ in range(200):
                    c = a1 - f1 * (a1 - a0) / (f1 - f0)
                    fc = dg(c)
                    if fc == 0 or abs(a1 - a0) < mpf(10) ** (-50):
                        break
                    if fc * f1 < 0:
                        a0, f0 = a1, f1
                    else:
                        f0 /= 2
                    a1, f1 = c, fc
                    if abs(f1) < mpf(10) ** (-48) * (abs(flo) + abs(fhi)):
                        break
                new[j] = a1
            else:                                            # no sign change: go to the better end
                g = lambda a: (polyval(r, sin(a) ** 2) - sin(a) ** (2 * al)) * sg * (-1) ** j
                new[j] = lo if g(lo) > g(hi) else hi
        delta = max(abs(new[j] - ang[j]) for j in range(M + 1))
        ang = new
        if delta < tol:
            break
    return dict(p=mpf(p), al=al, m=m, n=n, M=M, sg=sg, r=r, e=e, ang=ang, it=it, delta=delta)


def G0(S, t_abs, neg):
    """sigma g / e at t = t_abs (neg False) or on the upper side of the slit, t = -t_abs (neg True)."""
    al, sg, e, r = S['al'], S['sg'], S['e'], S['r']
    if neg:
        return sg * (polyval(r, -t_abs) - t_abs ** al * mpc(cos(pi * al), sin(pi * al))) / e
    return sg * (polyval(r, t_abs) - t_abs ** al) / e


def uv(S, x):
    """boundary values u+iv at x>0 of the rescaled map: cos(v + i u) = G_m(i x)."""
    w = acos(G0(S, (mpf(x) / S['n']) ** 2, True))
    return abs(w.imag), w.real


def zeros_in_slit_plane(S, num, den, c):
    """p = num/den; t = w^q with q = 2 den (t^alpha = w^num); C \\ (-inf,0] <-> |arg w| < pi/q.  All roots are computed."""
    q, a = (den, num // 2) if num % 2 == 0 else (2 * den, num)
    co = [mpf(0)] * (max(q * S['m'], a) + 1)
    for k, rk in enumerate(S['r']):
        co[q * k] += rk
    co[a] -= 1
    co[0] -= c * S['e']
    roots = mp.polyroots(co[::-1], maxsteps=400, extraprec=600)
    eps = mpf(10) ** (-20)
    good = [w for w in roots if w != 0 and abs(mp.arg(w)) < pi / q - eps]
    return len(good), sum(1 for w in good if abs(w.imag) < eps and 0 < w.real < 1)


if __name__ == "__main__":
    num, den, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    p = mpf(num) / den
    Estar = mpf(sys.argv[4]) if len(sys.argv) > 4 else None
    S = alternation(p, m, Estar)
    n, M = S['n'], S['M']
    print(f"p={num}/{den} m={m} type M={M} (m+{M-m})  scaled error n^p e = {mp.nstr(S['e']*mpf(n)**p, 18)}  iterations {S['it']} delta {mp.nstr(S['delta'],3)}")
    sig = [int(mp.sign(S['sg'] * (-1) ** k * S['r'][k])) for k in range(m + 1)]
    print("  signs of sigma(-1)^k r_k:", sig, " [alpha] =", int(floor(S['al'])))
    mx = max(abs(G0(S, sin(a) ** 2, False)) for a in linspace(mpf(1) / 1000, pi / 2, 1500))
    print("  max |g|/e on [0,1] minus 1:", mp.nstr(mx - 1, 3))
    for c in (mpf(0), mpf('0.93'), mpf('-0.93')):
        print("  c =", mp.nstr(c, 3), " zeros of g-ce in the slit plane, zeros in (0,1):", zeros_in_slit_plane(S, num, den, c), " expected", M)
    vs = [uv(S, x)[1] for x in (mpf(10) ** (mpf(k) / 4) for k in range(-12, 25))]
    print("  range of v_m on the slit:", mp.nstr(min(vs), 5), mp.nstr(max(vs), 8), "; at x = 10^6:", mp.nstr(uv(S, 10 ** 6)[1], 8))
    mp.dps = 30
    for j in (1, 2, M // 2, M - 1):
        a = S['ang'][j]
        f = lambda s: uv(S, n * sinh(s))[1] * sin(2 * a) / (cosh(2 * s) - cos(2 * a)) if s > 0 else mpf(0)
        I = 2 * quad(f, [mpf(k) / 40 for k in range(0, 61)] + [2, 4, 8, 16, 30]) / pi
        lhs = pi * j - 2 * M * a
        print(f"  Lemma 7.1, exact form at node j={j}: lhs {mp.nstr(lhs,15)}  rhs {mp.nstr(I,15)}")
