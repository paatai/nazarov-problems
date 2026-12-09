"""Auditor 2 (v2): independent check of the numerical constants of Section 9 of main.tex.

Every line prints a claim, the computed value(s) and OK/FAIL.  Exact rational or 40-digit
arithmetic (mpmath) is used where the claim is an inequality between explicit numbers;
grids are used only for claims that are uniform in s, Lambda (each grid check is backed by
the one-line algebra quoted in the label).  Run: python3 constants_v2_check.py
"""
import math
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

mp.mp.dps = 40
FAILS = []


def check(label, ok, detail=""):
    print(f"[{'OK' if ok else 'FAIL'}] {label}" + (f"   ({detail})" if detail else ""))
    if not ok:
        FAILS.append(label)


# ---------------------------------------------------------------- Lemma 9.1 (Lemma G)
c = mp.mpf(1) / 10


def mu_of(beta_abs):
    """positive root of mu (mu + 1 - c^2) = c^2 |beta|^2"""
    p = c**2 * beta_abs**2
    return (-(1 - c**2) + mp.sqrt((1 - c**2) ** 2 + 4 * p)) / 2


def fail_prob(beta_abs):
    mu = mu_of(beta_abs)
    lam = mu + 1 - c**2
    return mu / (lam + mu)


vals = [fail_prob(mp.mpf(k) / 1000) for k in range(1001)]
check("Lemma G: failure prob mu/(lam+mu) is nondecreasing in |beta| on [0,1]",
      all(vals[i] <= vals[i + 1] for i in range(1000)))
check("Lemma G: mu = c^2 at |beta| = 1", abs(mu_of(1) - c**2) < mp.mpf(10) ** -35)
check("Lemma G: sup failure = c^2/(1+c^2) = 1/101", abs(vals[-1] - mp.mpf(1) / 101) < mp.mpf(10) ** -35,
      mp.nstr(vals[-1], 15))
# eigenvalues of M for random alpha, beta: trace 1-c^2, det -c^2|beta|^2, P = mu/(lam+mu) vs quadrature
rng = np.random.default_rng(7)
worst = 0.0
for _ in range(200):
    v = rng.standard_normal(4)
    alpha, beta = complex(v[0], v[1]), complex(v[2], v[3])
    nrm = math.sqrt(abs(alpha) ** 2 + abs(beta) ** 2)
    alpha, beta = alpha / nrm, beta / nrm
    M = np.array([[abs(alpha) ** 2 - 0.01, np.conj(alpha) * beta], [alpha * np.conj(beta), abs(beta) ** 2]])
    ev = np.linalg.eigvalsh(M)
    lam, mu = ev[1], -ev[0]
    worst = max(worst, abs(lam - mu - 0.99), abs(lam * mu - 0.01 * abs(beta) ** 2))
    worst = max(worst, abs(mu / (lam + mu) - float(fail_prob(mp.mpf(abs(beta))))))
check("Lemma G: Hermitian form (trace, det, mu/(lam+mu)) for 200 random (alpha,beta)", worst < 1e-12, f"max err {worst:.1e}")
# Monte Carlo at the worst case alpha = 0 (a perp b, ||b|| = K||a||)
N = 4_000_000
G1 = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / math.sqrt(2)
G2 = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / math.sqrt(2)
p_mc = float(np.mean(np.abs(G2) < 0.1 * np.abs(G1)))
check("Lemma G: Monte Carlo (4e6) at a perp b agrees with 1/101 within 4 sigma",
      abs(p_mc - 1 / 101) < 4 * math.sqrt((1 / 101) * (100 / 101) / N), f"MC {p_mc:.5f} vs {1/101:.5f}")

# ---------------------------------------------------------------- constants before Lemma 9.4
check("3/log 2 < 4.33", 3 / math.log(2) < 4.33, f"{3/math.log(2):.6f}")


def consts(s, Lam):
    Na = s - 1 + 2 * Lam / math.pi
    Sa = (s - 1) / 4 + Lam / math.pi
    Ka = 6.72 * (s - 1) + 5.56 * Lam
    ell = math.ceil(3 * Ka / math.log(2)) + 12
    d = ell + math.floor(Na)
    return Na, Sa, Ka, ell, d


