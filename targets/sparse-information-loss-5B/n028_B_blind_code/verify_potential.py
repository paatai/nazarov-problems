# Curated by Paata Ivanisvili
# Rigorous verification (ball arithmetic, library FLINT/Arb via python-flint) of the potential used for b = 1, 2 in Claim 7.
# checkE(): all numbers eps_{k,l,i} of Section 16 are >= 0 (k <= KT directly, k > KT by a Cauchy estimate).
# Avals(), make(), value(): the kernel P by rigorous numerical integration (used only as a cross-check of verify_kernel.py).
import json, sys, time
from flint import arb, acb, ctx, fmpq, arb_series, arb_poly
ctx.prec = 160
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
C = json.load(open(HERE + '/certificate.json'))
K0, J, K5, J5, D = C['K0'], C['J'], C['K5'], C['J5'], C['D']
q = lambda s: arb(fmpq(*map(int, s.split('/')))) if '/' in s else arb(int(s))
ctx.prec = 420
b, r, r2, lam2 = q(C['b']), q(C['r']), q(C['r2']), arb(C['lam2'])
dl = arb(fmpq(C['del'], D))
V = {int(i): arb(fmpq(c, D)) for i, c in C['V'].items()}
v0 = {int(k): {int(i): arb(fmpq(c, D)) for i, c in d.items()} for k, d in C['v0'].items()}
v1 = {int(k): {int(i): arb(fmpq(c, D)) for i, c in d.items()} for k, d in C['v1'].items()}
cp = 1 + (1 + b) / arb(2).sqrt()          # c_p/pi = 1 + 1/sqrt2 + b/sqrt2
Z = arb(0)

# ---- Taylor coefficients nh[k] of F(Y) = sigma*N at y = -Y ----
KT = 340
def taylor():
    ctx.cap = KT + 2
    Y = arb_series([0, 1]); one = arb_series([1])
    K2 = one - Y
    Pn = (K2 * K2 + K2 + Y * Y * arb(fmpq(1, 4))).sqrt()
    A = (2 * K2 + 1 + 2 * Pn).sqrt() / Pn
    G = ((K2 + Y * Y * arb(fmpq(1, 2)) - Y * Pn) / K2).sqrt() / Pn
    F = (A + b * G) / cp
    return [F[k] for k in range(KT + 1)]
ctx.prec = 420
nh = taylor()
ctx.prec = 160
a = [arb(1)]
for k in range(1, KT + 2): a.append(a[-1] * (2 * k - 1) / (2 * k))

# ---- coefficients v[k][l][i] ----
def coef(k, l, i):
    if i < 0: return Z
    if k == 0: return arb(1) if (l == 0 and i == 0) else Z
    if k <= K0:
        w = v1.get(k, {})
        if l == 1: return w.get(i, Z)
        if i == 0: return nh[k] - w.get(0, Z)
        if i == 1: return nh[k] - w.get(0, Z) - w.get(1, Z) + lam2 * w.get(0, Z)
        return v0.get(k, {}).get(i, Z)
    if l == 1: return Z
    if i <= 1: return nh[k]
    if i == 2: return 2 * nh[k] - nh[k - 1] + dl * a[k] * r2 ** k
    return V.get(i, Z) * a[k] * r ** k

def checkE():
    lam = [arb(1), lam2]; mn = None
    # structural zeros: degree of e_k in z is at most 2k-1
    for k in range(1, K0 + 1):
        assert all(i <= min(J, k) for i in v0.get(k, {})) and all(i <= 2 * k - 1 for i in v1.get(k, {}))
    count = 0
    for k in range(1, KT + 1):
        for l in (0, 1):
            for i in range(0, max(J, J5) + 1):
                if k > K0 + 1 and l == 1: continue
                if i > 2 * k - 1: continue
                if l == 0 and k <= K0 and i >= min(J, k) and k - 1 < i: continue      # identically zero
                if k > K0 and i == 0 and l == 0:
                    continue                                  # equals dl*a_k*r2^k > 0 exactly (k>K0+1); k=K0+1 is checked below
                e = coef(k, l, i + 2) - 2 * lam[l] * coef(k, l, i + 1) + (lam[l] ** 2 - 1) * coef(k, l, i) + coef(k - 1, l, i)
                exact0 = (l == 1 and all(x not in v1.get(k, {}) for x in (i, i + 1, i + 2)) and i not in v1.get(k - 1, {})) or (l == 0 and i > J)
                if exact0: continue
                sc = 1 / (a[k] * r ** k) if k > K0 else 1 / a[k]
                x = e * sc * lam[l] ** (-i)
                if not (x > 0): print("FAIL E", k, l, i, x); return False
                lo = float(x.lower()); count += 1
                if mn is None or lo < mn[0]: mn = (lo, k, l, i)
    # k = K0+1, i = 0
    k = K0 + 1; e = coef(k, 0, 2) - 2 * coef(k, 0, 1) + coef(k - 1, 0, 0)
    print("k=K0+1,i=0:", e); assert e > 0
    assert all(x > 0 for x in V.values()) and dl > 0
    for i in range(3, J + 1):                                # all k >= K0+2, i >= 3
        x = V.get(i + 2, Z) - 2 * V.get(i + 1, Z) + V.get(i, Z) / r
        assert x > 0, ("V", i, x)
    # k > KT : Cauchy estimate on |Y| = s
    s = arb(fmpq(31, 25)); n = 4000; M = arb(0)
    Y0 = acb(arb(fmpq(6, 5)), arb(fmpq(2, 5)))
    for j in range(n):
        th = (arb(2 * j + 1) / n + arb(0, float(1.0 / n) * 1.0000001)) * arb.pi()
        Y = acb(s * th.cos(), s * th.sin())
        Pn = arb(2).sqrt() * (1 - Y / Y0).sqrt() * (1 - Y / Y0.conjugate()).sqrt()
        K2 = 1 - Y
        g = (K2 + Y * Y / 2 - Y * Pn) / K2
        m = (abs(2 * K2 + 1 + 2 * Pn).sqrt() + abs(b) * abs(g).sqrt()) / abs(Pn) / cp
        M = M.max(m) if hasattr(M, 'max') else (m if m > M else M)
        M = arb(M.upper())
    k = KT
    def small(k):
        t = 2 * arb(k + 1).sqrt() * M * s ** (-k) / r ** k
        return 4 * t + 3 * s * t + 2 * dl * (r2 / r) ** k, (2 * s + s * s) * t
    x1, x2 = small(KT + 1)
    # t(k) decreases for k >= KT, since sqrt((k+2)/(k+1))/(s r) < 1
    assert (arb(KT + 3) / (KT + 2)).sqrt() / (s * r) < 1
    assert V[3] - x1 > 0 and V[4] - 2 * V[3] - x2 > 0
    print("E: %d inequalities, smallest scaled value %.3e at (k,l,i)=%s; Cauchy bound M=%s on |Y|=1.24; V3-x1=%s, V4-2V3-x2=%s" % (count, mn[0], mn[1:], M.str(5), (V[3] - x1).str(5), (V[4] - 2 * V[3] - x2).str(5)))
    return True

