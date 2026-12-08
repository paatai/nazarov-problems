"""Paper audit 1, version 2: independent checks of Sections 5.2-5.9 and Remark 6.5.

Constants are re-derived from the bound chains written in the proofs (not copied from Table 1),
in exact rationals (sympy) with pi and sqrt(3) in 50-digit arithmetic (mpmath).
Run:  python3 check_v2.py > check_v2.txt
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
R = sp.Rational
out = []


def p(*a):
    out.append(" ".join(str(x) for x in a))


# ---------------------------------------------------------------- Lemma 5.2(d), re-derived
a = sp.symbols("a")  # placeholder; every bound below is a coefficient of a_1, a_2, a_1 a_2, a_3^2, ...
kappa = R(1, 10)                 # |s r_f'|, |s r_f''|, |h_s'| <= 1/10, Lemma 5.1(ii)
Pm, Pp = R(9, 10), R(11, 10)     # P = r_s(beta) in [9/10, 11/10]
u0 = R(1, 5) * Pp
s0_true = (Pm - u0) / Pp         # Lemma 3.1: S >= (r - |u|)/R
sig0 = R(3, 5)
sigs = Pm / Pp
c1 = 1 / (Pm * sig0)
Qm = Pm * sig0**3
# step 2: |d2 beta| <= c1 (|G_bb| c1^2 a1^2 + 2 a2 c1 a1), |G_bb| <= kappa + P_+
c2 = c1 * ((kappa + Pp) * c1**2 + 2 * c1)
# step 3: |P_s| <= a2 + kappa c1 a1
c3 = 1 + kappa * c1
# step 4: |P_ss| <= 2 a3 c1 a1 + kappa c1^2 a1^2 + kappa c2 a1 a2
c4 = 2 * c1 + kappa * c1**2 + kappa * c2
# step 5: |S_ss| <= c1^2 a1^2 + c2 a1 a2
c5 = c1**2 + c2
# step 6: |Q_s| <= |P_s| + 3 P_+ |S_s| ; |Q_ss| <= |P_ss| + 6|P_s||S_s| + 6 P_+ S_s^2 + 3 P_+ |S_ss|
c6 = c3 + 3 * Pp * c1
c7 = c4 + 6 * c3 * c1 + 6 * Pp * c1**2 + 3 * Pp * c5
c8 = 2 * c1
c9 = ((1 + kappa * c8) + 3 * Pp * c8) / Qm**2
Xi0 = 1 / Qm
Xi1 = c6 / Qm**2
Xi2 = c7 / Qm**2 + 2 * c6**2 / Qm**3
# Lemma 5.3(b): (1/4)[2 a0^2 (2 Xi0) H + 4 a0 (2 Xi1 a2) H^2/2 + (2 Xi2 a3^2) H^3/3], H <= 11/10
H = Pp
cE = R(1, 4) * (4 * Xi0 * H + 4 * Xi1 * H**2 + R(2, 3) * Xi2 * H**3)
# Lemma 5.3(c): (1/4)[2 a1 (2 Xi0) H^2/2 + (2 c9 a3) H^3/3]
cEp = R(1, 4) * (2 * Xi0 * H**2 + R(2, 3) * c9 * H**3)
# Lemma 5.3(d): (lam/2) a0^2 (8/3) + a0 (2 a0/sig0) + (1/2) H (20/9) a1^2/sig0^3, lam <= 1/5
cPhi = R(1, 5) * R(1, 2) * R(8, 3) + 2 / sig0 + R(1, 2) * H * R(20, 9) / sig0**3
cpsi0 = 1 / (Pm * sigs)
cpsi1 = 2 / (Pm * sigs)

table = {
    "Q_-": (Qm, R(243, 1250)), "c1": (c1, R(50, 27)), "c2": (c2, R(95000, 6561)),
    "c3": (c3, R(32, 27)), "c4": (c4, R(36050, 6561)), "c5": (c5, R(117500, 6561)),
    "c6": (c6, R(197, 27)), "c7": (c7, R(658700, 6561)), "c8": (c8, R(100, 27)),
    "c9": (c9, None), "Xi0": (Xi0, R(1250, 243)), "Xi1": (Xi1, None), "Xi2": (Xi2, None),
    "cPhi": (cPhi, R(11249, 1215)), "cE": (cE, None), "cE'": (cEp, None),
    "cpsi0": (cpsi0, R(110, 81)), "cpsi1": (cpsi1, R(220, 81)),
}
printed = {"c9": 359.7, "Xi1": 193.1, "Xi2": 17149.2, "cE": 4043.53, "cE'": 82.90}
p("== Lemma 5.2(b): sigma0 bound", s0_true, "=", float(s0_true), "> 3/5:", s0_true > sig0, "; sigma* =", sigs)
p("== Table 1 constants re-derived from the proofs")
for k, (v, printed_exact) in table.items():
    tag = ""
    if printed_exact is not None:
        tag = "matches printed exact value" if v == printed_exact else "MISMATCH with printed exact"
    else:
        tag = f"printed ~{printed[k]}; rounding ok: {abs(float(v) - printed[k]) < 0.051 * (1 if printed[k] > 1000 else 1)}"
    p(f"  {k:6s} = {str(v):40s} ~ {float(v):.6f}   {tag}")

pi, s3 = mp.pi, mp.sqrt(3)
CG = 11 * pi**2 / 18 * mp.mpf(cEp.p) / cEp.q * mp.mpf(cpsi1.p) / cpsi1.q
mult0 = s3 / 2 - mp.mpf(1) / 3
CA = (mp.mpf(cPhi.p) / cPhi.q) / (2 * mult0)
CB = CG / pi + mp.mpf(cEp.p) / cEp.q * mp.mpf(cpsi0.p) / cpsi0.q + mp.mpf(cE.p) / cE.q
CF = max(CA, pi**2 / 32 * CB)
p("== Section 5.8 constants (50 digits)")
p("  C_G =", mp.nstr(CG, 12), " < 1359:", CG < 1359)
p("  C_A =", mp.nstr(CA, 12), "; Table writes c_Phi/(sqrt3 - 2/3):", mp.nstr((mp.mpf(cPhi.p) / cPhi.q) / (s3 - mp.mpf(2) / 3), 12))
p("  C_B =", mp.nstr(CB, 12))
p("  C_F =", mp.nstr(CF, 12), " < 1416:", CF < 1416, "; C_F from Step B:", pi**2 / 32 * CB > CA)
p("  sqrt3/2 - 1/3 =", mp.nstr(mult0, 12), "> 0.53:", mult0 > mp.mpf("0.53"), "; 16/pi^2 =", mp.nstr(16 / pi**2, 12))
for M in (9, 8, 7):
    Cint = 8 * (2 + mp.mpf(1) / (M - 4))
    thr = 1 / (Cint**2 * CF)
    p(f"  M={M}: Lemma 5.7 constant 8(2+1/(M-4)) = {mp.nstr(Cint, 10)}, exponent 2(1-4/M) = {mp.nstr(2 * (1 - mp.mpf(4) / M), 6)}")
    if M >= 8:
        p(f"        closing factor Cint^2*1416*2e-6 = {mp.nstr(Cint**2 * 1416 * 2e-6, 8)} (< 1 means Step C closes);"
          f" threshold 1/(Cint^2 C_F) = {mp.nstr(thr, 6)}")
p("  121 pi/2025 =", mp.nstr(121 * pi / 2025, 10), "< 0.188:", 121 * pi / 2025 < mp.mpf("0.188"))
p("  309.76*1416*2e-6 =", 309.76 * 1416 * 2e-6)

# ---------------------------------------------------------------- Lemma 5.4(b), high precision scan
p("== Lemma 5.4(b): m_k lower bounds, lambda in (0, 1/2]")


def m_k(k, lam):
    return mp.sqrt(1 - lam**2) - mp.sin(k * mp.acos(lam)) / (k * lam)


worst2, worst0 = mp.inf, mp.inf
arg2 = arg0 = None
lams = [mp.mpf(10) ** (-mp.mpf(j) / 40) / 2 for j in range(0, 281)]  # 1/2 down to 5e-8
ks = list(range(4, 402, 2)) + [1000, 2002, 10000, 20002]
for lam in lams:
    for k in ks:
        v = m_k(k, lam)
        if k % 4 == 0:
            r = v / mult0
            if r < worst0:
                worst0, arg0 = r, (k, lam)
        elif k >= 6:
            r = v / (16 * lam**2 / pi**2)
            if r < worst2:
                worst2, arg2 = r, (k, lam)
p("  min m_k/(sqrt3/2-1/3), k=0 mod 4 :", mp.nstr(worst0, 8), "at k, lambda =", arg0[0], mp.nstr(arg0[1], 6))
p("  min m_k/(16 lambda^2/pi^2), k=2 mod 4, k>=6 :", mp.nstr(worst2, 8), "at k, lambda =", arg2[0], mp.nstr(arg2[1], 6))
lam = mp.mpf("0.3")
beta = mp.asin(lam)
for k in (2, 4, 6, 10):
    mu = mp.cos(mp.pi / 2 - beta) - mp.sin(k * (mp.pi / 2 - beta)) / (k * mp.sin(mp.pi / 2 - beta))
    p(f"  Lemma 5.4(a) at lambda=0.3, k={k}: m_k - cot(beta) mu_k = {mp.nstr(m_k(k, lam) - mu / mp.tan(beta), 5)}")

# ---------------------------------------------------------------- Remark 6.5, the identity
p("== Remark 6.5: det(y', y'') for y = (F/h) e'")
th = sp.symbols("theta")
Fs, hs = sp.Function("F")(th), sp.Function("h")(th)
e = sp.Matrix([sp.cos(th), sp.sin(th)])
ep = sp.Matrix([-sp.sin(th), sp.cos(th)])
y = (Fs / hs) * ep
det = lambda u, v: u[0] * v[1] - u[1] * v[0]
y1, y2 = y.diff(th), y.diff(th, 2)
r = hs + hs.diff(th, 2)
e1 = (2 * hs * Fs.diff(th)**2 - hs * Fs * Fs.diff(th, 2) - 2 * hs.diff(th) * Fs * Fs.diff(th)) / (Fs**2 * r)
p("  det(y,y') - F^2/h^2 =", sp.simplify(det(y, y1) - Fs**2 / hs**2))
p("  det(y',y'') - F^2 r (1+e1)/h^3 =", sp.simplify(det(y1, y2) - Fs**2 * r * (1 + e1) / hs**3))
x = hs * e + hs.diff(th) * ep
x1, x2 = x.diff(th), x.diff(th, 2)
p("  det(x,x') - r h =", sp.simplify(det(x, x1) - r * hs), "; det(x',x'') - r^2 =", sp.simplify(det(x1, x2) - r**2))
p("  hence kappa[y] = q(1+e1)/F^4 with q = r h^3, i.e. q (q o psi) = F^4/(1+e1)")

print("\n".join(out))
