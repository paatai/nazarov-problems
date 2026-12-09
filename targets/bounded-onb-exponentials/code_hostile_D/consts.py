"""Hostile audit D: independent ball-arithmetic recomputation of every decimal constant in constructor_D.md,
sections 3-6 (Theorem 1, Lemma E, HD_3, Theorem 2, Theorem 3, the switching inequalities of Theorems 3-4).
Written from the formulas in the text, not from code_D.  Output: consts.txt."""
import os
from flint import arb, arb_mat, ctx

ctx.prec = 256
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "consts.txt"), "w")


def say(s=""):
    print(s, flush=True)
    out.write(s + "\n")


def lt(a, b):
    """certified a < b"""
    return bool(a < b)


th = arb("0.7254")
r = (1 - (1 - th * th).sqrt()) / th
be = 2 - th * r
cp = 2 / (be * be - th * th)
kap = th * th / (be * be)
cD = cp * th * th
say("== section 3 (Lemma R1) ==")
say(f"r = {r.str(12)}; beta = {be.str(12)}; theta/r = {(th / r).str(12)} (beta = theta/r)")
say(f"c' = {cp.str(12)}; kappa = {kap.str(12)}; r^2 = {(r * r).str(12)} (kappa = r^2)")
say(f"c_Delta = c' theta^2 = {cD.str(12)}; 2r^2/(1-r^2) = {(2 * r * r / (1 - r * r)).str(12)}")
cpp = (2 + cD) * (4 + 2 * cD) / (be ** 3 * (1 - kap))
say(f"c'' = {cpp.str(12)}")
am = cD + r * cpp * th ** 3 + cp * cp * th ** 4 - 1
etab = (1 + am) / 2
say(f"a_- = {am.str(12)}; eta_bar = {etab.str(12)}; a_- < 1: {lt(am, arb(1))}")

say("== section 4.2 (m = 2 below) ==")
S1 = r / (1 - r) ** 2
S2 = r * (1 + r) / (1 - r) ** 3
# direct partial sums as a cross-check of the closed forms
S1d = sum((s * r ** s for s in range(1, 600)), arb(0))
S2d = sum((s * s * r ** s for s in range(1, 600)), arb(0))
say(f"S1 = {S1.str(12)} (direct {S1d.str(12)}); S2 = {S2.str(12)} (direct {S2d.str(12)})")
T0 = sum(((1 + arb(s + 1) / 3) * r ** (s + 1) * s * (1 + cD) for s in range(1, 600)), arb(0))
T1 = sum(((1 + arb(s) / 4) * r ** s * (1 + s * (1 + cD)) for s in range(1, 600)), arb(0))
say(f"T0 (direct sum) = {T0.str(12)}; closed form {((1 + cD) * r * (arb(4) / 3 * S1 + S2 / 3)).str(12)}")
say(f"T1 (direct sum) = {T1.str(12)}; closed form {(r / (1 - r) + (arb(5) / 4 + cD) * S1 + (1 + cD) / 4 * S2).str(12)}")
L1 = arb("1.24")
bL1 = 1 / (1 - 1 / (L1 * L1)).sqrt()
mM1 = 2 / (arb.pi() * L1).sqrt() * (1 - 1 / (L1 * L1)) ** (arb(1) / 8)
BV2 = bL1 * ((1 + T0) ** 2 + (1 + T1) ** 2).sqrt()
say(f"b_1.24 = {bL1.str(12)}; b_1.24^(1/2) = {bL1.sqrt().str(10)}; (m M)^(1/4) = {mM1.str(12)}")
say(f"B_V = {BV2.str(12)}; C_below = {(BV2 * mM1).str(12)}; < 8.8733: {lt(BV2 * mM1, arb('8.8733'))}")

say("== section 4.3 (m = 2 above) ==")
v = 1 / arb("1.755")
eps = 3 / (arb("1.755") * 3)
Q = 1 - v * v
a11, a12, a22 = 1 / Q, eps / Q, eps * eps / Q + 4
lmax = (a11 + a22) / 2 + (((a22 - a11) / 2) ** 2 + a12 * a12).sqrt()
X2 = 8 / (3 * arb.pi()) * v ** 3 * lmax
say(f"Lam_min = 1.755*3 = {(arb('1.755') * 3).str(8)}; eps = 3/Lam <= {eps.str(10)}; v <= {v.str(10)}")
say(f"lambda_max(M) = {lmax.str(10)}; ||X||^2 <= {X2.str(10)}; lambda_min(G) >= {(1 - X2).str(10)}")
phi0 = (arb(1) / 3).acos()


def a_of(dl):
    return 2 / arb.pi() * ((1 / (dl / 4).tan()).log() + dl + (2 * dl / (dl / 2).sin()).sqrt())


d36 = arb("0.36")
say(f"phi0 = {phi0.str(10)}; sin(phi0-0.36) = {(phi0 - d36).sin().str(10)}; 4/(3*1.755) = {(arb(4) / (3 * arb('1.755'))).str(10)};"
    f" ok: {lt(arb(4) / (3 * arb('1.755')), (phi0 - d36).sin())}")
b3 = (arb(9) / 8).sqrt()
rem = b3 * (1 + a_of(d36))
mM3 = 2 / (3 * arb.pi()).sqrt() * (1 - arb(1) / 9) ** (arb(1) / 8)
BVa = 2 ** arb("0.5") * rem / (1 - X2).sqrt()
say(f"a(0.36) = {a_of(d36).str(10)}; sup|r_l| <= {rem.str(10)}; B_V = {BVa.str(10)}; (m3M3)^(1/4) = {mM3.str(10)}")
say(f"C_above = {(BVa * mM3).str(10)}; < 7.5995: {lt(BVa * mM3, arb('7.5995'))}")
say(f"(9/8)^(1/4) = {(arb(9) / 8).root(4).str(8)}")

