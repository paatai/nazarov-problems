"""Auditor 2: independent ball-arithmetic check of every constant in
Theorem 1(a), Theorem 2, Table 1, Proposition 3 and the comparison thresholds.
Uses python-flint (Arb) only.  Written without reading the paper's scripts."""
from flint import arb, ctx

ctx.prec = 256
PI = arb.pi()
DEG = 180 / PI


def A(s):
    return arb(s)


def g(a):
    return 2 * (a + 1) * a.gamma() / ((1 + a / 2).gamma() ** 2)


def dlogg(a):
    return 1 / (a + 1) + a.digamma() - (1 + a / 2).digamma()


def ball(lo, hi):
    lo, hi = arb(lo), arb(hi)
    return (lo + hi) / 2 + arb(0, (hi - lo) / 2)


def show(name, x, n=15):
    print(f"{name:55s} {x.str(n, radius=True)}")


print("== Theorem 1(a) ==")
show("g(1)", g(A(1)))
show("16/pi", 16 / PI)
print("g(1) - 16/pi contains 0:", (g(A(1)) - 16 / PI).contains(0))
g114 = g(A("1.14"))
show("g(1.14)", g114)
print("g(1.14) < 5.0543:", g114 < A("5.0543"))
astar = A("1.140780061")
gas = g(astar)
show("g(alpha_*) with alpha_* = 1.140780061", gas)
print("g(alpha_*) < 5.0542264:", gas < A("5.0542264"))

# inf g, by a method different from the paper's: enclose the zero of (log g)'
# by bisection, then show (log g)' < 0 on [0.45, a] and > 0 on [b, 2.45].
lo, hi = A("1.1"), A("1.2")
assert dlogg(lo) < 0 and dlogg(hi) > 0
for _ in range(60):
    mid = (lo + hi) / 2
    mid = arb(mid.mid())
    d = dlogg(mid)
    if d < 0:
        lo = mid
    elif d > 0:
        hi = mid
    else:
        break
print("zero of (log g)' enclosed in [%s, %s]" % (lo.str(15), hi.str(15)))


def sign_cover(a, b, want, n0=64):
    """certify sign of (log g)' on [a,b] by adaptive subdivision"""
    stack = [(arb(a), arb(b))]
    cnt = 0
    while stack:
        u, v = stack.pop()
        d = dlogg(ball(u, v))
        if (want < 0 and d < 0) or (want > 0 and d > 0):
            cnt += 1
            continue
        m = arb(((u + v) / 2).mid())
        if (v - u) < arb("1e-40"):
            raise RuntimeError("sign not certified near %s" % u.str(10))
        stack += [(u, m), (m, v)]
    return cnt


n1 = sign_cover(A("0.45"), lo, -1)
n2 = sign_cover(hi, A("2.45"), +1)
print("(log g)' < 0 certified on [0.45, a] with", n1, "balls; > 0 on [b, 2.45] with", n2, "balls")
gmin = g(ball(lo, hi))
show("g on the root ball [a,b]", gmin)
print("inf g in [5.0542262499, 5.0542263318]:",
      gmin > A("5.0542262499") and gmin < A("5.0542263318"))
print("g(alpha_*) - inf g <", (gas - gmin).upper().str(5))
# (0,0.45]: g >= 2(1+1/a) Gamma(1+a)/Gamma(1+a/2)^2 >= 2*0.8856*(1+1/0.45)
show("min Gamma on [1,2] (at 1.46163...)", A("1.4616321449683623").gamma())
show("2*0.8856*(1+1/0.45)", 2 * A("0.8856") * (1 + 1 / A("0.45")))
# g(a+2)/g(a) = 4a(a+3)/(a+2)^2 >= 1 iff 3a^2+8a-4 >= 0
show("root of 3a^2+8a-4", (-8 + A(112).sqrt()) / 6)
for a in ["0.7", "1.3", "2.2"]:
    a = A(a)
    r = g(a + 2) / g(a) - 4 * a * (a + 3) / (a + 2) ** 2
    print("check g(a+2)/g(a) formula at", a.str(3), r.contains(0))

print("\n== thresholds ==")
C1 = A("5.0543")
for name, C in [("C=5.0543", C1), ("C=g(alpha_*)", gas), ("C=g(1.14)", g114), ("C=7", A(7)),
                ("C=2.135", A("2.135")), ("C=2.1457", A("2.1457"))]:
    epsC = (1 / (2 * C - 1)).acos() * DEG
    os = (PI / 2 - (1 / (2 * C)).atan()) * DEG
    p3 = (1 / C).acos() * DEG
    show(f"{name}: eps_C = arccos(1/(2C-1)) [deg]", epsC)
    show(f"{name}: (OS) threshold pi/2-arctan(1/2C) [deg]", os)
    show(f"{name}: Prop 3 threshold arccos(1/C) [deg]", p3)
    show(f"{name}: crossover 180-eps_C in Thm 2(ii) [deg]", 180 - epsC)
    show(f"{name}: eta = 90 - eps_C [deg]", 90 - epsC)
    show(f"{name}: gain eps_OS - eps_C [deg]", os - epsC)
