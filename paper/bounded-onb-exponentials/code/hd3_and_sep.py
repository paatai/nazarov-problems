"""Constructor D: constants for (A) head-domination with m = 3 in the below regime and (B) the separated fixed-m theorem.

(A) theta = 0.7254, r = r_theta, beta = 2 - theta r, c' = 2/(beta^2 - theta^2), kappa = theta^2/beta^2,
    P = (2 + c' theta^2)(4 + 2 c' theta^2)/beta^3, c'' = P/(1 - kappa)  [bound e_j = d_j - d_{j+1} <= c'' Lam/((j+1)(j+2)(j+3))],
    a_minus = c' theta^2 + r c'' theta^3 + c'^2 theta^4 - 1  [Delta eps_k >= -a_minus/Lam^2],
    eta_bar = (1 + max(a_minus, 0))/2 ... see constructor_D.md section 6; dual-basis tails T_0, T_1, T_2, B_3, C_3^below.
    Also a floating-point sanity check of the bounds for d, e, Delta eps on a grid (mpmath).
(B) For eps in {0.4, 0.5} and m in {2, 3}: delta, a(delta), s_*, s_1, s_2, |S|, K_m, alpha_2(m) (exact arc integrals),
    n_0 and the resulting constants."""
import os
import mpmath as mp
from flint import arb, arb_mat, ctx

ctx.prec = 200
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hd3_and_sep.txt"), "w")


def say(s=""):
    print(s, flush=True)
    out.write(s + "\n")
    out.flush()


# (A) ---------------------------------------------------------------------------------------------
th = arb("0.7254")
r = (1 - (1 - th ** 2).sqrt()) / th
be = 2 - th * r
cp = 2 / (be ** 2 - th ** 2)
cD = cp * th ** 2
kap = th ** 2 / be ** 2
P = (2 + cD) * (4 + 2 * cD) / be ** 3
cpp = P / (1 - kap)
am = cD + r * cpp * th ** 3 + cp ** 2 * th ** 4 - 1
A1 = arb(1)  # |Delta eps| <= max(1, a_minus)/Lam^2 ; a_minus < 1 checked below
etab = (1 + am) / 2
say(f"(A) r={r.str(10)} beta={be.str(10)} c'={cp.str(10)} c_Delta={cD.str(10)} kappa={kap.str(10)}")
say(f"    P={P.str(10)} c''={cpp.str(10)} a_minus={am.str(10)} (must be < 1)  eta_bar=(1+a_minus)/2={etab.str(10)} (< 1)")
g = (1 + cD) ** 2


def lbar(j, s):
    v = arb(1)
    for l in range(3):
        if l != j:
            v *= (1 + cD) * (s - l) / abs(j - l)
    return v


pis = [arb(2), arb(1), arb(2)]
T = []
for i in range(3):
    tot = arb(0)
    for s in range(3, 400):
        ratio = (1 + arb(s - i) / 3) * r ** (s - i)
        corr = (lbar(1, s) + 2 * lbar(2, s) + s) / (pis[i] * (1 - etab))
        tot += ratio * (lbar(i, s) + corr)
    # tail s >= 400 is < 1e-100 (r^400 * poly), absorbed:
    tot += arb("1e-100")
    T.append(tot)
L1 = arb("1.24")
bL = 1 / (1 - 1 / L1 ** 2).sqrt()
mML = 2 / (arb.pi() * L1).sqrt() * (1 - 1 / L1 ** 2) ** (arb(1) / 8)
B3 = bL * sum(((1 + t) ** 2 for t in T), arb(0)).sqrt()
say(f"    T_0={T[0].str(8)} T_1={T[1].str(8)} T_2={T[2].str(8)}; B_3 = b_L sqrt(sum (1+T_i)^2) = {B3.str(8)}; "
    f"C_3^below = B_3 (mM)^(1/4) = {(B3 * mML).str(8)}")

# sanity check of the d, e, Delta eps bounds (floating point, mpmath 30 digits)
mp.mp.dps = 30
thf = mp.mpf("0.7254")
cpf = mp.mpf(cp.mid().str(20, radius=False))
cppf = mp.mpf(cpp.mid().str(20, radius=False))
amf = mp.mpf(am.mid().str(20, radius=False))
worst_e, worst_de_hi, worst_de_lo, mono_e = mp.mpf(0), mp.mpf(-10), mp.mpf(10), True
for n in (2, 3, 5, 10, 40, 200):
    for frac in (0.05, 0.3, 0.6, 0.9, 1.0):
        Lam = thf * (n + 1) * frac
        q = {j: mp.besselj(j + 1, Lam) / mp.besselj(j, Lam) for j in range(n + 1, n + 70)}
        d = {j: q[j] - q[j + 1] for j in range(n + 1, n + 69)}
        e = {j: d[j] - d[j + 1] for j in range(n + 1, n + 68)}
        for j in range(n + 1, n + 67):
            if e[j] < 0:
                mono_e = False
            worst_e = max(worst_e, e[j] / (cppf * Lam / ((j + 1) * (j + 2) * (j + 3))))
        eps = {k: k / Lam ** 2 + q[k + 1] / Lam + q[k + 1] * d[k + 1] for k in range(n, n + 60)}
        for k in range(n, n + 59):
            de = (eps[k + 1] - eps[k]) * Lam ** 2
            worst_de_hi = max(worst_de_hi, de)
            worst_de_lo = min(worst_de_lo, de)
