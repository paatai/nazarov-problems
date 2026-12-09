"""Paper auditor 2: high-precision recheck of the Corollary D chain on the samples that failed in float64
(constants_check.py), and of tau_p(t) = t - log(beta_p) + o(1).  Usage: python3 corD_tau_mp_check.py"""
import math, random
import mpmath as mp
mp.mp.dps = 60
rng = random.Random(7)
# replay constants_check.py's random stream: Theorem C loop first (2e5 draws of 3 numbers), then Corollary D loop
for _ in range(200000):
    q = rng.choice([1.1, 1.25, 1.5, 3, 4, 6, 10]); n = rng.randint(1, 3000); a = rng.uniform(0, n)
fl_fail = mp_fail = 0
worst = None
for _ in range(200000):
    q = rng.choice([1.1, 1.25, 1.5, 3, 4, 6, 10]); r = max(q, q / (q - 1))
    th = rng.uniform(0.01, 1); cp = rng.uniform(0.001, 1); n = rng.randint(1, 5000)
    d = rng.randint(max(1, math.ceil(th * n)), n)
    Phi = lambda y: 1 - (1 - y ** r) ** (1 / r)
    lam = n * Phi(cp * d / n); c = Phi(cp * th) / th
    if not (lam / d >= c - 1e-12 and c >= cp ** r * th ** (r - 1) / r - 1e-15 and lam >= cp ** r * th ** (r - 1) / r * d - 1e-9):
        fl_fail += 1
        R, T, C, N, D = mp.mpf(r), mp.mpf(th), mp.mpf(cp), mp.mpf(n), mp.mpf(d)
        PhiM = lambda y: -mp.expm1(mp.log1p(-y ** R) / R)
        lamM = N * PhiM(C * D / N); cM = PhiM(C * T) / T; low = C ** R * T ** (R - 1) / R
        ok = lamM / D >= cM * (1 - mp.mpf(10) ** -40) and cM >= low * (1 - mp.mpf(10) ** -40) and lamM >= low * D * (1 - mp.mpf(10) ** -40)
        if not ok:
            mp_fail += 1
            worst = (q, th, cp, n, d)
        if fl_fail <= 3:
            print("float64 failure sample:", dict(p=q, theta=th, cprime=cp, n=n, d=d, Phi_float=Phi(cp * th), Phi_mp=mp.nstr(PhiM(C * T), 8), lower=mp.nstr(low * T, 8)))
print("Corollary D: float64 failures =", fl_fail, "; failures in 60-digit arithmetic =", mp_fail, worst or "")
for p in (1.25, 3, 6):
    b = 1 / (2 - (1 + 2 / mp.pi * mp.atan(abs(p - 2) / (2 * mp.sqrt(p - 1)))))
    for t in (10, 30, 60):
        tau = 2 * mp.atanh(mp.tanh(mp.mpf(t) / 2) ** b)
        print(f"p={p}, t={t}: tau - (t - log beta) = {mp.nstr(tau - (t - mp.log(b)), 5)}")
