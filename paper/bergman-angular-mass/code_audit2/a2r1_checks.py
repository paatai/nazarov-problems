"""Auditor 2, confirmation round (revision 1): independent checks of the new statements.
(1) the threshold of Theorem 2 with C = inf g (Section 7), from an enclosure of inf g that does not use table_thm2.py;
(2) the crossover in the caption of Table 1;
(3) "level with polynomials of degree about 20--25" (Section 8, low valence), from the stored logs.
python-flint (Arb) at 256 bits."""
import json
from flint import arb, ctx

ctx.prec = 256
PI = arb.pi()
DEG = 180 / PI


def g(a):
    return 2 * (a + 1) * a.gamma() / ((1 + a / 2).gamma() ** 2)


def h(a):
    return 1 / (a + 1) + a.digamma() - (1 + a / 2).digamma()


def ball(lo, hi):
    lo, hi = arb(lo), arb(hi)
    return (lo + hi) / 2 + arb(0, (hi - lo) / 2)


def sign_cover(a, b, want):
    stack, cnt = [(arb(a), arb(b))], 0
    while stack:
        u, v = stack.pop()
        d = h(ball(u, v))
        if (want < 0 and d < 0) or (want > 0 and d > 0):
            cnt += 1
            continue
        if (v - u) < arb("1e-40"):
            raise RuntimeError("sign not certified near %s" % u.str(10))
        m = arb(((u + v) / 2).mid())
        stack += [(u, m), (m, v)]
    return cnt


def epsC(C):
    return (1 / (2 * C - 1)).acos() * DEG


print("== (1) Section 7: threshold of Theorem 2 with C = inf g ==")
lo, hi = arb("1.1"), arb("1.2")
for _ in range(70):
    mid = arb(((lo + hi) / 2).mid())
    d = h(mid)
    if d < 0:
        lo = mid
    elif d > 0:
        hi = mid
    else:
        break
n1, n2 = sign_cover(arb("0.45"), lo, -1), sign_cover(hi, arb("2.45"), +1)
print(f"zero of (log g)' in [{lo.str(16)}, {hi.str(16)}]; sign certified with {n1} + {n2} balls on [0.45, 2.45]")
print("(reductions (0, 0.45] and [2.45, oo) to [0.45, 2.45]: a2_constants.txt, round 1)")
gmin = g(ball(lo, hi))
gas = g(arb("1.140780061"))
L, U = arb(gmin.lower()), arb(gmin.upper())
print("inf g in", "[%s, %s]" % (L.str(22, radius=False), U.str(22, radius=False)))
e_lo, e_hi = epsC(L), epsC(U)
print("eps_C(inf g) in", "[%s, %s] deg" % (arb(e_lo.lower()).str(20, radius=False), arb(e_hi.upper()).str(20, radius=False)))
print("  inside (83.6968975, 83.6968976):", bool(e_lo > arb("83.6968975") and e_hi < arb("83.6968976")))
print("  inside the writer's enclosure [83.6968975650665 - 4e-14, 83.6968975650668 + 3e-15]:",
      bool(e_lo > arb("83.6968975650665") - arb("4e-14") and e_hi < arb("83.6968975650668") + arb("3e-15")))
d_over = epsC(gas) - e_lo
print("eps_C(g(alpha_*)) - eps_C(inf g) <", arb(d_over.upper()).str(5, radius=False), "deg;  < 1e-18 deg:", bool(d_over < arb("1e-18")))
print("eps_C(5.0543) - eps_C(inf g) =", (epsC(arb("5.0543")) - e_lo).str(8), "deg")

print("\n== (2) Table 1 caption: for eps >= 96.31 deg, |c|/(1+|c|) >= 1/(2C) with C = 5.0543 ==")
C = arb("5.0543")
x = 180 - epsC(C)
print("crossover 180 - eps_C =", x.str(12), "deg;  < 96.31:", bool(x < arb("96.31")), ";  > 96.30:", bool(x > arb("96.30")))
for e in ["96.30", "96.31"]:
    c = abs((arb(e) / DEG).cos())
    print(f"  eps = {e}: |c|/(1+|c|) = {(c / (1 + c)).str(10)}  1/(2C) = {(1 / (2 * C)).str(10)}")
print("  (|c|/(1+|c|) is increasing in eps on [90, 180), so the inequality at 96.31 gives it on [96.31, 180))")

print("\n== (3) Section 8, low valence: degree of the polynomials 'level with' 0.1018 (45 deg) and 0.0452 (30 deg) ==")
D = "../code/"
for e, fl, targ in [(45, ["sector_min_eps45.json", "sector_min_eps45_hi.json", "sector_min_eps45_hi2.json"], 0.1018),
                    (30, ["sector_min_eps30.json", "sector_min_eps30_hi.json"], 0.0452)]:
    d = {}
    for fn in fl:
        for k, v in json.load(open(D + fn))["delta_n_upper"].items():
            d[int(k)] = min(v, d.get(int(k), 1.0))
    run, best = {}, 1.0
    for n in sorted(d):
        best = min(best, d[n])
        run[n] = best
    first = min(n for n in run if run[n] <= targ)
    print(f"  eps = {e}: first degree with running minimum <= {targ}: n = {first} "
          f"(running min {run[first]:.6f}; at n = {first - 1}: {run[first - 1]:.6f})")