say(f"    grid check: e_j >= 0 everywhere: {mono_e}; max e_j/(c'' Lam/((j+1)(j+2)(j+3))) = {mp.nstr(worst_e, 6)}; "
    f"Lam^2 Delta eps in [{mp.nstr(worst_de_lo, 6)}, {mp.nstr(worst_de_hi, 6)}] (bounds: [-{mp.nstr(amf, 4)}, 1])")
# check the eps formula = -d sigma/dLam
Lam0, k0 = mp.mpf("5.3"), 9
sig = lambda L: k0 / L - mp.besselj(k0 + 2, L) / mp.besselj(k0 + 1, L)
qq = lambda j, L: mp.besselj(j + 1, L) / mp.besselj(j, L)
epsf = k0 / Lam0 ** 2 + qq(k0 + 1, Lam0) / Lam0 + qq(k0 + 1, Lam0) * (qq(k0 + 1, Lam0) - qq(k0 + 2, Lam0))
say(f"    identity eps_k = -d sigma_k/dLam at (Lam,k)=(5.3,9): difference {mp.nstr(epsf + mp.diff(sig, Lam0), 3)}")

# (B) ---------------------------------------------------------------------------------------------
phi0 = (arb(1) / 3).acos()
sphi0 = phi0.sin()
b3 = (arb(9) / 8).sqrt()
m3M3 = 2 / (3 * arb.pi()).sqrt() * (1 - arb(1) / 9) ** (arb(1) / 8)


def a_of(dl):
    return 2 / arb.pi() * ((1 / (dl / 4).tan()).log() + dl + (2 * dl / (dl / 2).sin()).sqrt())


def Iarc(k, a):
    if k == 0:
        return arb.pi() - 2 * a
    return ((k * (arb.pi() - a)).sin() - (k * a).sin()) / k


for eps in (arb("0.4"), arb("0.5")):
    ss = sphi0 / (1 + eps)
    dl = phi0 - ss.asin()
    s1 = (1 + ss) / 2
    s2 = (1 + s1) / 2
    c1 = (1 - s1 ** 2).sqrt()
    S = 2 * (arb.pi() - 2 * s1.asin())
    a2 = s2.asin()
    say(f"(B) eps={eps.str(3)}: s_*={ss.str(8)} delta={dl.str(8)} a(delta)={a_of(dl).str(8)} s1={s1.str(8)} "
        f"s2={s2.str(8)} c1={c1.str(8)} |S|={S.str(8)}")
    for m in (2, 3, 4):
        K = (c1 / (s2 - s1) + m) / (s1 - ss) + c1 / (s1 - ss) ** 2
        A = arb_mat(m, m)
        for j in range(m):
            for l in range(m):
                A[j, l] = (Iarc(j - l, a2) - Iarc(j + l + 2, a2)) / arb.pi()
        # smallest eigenvalue via characteristic polynomial roots is awkward in arb; use mpmath on midpoints and
        # certify with a Gershgorin-type check on A - lam0 I (positive definiteness by Cholesky in arb)
        M = mp.matrix([[mp.mpf(A[j, l].mid().str(30, radius=False)) for l in range(m)] for j in range(m)])
        lam0 = min(mp.eigsy(M)[0])
        lam_low = arb(mp.nstr(lam0 * (1 - mp.mpf("1e-6")), 20))
        B = A - lam_low * arb_mat(m, m, [1 if j == l else 0 for j in range(m) for l in range(m)])
        # Sylvester's criterion in ball arithmetic: all leading principal minors of A - lam_low I are > 0
        ok = all(arb_mat(kk, kk, [B[j, l] for j in range(kk) for l in range(kk)]).det() > 0
                 for kk in range(1, m + 1))
        n0 = 4 * ss ** 2 * K ** 2 * S / (arb.pi() * lam_low ** 2)
        Bu = m ** arb("0.5") * b3 * (1 + a_of(dl)) * 2 / lam_low
        Csep = Bu * m3M3
        say(f"    m={m}: K_m={K.str(8)} alpha_2(m) >= {lam_low.str(8)} (Sylvester certified: {ok}); n_0 = {n0.str(6)}; "
            f"sup bound for n>=n_0: {Bu.str(6)} -> C = {Csep.str(6)}; Borwein-Erdelyi below n_0: sqrt(n_0+m) = "
            f"{(n0 + m).sqrt().str(6)}")
out.close()