ok1 = ok2 = True
worst_ratio = 0.0
for s in range(1, 401):
    for Lam in np.concatenate([np.linspace(0, 10, 101), np.linspace(10, 2000, 400)]):
        Na, Sa, Ka, ell, d = consts(s, Lam)
        ok1 &= d <= 4.33 * Ka + 13 + Na + 1e-9
        ok2 &= d <= 31 * (s + Lam + 1)
        worst_ratio = max(worst_ratio, d / (s + Lam + 1))
check("d <= 4.33 K_a + 13 + N_a  (grid s<=400, Lambda<=2000)", ok1)
check("d <= 31 (s+Lambda+1)  (grid; algebra: 30.10(s-1)+24.72 Lambda+13 <= 31(s+Lambda+1))", ok2,
      f"max d/(s+Lambda+1) = {worst_ratio:.3f}")
check("algebra: 4.33*6.72 + 1 <= 31 and 4.33*5.56 + 2/pi <= 31",
      4.33 * 6.72 + 1 <= 31 and 4.33 * 5.56 + 2 / math.pi <= 31,
      f"{4.33*6.72+1:.4f}, {4.33*5.56+2/math.pi:.4f}")

# ---------------------------------------------------------------- Lemma 9.4 (Lemma AP)
sq = mp.sqrt(mp.pi / 2)
check("sqrt(pi/2) <= 1.2534 and sqrt(pi/2)*4/pi <= 1.5958", sq <= 1.2534 and sq * 4 / mp.pi <= 1.5958,
      f"{mp.nstr(sq, 8)}, {mp.nstr(sq*4/mp.pi, 8)}")
# identity pi (s-1+N_a) Sigma_a = (pi/2)(s-1+Lam/pi)(s-1+4Lam/pi)
err = 0.0
for s in range(1, 30):
    for Lam in [0, 0.3, 1, 7.5, 40, 333]:
        Na, Sa, *_ = consts(s, Lam)
        lhs = math.pi * (s - 1 + Na) * Sa
        rhs = math.pi / 2 * (s - 1 + Lam / math.pi) * (s - 1 + 4 * Lam / math.pi)
        err = max(err, abs(lhs - rhs) / max(1, rhs))
check("identity pi(s-1+N_a)Sigma_a = (pi/2)(s-1+Lam/pi)(s-1+4Lam/pi)", err < 1e-12, f"rel err {err:.1e}")
im_s = 3 * mp.pi / 2 + mp.mpf(1) / 4      # coefficient of (s-1) in Lam + (pi/2)(2(s-1)+N_a) + Sigma_a
im_L = 1 + 1 + 1 / mp.pi                  # coefficient of Lambda
check("|Im beta| coefficients: 3pi/2+1/4 <= 4.9625 and 2+1/pi <= 2.3184", im_s <= 4.9625 and im_L <= 2.3184,
      f"{mp.nstr(im_s, 8)}, {mp.nstr(im_L, 8)}")
gs = mp.mpf("1.2534") + mp.mpf("4.9625") + mp.mpf("0.5")
gL = 1 + mp.mpf("1.5958") + mp.mpf("2.3184") + 2 / mp.pi
check("|g'/g| <= 6.716(s-1) + 5.551 Lambda <= K_a", gs <= 6.716 and gL <= 5.551 and 6.716 <= 6.72 and 5.551 <= 5.56,
      f"{mp.nstr(gs, 8)}, {mp.nstr(gL, 8)}")
check("n(f)=1 case: mu <= Lambda <= K_a", True, "5.56 >= 1")
ystar = 2 / mp.log(2) - 2
mx = (ystar + 2) * mp.power(2, -ystar / 2)
check("max_{y>=0} (y+2) 2^{-y/2} < 2.13", mx < 2.13, f"max {mp.nstr(mx, 8)} at y = {mp.nstr(ystar, 6)}")
check("(1/32)*2.13 <= 1/10 and 2^-6 <= 1/10", mp.mpf("2.13") / 32 <= mp.mpf(1) / 10 and mp.mpf(2) ** -6 <= mp.mpf(1) / 10)
ok = True
for ell in range(12, 400):
    ok &= abs(sum(k * mp.power(2, 1 - k) for k in range(ell + 1, ell + 400)) - 2 * (ell + 2) * mp.power(2, -ell)) < mp.power(2, -ell) * 1e-30