say("== section 6.2 (HD_3) ==")


def lbar(j, s):
    p = arb(1)
    for l in range(3):
        if l != j:
            p *= (1 + cD) * (s - l) / abs(j - l)
    return p


pis = {0: 2, 1: 1, 2: 2}
Ts = []
for i in range(3):
    tot = arb(0)
    for s in range(3, 700):
        tot += (1 + arb(s - i) / 3) * r ** (s - i) * (lbar(i, s) + (lbar(1, s) + 2 * lbar(2, s) + s) / (pis[i] * (1 - etab)))
    Ts.append(tot)
say("T_i (sum s=3..699; the tail is < 1e-240): " + ", ".join(t.str(10) for t in Ts))
B3 = bL1 * sum(((1 + t) ** 2 for t in Ts), arb(0)).sqrt()
say(f"B_3 = {B3.str(10)}; C = {(B3 * mM1).str(10)}")

say("== section 5 (Theorem 2) ==")
sphi0 = phi0.sin()
say(f"sin(phi0) = {sphi0.str(12)} vs 2 sqrt2/3 = {(2 * arb(2).sqrt() / 3).str(12)}")


def arc_int(k, a):
    # int_a^{pi-a} cos(k phi) d phi
    if k == 0:
        return arb.pi() - 2 * a
    return ((k * (arb.pi() - a)).sin() - (k * a).sin()) / k


def lam_min_bracket(A, m):
    """bracket lambda_min of a symmetric arb matrix: bisection with Cholesky-type test via leading minors."""
    def posdef(lam):
        B = arb_mat(m, m)
        for j in range(m):
            for l in range(m):
                B[j, l] = A[j, l] - (lam if j == l else 0)
        res = True
        for kk in range(1, m + 1):
            d = arb_mat(kk, kk, [B[j, l] for j in range(kk) for l in range(kk)]).det()
            if not (d > 0):
                res = False
                break
        return res
    lo, hi = arb(0), arb(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        mid = arb(mid.mid())
        if posdef(mid):
            lo = mid
        else:
            hi = mid
    return lo, hi, posdef(lo)


for epsv in ("0.5",):
    e = arb(epsv)
    ss = sphi0 / (1 + e)
    dl = phi0 - ss.asin()
    s1 = (1 + ss) / 2
    s2 = (1 + s1) / 2
    c1 = (1 - s1 * s1).sqrt()
    S = 2 * (arb.pi() - 2 * s1.asin())
    say(f"eps={epsv}: s_*={ss.str(10)} delta={dl.str(10)} a(delta)={a_of(dl).str(10)} s1={s1.str(10)} s2={s2.str(10)} "
        f"c1={c1.str(10)} |S|={S.str(10)}")
    for m in (2, 3, 4):
        K = (c1 / (s2 - s1) + m) / (s1 - ss) + c1 / (s1 - ss) ** 2
        a2 = s2.asin()
        A = arb_mat(m, m)
        for j in range(m):
            for l in range(m):
                A[j, l] = (arc_int(j - l, a2) - arc_int(j + l + 2, a2)) / arb.pi()
        lo, hi, ok = lam_min_bracket(A, m)
        n0 = 4 * ss * ss * K * K * S / (arb.pi() * lo * lo)
        Bv = 2 * arb(m).sqrt() * b3 * (1 + a_of(dl)) / lo
        say(f"  m={m}: K_m={K.str(10)}; alpha in [{lo.str(10)}, {hi.str(10)}] (lower end certified pos.def.: {ok}); "
            f"n_0 = {n0.str(10)}; C(n>=n0) = {(mM3 * Bv).str(10)}; sqrt(n0+m) = {(n0 + m).sqrt().str(10)}")

say("== switching inequalities (Theorems 3, 4) ==")
for m, nmin in ((3, 19), (2, 10), (4, 39)):
    okall = all(lt(arb("1.5") * (n + m) / arb(2).sqrt(), arb("1.17") * (n + 1)) or
                (arb("1.5") * (n + m) / arb(2).sqrt() == arb("1.17") * (n + 1)) for n in range(nmin, nmin + 2000))
    say(f"m={m}: 1.17(n+1) >= 1.5(n+m)/sqrt2 for n in [{nmin}, {nmin + 2000}): {okall}; threshold n >= "
        f"{((1.5 / 2 ** 0.5) * m - 1.17) / (1.17 - 1.5 / 2 ** 0.5):.4f}")
say(f"Theorem 4 claim n >= 9.71m - 10.7: slope {(1.5 / 2 ** 0.5) / (1.17 - 1.5 / 2 ** 0.5):.5f}, "
    f"intercept {-1.17 / (1.17 - 1.5 / 2 ** 0.5):.5f}")
say(f"Theorem 1 above: (n+2)/(1.755(n+1)) at n=2: {(arb(4) / (3 * arb('1.755'))).str(10)}")
say(f"K_W(L=3) a=1/2: 3/(2a w_a) with w_a = (4/(3 pi)) sqrt(1-4/9): {(3 / ((4 / (3 * arb.pi())) * (1 - arb(4) / 9).sqrt())).str(10)}")
L = arb("1.24")
aa = arb("0.081")
tt = (2 * aa + 1) / L
wa = 4 / (arb.pi() * L) * (1 - tt * tt).sqrt()
say(f"K_W(L=1.24) a=0.081: w_a = {wa.str(10)}, 3/(2a w_a) = {(3 / (2 * aa * wa)).str(10)}; need a <= (L-1)/2 = {((L - 1) / 2).str(5)}")
out.close()
