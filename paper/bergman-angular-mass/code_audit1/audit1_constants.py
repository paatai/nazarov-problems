"""Paper audit 1 (bergman-angular-mass, version 1): independent ball-arithmetic checks (Arb via python-flint).

Written from the statements of main.tex only; it does not import or copy the scripts in code/.

1. Theorem 1(a): g(1) = 16/pi, g(1.14) < 5.0543, g(1.140780061) < 5.0542264, the enclosure of inf g
   (own adaptive mean-value bisection with a ball enclosure of g' = g (1/(a+1) + psi(a) - psi(1+a/2)), and a tight
   enclosure of the minimiser by sign changes of g'/g).
2. Theorem 1(b): own certificate of  B_{alpha,beta}(x) < 2 G_alpha(1)  on [0, 0.95].  Unlike r3_c0_exact_kernel.py
   (Arb on interval balls), every hypergeometric function is evaluated only at the exact rational grid points
   k*0.95/N, and each piece [a, b] is bounded by monotonicity:
     F(b/2,b/2), F(c,c), F(-b/2,-b/2) have non-negative Taylor coefficients (non-decreasing);
     F(c,-b/2) = 1 - (c beta/4) x + R(x) with R non-decreasing (for c > 0 and 1 < beta/2 < 2 the coefficients
     (c)_n (-beta/2)_n / ((2)_n n!) are > 0 for n >= 2), so F(c,-b/2) >= F(c,-b/2)(a) - (c beta/4)(b-a) on [a,b];
     (1-x)^alpha is non-increasing.
   Hence on [a,b]:  B <= (1-a)^alpha sqrt( F(b/2,b/2)(b) [4F(c,c)(b) - 4F(c,-b/2)(a) + c beta (b-a) + F(-b/2,-b/2)(b)] ).
   Plus the condition (1-x2)^(alpha-1) <= 2 G'(x2) of Lemma 2.8.
3. Remark 2.6 constants.
4. Theorem 2 thresholds (>= 10 digits), Table 1 (each printed entry <= lower end of the ball), the claim about
   C = g(alpha_*), delta(pi/2), the 96.30 deg claim of the caption, Proposition 3 threshold, eta, 72.19 deg.
5. The identity (i) - (1.2) = c (t - 1 + 1/C)/(1 - c), t = tan(eps/2), and the bound on the positivity range of (1.2).
6. Remark 3.1 four-atom measure, Proposition 4(b) three-arc measure (closed forms).
Run:  python3 audit1_constants.py > audit1_constants.txt
"""
from flint import arb, fmpq, ctx

ctx.prec = 200
PI = arb.pi()
DEG = PI / 180


def up(x):
    return x.mid() + x.rad()


def lo(x):
    return x.mid() - x.rad()


def lt(x, y):
    """certified x < y"""
    return bool(up(x) < lo(y))


def F(p, q, x, c=2):
    return x.hypgeom_2f1(p, q, arb(c))


def g(a):
    return 2 * (a + 1) * a.gamma() / ((1 + a / 2).gamma()) ** 2


def G(a, x):
    t = 1 - a / 2
    return F(t, t, x)


def G1(a):
    return a.gamma() / ((1 + a / 2).gamma()) ** 2


def Gp(a, x):
    t = 1 - a / 2
    return t * t / 2 * F(t + 1, t + 1, x, 3)


def s(x, n=14):
    return x.str(n, radius=False)