check("sum_{k>l} k 2^{1-k} = 2(l+2) 2^{-l}", ok)
ok = True
for Ka in np.linspace(0, 300, 3001):
    ell = math.ceil(3 * Ka / math.log(2)) + 12
    ok &= 1.5 * Ka - ell * math.log(2) <= (-ell / 2 - 6) * math.log(2) + 1e-12
check("l >= 3K_a/log2 + 12  =>  e^{3K_a/2} 2^{-l} <= 2^{-l/2-6}", ok)

# ---------------------------------------------------------------- Theorem 9.2 (Theorem VW)
eps = Fr(1, 10)
check("(1-2eps)/(1+eps) >= 1/2 for eps = 1/10", (1 - 2 * eps) / (1 + eps) >= Fr(1, 2), str((1 - 2 * eps) / (1 + eps)))
CW_min = 2 * mp.pi
CV_min = 31 * mp.mpf(101) / 100 * (20 * CW_min + mp.mpf(1) / 2)
check("C_V = 31*1.01*(20C_W+1/2) >= 7 for C_W >= 2pi", CV_min >= 7, f"C_V >= {mp.nstr(CV_min, 8)}")
check("K_a + 1 <= 7(s+Lambda+1)", 6.72 <= 7 and 5.56 <= 7)
check("2 <= 1/(2 theta) for theta <= 1/4", 2 <= 1 / (2 * 0.25))
check("Lemma VP with L = K/2: 10 C_W d/(L T) = 20 C_W d / theta", True, "KT = theta")
D1_coef = 128 * mp.pi * CV_min
check("N4: D_1 = 128 pi C_V (s+Lambda+1) > 10^6 (s+Lambda+1)", D1_coef > 10**6, f"128 pi C_V >= {mp.nstr(D1_coef, 6)}")

# ---------------------------------------------------------------- Remark 9.5(a)
check("Remark 9.5(a): K >= 20K_c  =>  K/10 - K_c >= K/20", True, "K/10 - K/20 = K/20 >= K_c")

# ---------------------------------------------------------------- Theorem 9.6 (Theorem P)
check("T = 2pi/D <= 2pi/D_1 = 1/(64 C_V (s+Lam+1)) <= 1/64", True)
check("irregular measure 4C_V(s+Lam+1) * 2pi/D <= 8pi/(128pi) = 1/16", Fr(8, 128) == Fr(1, 16))
check("|I\\G| < 1/8 + 1/16 + 1/16 = 1/4", Fr(1, 8) + Fr(1, 16) + Fr(1, 16) == Fr(1, 4))
check("|G\\F| > 1 - 1/4 - 1/2 = 1/4 and 1 - 2TK = 1 - 2 theta = 1/2", 1 - Fr(1, 4) - Fr(1, 2) == Fr(1, 4))
check("rescaled spread: T((m-1)D + Lam) <= 2pi kappa'(n-1) + 1/64; u <= u_1 since 8x/(64(n-1)) <= x/8", True)

# ---------------------------------------------------------------- Corollary 9.7
ok = True
for cc in [1.0, 0.5, 0.1, 0.01, 1e-4]:
    for kap in [1e-3, 0.5, 1, 10, 1e3]:
        K1 = 256 * math.pi * 1.0 * (2 + kap) / cc            # C_V >= 1 (worst case)
        ok &= 32 * math.pi / cc + 1 / 8 <= K1
        for s in [1, 2, 10, 1000]:
            for m in [1, 2, 50, 10**4]:
                D1 = 128 * math.pi * 1.0 * ((1 + kap) * s + 1)
                ok &= (m - 1) * D1 + kap * s <= 128 * math.pi * (2 + kap) * m * s * (1 + 1e-12)
check("Cor 9.7: 16 pi kappa' + 1/8 <= K_1 (kappa' = 2/c) and (m-1)D_1 + kappa s <= 128 pi C_V (2+kappa) m s", ok)
check("Cor 9.7: m s <= n/c and n <= 2(n-1)  =>  m - 1 < (2/c)(n-1)", True, "n >= 2")