epsC = (1 / (2 * C1 - 1)).acos() * DEG
print("eps_C(5.0543) < 83.70:", epsC < A("83.70"), "; < 83.697:", epsC < A("83.697"),
      "; 2 eps_C < 167.394:", 2 * epsC < A("167.394"))
epsCg = (1 / (2 * gas - 1)).acos() * DEG
print("eps_C(g(alpha_*)) in (83.6968975, 83.6968976):", epsCg > A("83.6968975") and epsCg < A("83.6968976"))
print("crossover 180-eps_C(5.0543) > 96.30 (so 'for eps >= 96.30 deg (ii)-term dominates' fails just above 96.30):",
      180 - epsC > A("96.30"))
print("crossover 180-eps_C(g(alpha_*)) > 96.30:", 180 - epsCg > A("96.30"))
dpi2 = 1 / (2 * gas)
show("delta(pi/2) >= 1/(2 g(alpha_*))", dpi2)
print("1/(2 g(alpha_*)) > 0.098927:", dpi2 > A("0.098927"))
show("1/(2*5.0543)", 1 / (2 * C1))
show("1/2.135", 1 / A("2.135"))
show("1/5.0543", 1 / C1)
print("0.468901 >= 1/2.135:", A("0.468901") >= 1 / A("2.135"),
      "; 0.197952 >= 1/5.0543:", A("0.197952") >= 1 / C1)


def thm2(eps_deg, C):
    e = A(eps_deg) / DEG
    c = e.cos()
    if A(eps_deg) <= 90:
        return (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
    a = 1 / (2 * C)
    b = abs(c) / (1 + abs(c))
    return a if a > b else b


def osb(eps_deg, C):
    e = A(eps_deg) / DEG
    return (1 - 2 * C * e.cos() / e.sin()) / (2 * C)


print("\n== Table 1 (C = 5.0543) ==")
tab = {84: "0.005290", 85: "0.02233", 86: "0.03877", 88: "0.06991", 90: "0.09892",
       100: "0.1479", 120: "0.3333", 150: "0.4641", 179: "0.49996"}
tabos = {85: "0.01143", 86: "0.02899", 88: "0.06400", 90: "0.09892"}
for e, s in tab.items():
    v = thm2(e, C1)
    ulp = A(10) ** (-(len(s.split(".")[1])))
    ok_le = A(s) <= v
    ok_trunc = v < A(s) + ulp
    vg = thm2(e, gas)
    print(f"eps={e:3d}  Thm2 = {v.str(10)}  entry {s}  entry<=exact: {ok_le}  "
          f"rounded-down (exact < entry+1ulp): {ok_trunc}  increase with g(alpha_*): {(vg - v).str(4)} "
          f"(<2e-6: {vg - v < A('2e-6')})")
for e, s in tabos.items():
    v = osb(e, C1)
    ulp = A(10) ** (-(len(s.split(".")[1])))
    print(f"eps={e:3d}  (OS) = {v.str(10)}  entry {s}  entry<=exact: {A(s) <= v}  "
          f"rounded-down: {v < A(s) + ulp}  increase with g(alpha_*): {(osb(e, gas) - v).str(4)}")
show("(OS) at 84 deg (must be negative)", osb(84, C1))
show("Thm2(85)/(OS)(85) ('roughly doubles')", thm2(85, C1) / osb(85, C1))

print("\n== sign identity (i)-(OS) = (1-t^2) C/t^2 (t-1+1/C) / (2C) with t = tan(eps/2) ==")
for e in ["84.5", "86", "89"]:
    ee = A(e) / DEG
    t = (ee / 2).tan()
    lhs = thm2(e, C1) - osb(e, C1)
    rhs = (1 - t * t) * C1 / (t * t) * (t - 1 + 1 / C1) / (2 * C1)
    print(e, (lhs - rhs).contains(0), lhs.str(8))
show("(sqrt(1+4C^2)-1)/(2C)", ((1 + 4 * C1 ** 2).sqrt() - 1) / (2 * C1))
show("1-1/C", 1 - 1 / C1)

print("\n== Remark A4 and the Axler remark ==")


def G1(a, x):
    return arb(x).hypgeom_2f1(1 - a / 2, 1 - a / 2, 2)


a, s = A("0.69"), A("0.84")
show("g(0.69)", g(a))
show("2(a+1)G_a(s^2)+s^-2, a=0.69, s=0.84", 2 * (a + 1) * G1(a, s * s) + 1 / (s * s))
show("g(2)", g(A(2)))
show("g(alpha_*)+1", gas + 1)
a = A("0.786")
show("3(a+1) at a=0.786 (x=0 value of crude bound)", 3 * (a + 1))
show("g(0.786)", g(a))
