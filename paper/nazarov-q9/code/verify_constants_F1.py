"""Numerical inequalities of Section 8 (the terminal diagonal, C(K) >= c ln K), in 40-digit arithmetic.

Also prints, for information, the exact probability of the event E_k (script E_k in the paper) of Step 2 at the real parameters for
m = 1 and m = 2 (all k), computed from binomial laws; the proof only uses the lower bound 0.07158.
Usage: python3 verify_constants_F1.py
"""
from fractions import Fraction
from mpmath import mp, mpf, sqrt, exp, log, pi
import numpy as np
from scipy.stats import binom

mp.dps = 40
phi = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
ok = True


def check(name, cond, *vals):
    global ok
    ok &= bool(cond)
    print(("OK  " if cond else "FAIL"), name, *[mp.nstr(v, 12) for v in vals])


C0, eta, gamma, rho = mpf("0.7975"), mpf(1) / 100, mpf("3e-4"), mpf("0.05")
check("Step 1: 0.5 + 0.01 + 0.2 + 0.2 = 0.91 (exact rationals)",
      Fraction(1, 2) + Fraction(1, 100) + Fraction(1, 5) + Fraction(1, 5) == Fraction(91, 100))
check("Step 2 (Kolmogorov): eta/0.2^2 = 0.25", eta / mpf("0.04") == mpf("0.25"))
check("Step 2: sum_{q>=1} 16^-q = 1/15, sum_{q>=1} 4^-q = 1/3",
      (mpf(1) / 16) / (1 - mpf(1) / 16) == mpf(1) / 15 and (mpf(1) / 4) / (1 - mpf(1) / 4) == mpf(1) / 3)
vmax = mpf("0.99") + mpf(1) / 15
check("Step 2: window length n_k/sqrt(Var Xi_k) >= 1/sqrt(0.99 + 1/15) >= 0.97281", 1 / sqrt(vmax) >= mpf("0.97281"),
      1 / sqrt(vmax))
far = (mpf("0.99") + mpf(1) / 3 + mpf("0.5")) / sqrt(mpf("0.99"))
check("Step 2: farthest standardised point (0.99 + 1/3 + 0.5)/sqrt(0.99) <= 1.8326", far <= mpf("1.8326"), far)
check("Step 2: phi(1.8326) >= 0.074411", phi(mpf("1.8326")) >= mpf("0.074411"), phi(mpf("1.8326")))
check("Step 2: 0.97281 * phi(1.8326) >= 0.072387", mpf("0.97281") * phi(mpf("1.8326")) >= mpf("0.072387"),
      mpf("0.97281") * phi(mpf("1.8326")))
check("Step 2: [correction] 0.97281 * phi(1.8326) < 0.072388 (the value 0.072388 of the first write-up is rounded up)",
      mpf("0.97281") * phi(mpf("1.8326")) < mpf("0.072388"))
check("Step 2 (Berry-Esseen): sqrt(0.99)*2000 >= 1989.9 and 2 C0/1989.9 <= 0.000802",
      sqrt(mpf("0.99")) * 2000 >= mpf("1989.9") and 2 * C0 / mpf("1989.9") <= mpf("0.000802"))
check("Step 2: 0.072387 - 0.000802 >= 0.07158", mpf("0.072387") - mpf("0.000802") >= mpf("0.07158"))
check("Step 2: 0.75 * 0.07158 >= 0.0536 > rho = 0.05", mpf("0.75") * mpf("0.07158") >= mpf("0.0536") > rho)
check("Step 4: gamma rho^2 / 8 = 9.375e-8", gamma * rho ** 2 / 8 == mpf("9.375e-8"))
check("Step 4: 9.375e-8 / (7 ln 2) >= 1.93e-8", mpf("9.375e-8") / (7 * log(2)) >= mpf("1.93e-8"),
      mpf("9.375e-8") / (7 * log(2)))
check("Step 4: log2 K < 245 => 1.93e-8 ln K < 3.3e-6 <= 1e-5", mpf("1.93e-8") * 245 * log(2) < mpf("3.3e-6"),
      mpf("1.93e-8") * 245 * log(2))
check("Step 4: m >= 35 when log2 K >= 245 ((245 - 35)/6 = 35)", (245 - 35) // 6 == 35)
check("Step 4: gamma*rho/2 = 7.5e-6, gamma*rho/4 = 3.75e-6", gamma * rho / 2 == mpf("7.5e-6"))

# Information: exact P(E_k) at the real parameters.
# Xi_k = sum over phases k' >= k of s_k' (n'_k' - 2 Bin(n'_k', 1/2)), with n'_k = 0.99 n_k and n'_k' = n_k' (k' > k);
# E_k = {|d_k + Xi_k| <= 0.5 n_k}, d_k = 0.99 n_k + sum_{k'>k} n_k'.
for m in [1, 2]:
    s = [1000 * 2 ** (2 * m - k) for k in range(1, m + 1)]
    n = [x * x for x in s]
    for k in range(m):
        npr = [int(round(0.99 * n[k]))] + n[k + 1:]
        ss = s[k:]
        d = npr[0] + sum(n[k + 1:])
        if len(ss) == 1:
            # |d + s(n' - 2B)| <= n_k/2  <=>  B in [(d + s n' - n_k/2)/(2s), (d + s n' + n_k/2)/(2s)]
            lo = (d + ss[0] * npr[0] - n[k] / 2) / (2 * ss[0])
            hi = (d + ss[0] * npr[0] + n[k] / 2) / (2 * ss[0])
            p = binom.cdf(np.floor(hi), npr[0], 0.5) - binom.cdf(np.ceil(lo) - 1, npr[0], 0.5)
        else:
            # condition on the phase-(k+1) binomial B2 (only two phases occur for m = 2)
            n2, s2 = npr[1], ss[1]
            sd2 = np.sqrt(n2) / 2
            v = np.arange(max(0, int(n2 / 2 - 12 * sd2)), min(n2, int(n2 / 2 + 12 * sd2)) + 1)
            pv = binom.pmf(v, n2, 0.5)
            shift = d + s2 * (n2 - 2 * v)
            lo = (shift + ss[0] * npr[0] - n[k] / 2) / (2 * ss[0])
            hi = (shift + ss[0] * npr[0] + n[k] / 2) / (2 * ss[0])
            p = float(np.sum(pv * (binom.cdf(np.floor(hi), npr[0], 0.5) - binom.cdf(np.ceil(lo) - 1, npr[0], 0.5))))
        print(f"info: m={m} k={k + 1}: exact P(E_k) = {p:.5f} (bound used: 0.07158)")
print("ALL OK" if ok else "SOME CHECK FAILED")