# ---- the kernel P ----
Yp = {}
polyA = {}
for l in (0, 1):
    for i in range(0, max(J, J5) + 1):
        c = [coef(k, l, i) for k in range(0, K0 + 1)]
        polyA[(l, i)] = c
nhp = [nh[k] for k in range(K0 + 1)]
arp = [a[k] * r ** k for k in range(K0 + 1)]; ar2 = [a[k] * r2 ** k for k in range(K0 + 1)]
CP = {key: arb_poly(c) for key, c in polyA.items()}
PN = arb_poly(nhp); PN1 = arb_poly([Z] + nhp[:K0]); PR = arb_poly(arp); PR2 = arb_poly(ar2)
half = arb(fmpq(1, 2)); quarter = arb(fmpq(1, 4))
def Avals(Y, analytic):
    K2 = 1 - Y; Y2 = Y * Y
    Pn = (2 - 3 * Y + 5 * quarter * Y2).sqrt(analytic=analytic)
    A = (2 * K2 + 1 + 2 * Pn).sqrt(analytic=analytic) / Pn
    if Y.real > 0: rho = (1 + Y) / (K2 + Y2 * half + Y * Pn)
    else: rho = (K2 + Y2 * half - Y * Pn) / (K2 * K2 * K2)
    G = K2 * rho.sqrt(analytic=analytic) / Pn
    F = (A + b * G) / cp
    T0 = F - PN(Y); T1 = Y * F - PN1(Y)
    tr = 1 / (1 - r * Y).sqrt(analytic=analytic) - PR(Y); t2 = 1 / (1 - r2 * Y).sqrt(analytic=analytic) - PR2(Y)
    A0 = [CP[(0, i)](Y) for i in range(J + 1)] + [acb(0)]
    A0[0] += T0; A0[1] += T0; A0[2] += 2 * T0 - T1 + dl * t2
    for i in range(3, J + 1): A0[i] += V[i] * tr
    A1 = [CP[(1, i)](Y) for i in range(J5 + 1)] + [acb(0)]
    return A0, A1
eta0 = arb(fmpq(1, 5))
I = acb(0, 1)
def make(om, R, t, mode):
    def f(u, analytic):
        su, cu = u.sin(), u.cos()
        th = om + u - I * eta0 * su
        Y = -(2 * th).sin()
        A0, A1 = Avals(Y, analytic)
        S = R * (u - I * eta0 * su).cos()
        tot = acb(0)
        for A, lam, n in ((A0, arb(1), J), (A1, lam2, J5)):
            z = lam * t - I * S; w = 1 / z
            if mode == 0:                   # P : sum (lam A_i - A_{i+1}) (i+1) t^i w^{i+2}
                x = t * w; p = w * w
                for i in range(n + 1):
                    tot += (lam * A[i] - A[i + 1]) * (i + 1) * p
                    p = p * x
            else:                           # d/dt P : (i+1)[ i t^{i-1} w^{i+2} - (i+2) lam t^i w^{i+3} ]
                x = t * w; p3 = w * w * w; 
                pm = p3                     # t^{i} w^{i+3}
                prev = None                 # t^{i-1} w^{i+2}
                for i in range(n + 1):
                    term = -(i + 2) * lam * pm
                    if i > 0: term += i * prev
                    tot += (lam * A[i] - A[i + 1]) * (i + 1) * term
                    prev = pm; pm = pm * x
        return tot * (1 - I * eta0 * cu)
    return f
def value(om, R, t, mode, tol=2.0 ** -20):
    pi = arb.pi()
    x = acb.integral(make(om, R, t, mode), acb(0), acb(pi), rel_tol=arb(tol), abs_tol=arb(tol))
    return x.real / pi
if __name__ == '__main__':
    print("Taylor:", [nh[k].str(8) for k in range(5)], nh[KT].str(5))
    print("E check:", checkE())
    t0 = time.time()
    for (om, R, t, md) in ((0.0, 0.0, 1.0, 0), (0.3, 1.0, 1.0, 0), (-0.7, 1.0, 0.2, 0), (0.78, 1.0, 0.05, 0), (0.1, 1.0, 0.0, 1), (-0.785, 1.0, 0.0, 1), (0.785, 1.0, 0.0, 1)):
        print((om, R, t, md), value(arb(om), arb(R), arb(t), md).str(10), "time %.2f" % (time.time() - t0))