print("=" * 100)
print("1. Theorem 1(a)")
g1 = g(arb(1))
print("g(1) =", g1, "  16/pi =", 16 / PI, "  overlap:", g1.overlaps(16 / PI))
g114 = g(arb("1.14"))
print("g(1.14) =", g114.str(25), "  < 5.0543 certified:", lt(g114, arb("5.0543")))
astar = arb("1.140780061")
gast = g(astar)
print("g(1.140780061) =", gast.str(25), "  < 5.0542264 certified:", lt(gast, arb("5.0542264")))
print("g(2) =", g(arb(2)))
# (0, 0.45]: g >= 2 (1 + 1/a) Gamma(1+a) / Gamma(1+a/2)^2 >= 2 (1 + 1/0.45) * min Gamma on [1, 1.45]
print("Gamma(1.45) =", arb("1.45").gamma(), " (Gamma decreasing on [1, 1.4616]; min over (1,1.45] is Gamma(1.45))")
print("2(1+1/0.45)*0.8856 =", 2 * (1 + 1 / arb("0.45")) * arb("0.8856"))
# ratio g(a+2)/g(a) = 4a(a+3)/(a+2)^2 >= 1 iff 3a^2 + 8a - 4 >= 0 iff a >= (-8+sqrt(112))/6
print("root of 3a^2+8a-4:", (-8 + arb(112).sqrt()) / 6)
for a in ["0.45", "0.7", "1.3", "2.2"]:
    aa = arb(a)
    print("  check ratio identity at a =", a, ":", (g(aa + 2) / g(aa)).str(15), (4 * aa * (aa + 3) / (aa + 2) ** 2).str(15))


def dlog(a):
    return 1 / (a + 1) + a.digamma() - (1 + a / 2).digamma()


target = arb("5.0542262499")
stack = [(fmpq(45, 100), fmpq(245, 100))]
npieces = 0
worst = None
while stack:
    L, R = stack.pop()
    m = (L + R) / 2
    r = (R - L) / 2
    I = arb(arb(m), arb(r))
    gm = g(arb(m))
    gpI = g(I) * dlog(I)
    lb = lo(gm) - up(abs(gpI)) * arb(r)
    if lb >= target:
        npieces += 1
        if worst is None or lb < worst:
            worst = lb
    else:
        if r < fmpq(1, 10 ** 12):
            raise SystemExit("bisection failed near %s" % m)
        stack += [(L, m), (m, R)]
print("inf g on [0.45, 2.45] >= 5.0542262499 certified with", npieces, "pieces; smallest piece lower bound",
      arb(worst).str(15))
# tight enclosure of the minimiser
L, R = arb("1.1407800"), arb("1.1407801")
print("sign of g'/g at 1.1407800 and 1.1407801:", dlog(L).str(5), dlog(R).str(5))
lo_a, hi_a = fmpq(11407800, 10 ** 7), fmpq(11407801, 10 ** 7)
for _ in range(60):
    mid = (lo_a + hi_a) / 2
    v = dlog(arb(mid))
    if up(v) < 0:
        lo_a = mid
    elif lo(v) > 0:
        hi_a = mid
    else:
        break
Ia = arb(arb((lo_a + hi_a) / 2), arb((hi_a - lo_a) / 2))
print("alpha* in", Ia.str(20), "; g(alpha*) in", g(Ia).str(20))
print("inf g in [5.0542262499, 5.0542263318] consistent:", lo(g(Ia)) >= arb("5.0542262499") and up(g(Ia)) <= arb("5.0542263318"))

print("=" * 100)
print("2. Theorem 1(b): own monotone-split certificate on [0, 0.95]")


def cert(alpha, beta, N=4000, x2=fmpq(19, 20)):
    a = arb(alpha)
    b = arb(beta)
    c = 2 + a - b / 2
    h = b / 2
    pts = [arb(x2 * fmpq(k, N)) for k in range(N + 1)]
    T1 = [F(h, h, x) for x in pts]
    Fcc = [F(c, c, x) for x in pts]
    Fcm = [F(c, -h, x) for x in pts]
    Fmm = [F(-h, -h, x) for x in pts]
    width = arb(x2 / N)
    best = None
    arg = None
    for k in range(N):
        bracket = 4 * Fcc[k + 1] - 4 * Fcm[k] + c * b * width + Fmm[k + 1]
        ub = (1 - pts[k]) ** a * (T1[k + 1] * bracket).sqrt()
        u = up(ub)
        if best is None or u > best:
            best, arg = u, k
    twoG1 = 2 * G1(a)
    xx2 = arb(x2)
    lhs = (1 - xx2) ** (a - 1)
    rhs = 2 * Gp(a, xx2)
    print("alpha=%s beta=%s: c=%s; max upper bound of B on [0,0.95] = %s at piece %d; 2G(1) = %s; certified <: %s"
          % (alpha, beta, s(c, 6), arb(best).str(8), arg, s(twoG1, 12), bool(best < lo(twoG1))))
    print("   (1-x2)^(alpha-1) = %s <= 2G'(x2) = %s certified: %s;  (alpha+1)*2G(1) = g(alpha) = %s"
          % (s(lhs, 8), s(rhs, 8), lt(lhs, rhs) or (alpha == "1" and up(lhs) <= lo(rhs)), (a + 1) * twoG1))
    # sanity: the crude bound on [x2,1) at a few points, and B at the grid point x = 0.5, 0.9, 0.95
    for x in ["0.5", "0.9", "0.95"]:
        X = arb(x)
        Bx = (1 - X) ** a * (F(h, h, X) * (4 * F(c, c, X) - 4 * F(c, -h, X) + F(-h, -h, X))).sqrt()
        print("   B(%s) = %s" % (x, s(Bx, 10)))
    return best