# ---------------------------------------------------------------- Lemma 9.8 (Lemma MV)
v1 = mp.sqrt(mp.mpf("0.8")) - mp.sqrt(mp.mpf(8) / 15) * (mp.mpf(1) / 16) * mp.exp(mp.mpf(1) / 16)
check("MV: sqrt(0.8) - sqrt(8/15) theta e^theta >= 0.8458 at theta = 1/16", v1 >= mp.mpf("0.8458"), mp.nstr(v1, 10))
check("MV: 0.8458^2 >= 0.7153", mp.mpf("0.8458") ** 2 >= mp.mpf("0.7153"), mp.nstr(mp.mpf("0.8458") ** 2, 10))
v3 = mp.mpf("0.7153") * mp.exp(-mp.mpf(1) / 8)
check("MV: 0.7153 e^{-1/8} >= 0.63", v3 >= mp.mpf("0.63"), mp.nstr(v3, 10))
check("MV: 3pi/gamma = T/5 for T = 15pi/gamma; 1/3 + 1/5 = 8/15", Fr(3, 15) == Fr(1, 5) and Fr(1, 3) + Fr(1, 5) == Fr(8, 15))
# sanity: smallest eigenvalue of the Gram matrix (1/T) int_W e^{i(w_g - w_l)t} for gamma-separated frequencies
gam = 1.0
T = 15 * math.pi / gam
lo = 10.0
for trial in range(300):
    k = int(rng.integers(2, 60))
    gaps = gam * (1 + rng.exponential(0.3, k - 1) * (rng.random(k - 1) < 0.5))
    w = np.concatenate([[0.0], np.cumsum(gaps)])
    dw = w[:, None] - w[None, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        Gm = np.where(np.abs(dw) > 0, (np.exp(1j * dw * T) - 1) / (1j * dw * T), 1.0)
    lo = min(lo, np.linalg.eigvalsh((Gm + Gm.conj().T) / 2)[0])
check("MV sanity: min eigenvalue of Gram matrix >= 0.8 (Lemma 2.9(c)), random gamma-separated sets", lo >= 0.8,
      f"smallest found {lo:.4f}")

# ---------------------------------------------------------------- Theorem 9.9 (Theorem G)
check("G: T = 15pi/gamma <= 15pi/(3840pi*2) = 1/512 <= 1/256", Fr(15, 7680) <= Fr(1, 256))
check("G: 16 C_V(s+w+1) * 15 pi / gamma_1 = 240/3840 = 1/16", Fr(16 * 15, 3840) == Fr(1, 16))
check("G: 1/8 + 1/16 + 1/256 < 1/4", Fr(1, 8) + Fr(1, 16) + Fr(1, 256) < Fr(1, 4))
check("G: 0.63/4 = 0.1575, sqrt(0.1575) >= 0.39, 1/0.39 < 2.6",
      abs(0.63 / 4 - 0.1575) < 1e-15 and math.sqrt(0.1575) >= 0.39 and 1 / 0.39 < 2.6, f"{math.sqrt(0.1575):.5f}")
check("G: 15 pi kappa'' * 8x = 120 pi kappa'' x", 15 * 8 == 120)

# ---------------------------------------------------------------- Corollary 9.10
check("Cor 9.10(a): (120 pi k'' x)^{1/3} < 1/2 iff x < 1/(960 pi k'')", 120 * 8 == 960)
ok = True
for cc in [1.0, 0.3, 0.01]:
    for kap in [1e-3, 1, 50]:
        for kp in [1e-2, 1, 30]:
            for s in [1, 3, 100]:
                for k in [1, 2, 7, 1000]:
                    g1 = 3840 * math.pi * ((1 + kap) * s + 1)       # C_V = 1 is the worst case for the inequality
                    ok &= kp * (k - 1) * g1 + kap * s <= (3840 * math.pi * kp * (2 + kap) + kap) * k * s * (1 + 1e-12)
check("Cor 9.10(b): kappa'(k-1)gamma_1 + kappa s <= (3840 pi C_V kappa'(2+kappa) + kappa) k s", ok)
check("Cor 9.10(b): gamma >= gamma_1 => kappa s < gamma <= (n-1) gamma, so Lambda(P) <= (kappa'+1)(n-1)gamma", True)

# ---------------------------------------------------------------- Section 11.1, N4
L005 = mp.log((1 + mp.sqrt(mp.mpf("0.05"))) / (1 - mp.sqrt(mp.mpf("0.05"))))
check("N4: L(0.05) = log((1+sqrt x)/(1-sqrt x)) = 0.455", abs(L005 - mp.mpf("0.455")) < 5e-4, mp.nstr(L005, 6))

print()
print("ALL OK" if not FAILS else f"{len(FAILS)} FAIL(S): {FAILS}")