cert("1.14", "3.1")
cert("1.140780061", "3.1")
cert("1", "2.9")
# the sign pattern used for F(c,-beta/2): (c)_n(-h)_n > 0 for n >= 2 when c > 0 and 1 < h < 2
print("sign pattern check: for h in {1.45, 1.55}, (-h)_2 =", [str((-arb(h)) * (1 - arb(h))) for h in ["1.45", "1.55"]],
      "and the later factors n - h > 0 for n >= 2")

print("=" * 100)
print("3. Remark 2.6")
a = arb("0.69")
s084 = arb("0.84")
t1 = g(a)
t2 = 2 * (a + 1) * G(a, s084 ** 2) + 1 / s084 ** 2
print("g(0.69) =", s(t1, 12), "; 2(a+1)G(0.7056) + 0.84^-2 =", s(t2, 12), "; both < 5.6114:",
      lt(t1, arb("5.6114")) and lt(t2, arb("5.6114")))
print("3(1+0.786) =", 3 * arb("1.786"))

print("=" * 100)
print("4. Theorem 2, Table 1, Proposition 3")


def epsC(C):
    return (1 / (2 * C - 1)).acos() / DEG


Cs = {"5.0543": arb("5.0543"), "g(alpha_*)": gast, "g(1.14)": g114, "7": arb(7), "2.135": arb("2.135"), "2.1457": arb("2.1457")}
for k, C in Cs.items():
    e = epsC(C)
    print("C=%-10s eps_C = arccos(1/(2C-1)) = %s deg; opening %s; OS (1.2) threshold 90-atan(1/(2C)) = %s; 90+asin(1/(2C-1)) = %s"
          % (k, e.str(13), (2 * e).str(12), (90 - (1 / (2 * C)).atan() / DEG).str(10), (90 + (1 / (2 * C - 1)).asin() / DEG).str(10)))
print("Huang + duality with C0 < 7: 90 - asin(1/13) =", (90 - (arb(1) / 13).asin() / DEG).str(10))
print("eta bound: asin(1/(2*5.0543-1)) =", ((1 / (2 * arb("5.0543") - 1)).asin() / DEG).str(12), "deg")
print("Prop 3: arccos(1/5.0543) =", ((1 / arb("5.0543")).acos() / DEG).str(14), "deg")
C = arb("5.0543")
print("delta(pi/2) >= 1/(2 g(alpha_*)) =", (1 / (2 * gast)).str(12), "> 0.098927:", lt(arb("0.098927"), 1 / (2 * gast)),
      "; 1/(2*5.0543) =", (1 / (2 * C)).str(10))
# caption claim "For eps >= 96.30 deg the term |c|/(1+|c|) dominates"
for e in ["96.30", "96.303", "96.3031", "96.31"]:
    cc = abs((arb(e) * DEG).cos())
    print("  eps=%s: |c|/(1+|c|) = %s vs 1/(2C) = %s  -> dominates: %s" % (e, (cc / (1 + cc)).str(10), (1 / (2 * C)).str(10),
                                                                         bool(lo(cc / (1 + cc)) > up(1 / (2 * C)))))


def L1(eps, C):
    c = (arb(eps) * DEG).cos()
    if arb(eps) <= 90:
        return (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
    cc = abs(c)
    v1, v2 = 1 / (2 * C), cc / (1 + cc)
    return v1 if lo(v1) > up(v2) else v2 if lo(v2) > up(v1) else None


def OS(eps, C):
    e = arb(eps) * DEG
    return (1 - 2 * C * e.cos() / e.sin()) / (2 * C)


printed = {"84": "0.005290", "85": "0.02233", "86": "0.03877", "88": "0.06991", "90": "0.09892", "100": "0.1479",
           "120": "0.3333", "150": "0.4641", "179": "0.49996"}
printed_os = {"85": "0.01143", "86": "0.02899", "88": "0.06400", "90": "0.09892"}
allok = True
maxinc = arb(0)
for e, p in printed.items():
    v = L1(e, C)
    v2 = L1(e, gast)
    ok = bool(arb(p) <= lo(v))
    allok &= ok
    inc = v2 - v
    if up(inc) > up(maxinc):
        maxinc = inc
    line = "  eps=%-4s Thm2 bound = %s printed %s  printed<=bound: %s; with g(alpha_*): %s (increase %s)" % (
        e, v.str(10), p, ok, v2.str(10), inc.str(3))
    if e in printed_os:
        w = OS(e, C)
        ok2 = bool(arb(printed_os[e]) <= lo(w))
        allok &= ok2
        line += "\n           (1.2) = %s printed %s  printed<=bound: %s" % (w.str(10), printed_os[e], ok2)
    print(line)
print("  (1.2) at 84 deg =", OS("84", C).str(8), "(negative)")
print("all printed entries certified <= bound:", allok, "; max increase with C=g(alpha_*):", maxinc.str(5),
      "< 2e-6:", lt(maxinc, arb("2e-6")))

print("=" * 100)
print("5. (i) - (1.2) = c (t - 1 + 1/C)/(1 - c), t = tan(eps/2)")
import random

random.seed(1)
maxerr = arb(0)
for _ in range(2000):
    Cv = arb(random.uniform(0.6, 60))
    e = arb(random.uniform(0.01, 1.5707))
    c = e.cos()
    t = (e / 2).tan()
    lhs = (1 - (2 * Cv - 1) * c) / (2 * Cv * (1 - c)) - (1 - 2 * Cv * c / e.sin()) / (2 * Cv)
    rhs = c * (t - 1 + 1 / Cv) / (1 - c)
    d = abs(lhs - rhs)
    if up(d) > up(maxerr):
        maxerr = d
print("max |difference of the two sides| over 2000 random (C, eps):", maxerr.str(3))
worst = None
for k in range(1, 4001):
    Cv = arb(fmpq(k, 100))
    d = ((1 + 4 * Cv * Cv).sqrt() - 1) / (2 * Cv) - (1 - 1 / Cv)
    if worst is None or up(-d) > up(-worst):
        worst = d
print("min over C in {0.01,...,40} of (sqrt(1+4C^2)-1)/(2C) - (1-1/C):", worst.str(5), "(>= 0 as claimed)")

print("=" * 100)
print("6. Remark 3.1 four-atom measure and Proposition 4(b) three-arc measure")
for e in ["84", "86", "90"]:
    eps = arb(e) * DEG
    c = eps.cos()
    m1 = (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
    mpm = (1 - m1 - 1 / (2 * C)) / 2
    bal = m1 + 2 * mpm * c - 1 / (2 * C)
    absc = m1 + 2 * mpm * c + 1 / (2 * C)
    print("  eps=%s: masses m1=%s, +-eps: %s each, pi: %s; Re balance %s; int|cos| - 1/C = %s"
          % (e, m1.str(6), mpm.str(6), (1 / (2 * C)).str(6), bal.str(3), (absc - 1 / C).str(3)))
# three arcs: density 1/pi on [pi/6,pi/2], [5pi/6,7pi/6], [3pi/2,11pi/6]
arcs = [(PI / 6, PI / 2), (5 * PI / 6, 7 * PI / 6), (3 * PI / 2, 11 * PI / 6)]
mass = sum([(b - a) / PI for a, b in arcs], arb(0))
re = sum([(b.sin() - a.sin()) / PI for a, b in arcs], arb(0))
im = sum([(-b.cos() + a.cos()) / PI for a, b in arcs], arb(0))
print("  three-arc measure: mass", mass.str(5), " int cos", re.str(3), " int sin", im.str(3))
