"""Evidence for the auditor's uniform variant (Lemma 1.2' / Theorem S'), not part of the audited proof.

Lemma 1.2': c in (0,1), any delta > 0, k <= e^-2, Lam = log(1/k), sigma = min{(1-c) delta / Lam, 1/2},
kappa' = 4^-c e^-2 / 2.  If |I| <= kappa' k^c sigma^(2(1-c)) then u <= -c delta on I.
(Proof: Lemma 1.1 with R = sigma^2, M = 2 sigma.)
Theorem S': |F| >= (kappa'/16) |E|^c min{(1-c) delta / log(1/|E|), 1/2}^(2(1-c)) for all delta > 0, 0 < |E| <= e^-2.
Checks: (A) parameter algebra in log space for random (c, delta, Lam), delta in [1e-6, 1e6];
        (B) Lemma 1.2' and Theorem S' on the endpoint family for delta in {1e-2, 0.1, 1, 10, 100};
        (C) |F| / (|E|^c (delta/Lam)^(2(1-c))) along the family (claimed limit (2/e)^(2(1-c)) as m -> 0, delta fixed).
"""
import random
import mpmath as mp
from h3_anydelta import x_level, u_of_x

mp.mp.dps = 50
random.seed(5)
worst, bad = -mp.inf, 0
for _ in range(30000):
    c = mp.mpf(random.uniform(0.0005, 0.9995))
    delta = mp.mpf(10) ** random.uniform(-6, 6)
    Lam = mp.mpf(2) + mp.mpf(10) ** random.uniform(-6, 5)
    logk = -Lam
    sig = min((1 - c) * delta / Lam, mp.mpf(1) / 2)
    R = sig ** 2
    M = 2 * sig
    logl = -c * mp.log(4) - 2 - mp.log(2) + c * logk + 2 * (1 - c) * mp.log(sig)
    l = mp.e ** logl
    if logl < logk:  # l < k: the hypothesis is vacuous (K cannot sit in I)
        continue
    nonvac = globals().get("nonvac", 0) + 1
    if not l <= R / 2:
        bad += 1
    theta = (mp.log(R - l) - logl) / (mp.log(4 * (R - l)) - logk)
    worst = max(worst, (M - (M + delta) * theta) / delta + c)
print(f"(A) 30000 samples, {nonvac} non-vacuous (l >= k): violations of l <= R/2: {bad}; max[(M-(M+delta)theta)/delta + c] = {mp.nstr(worst, 8)} (<= 0 required)")

print("(B),(C) endpoint family")
print(" delta     c     m        log|E|      Lemma1.2': u(l)+c*delta   S' slack |F|/bound   |F|/(|E|^c (delta/Lam)^(2(1-c)))  (2/e)^(2(1-c))")
for delta in [mp.mpf('0.01'), mp.mpf('0.1'), mp.mpf(1), mp.mpf(10), mp.mpf(100)]:
    for c in [mp.mpf('0.25'), mp.mpf('0.75')]:
        for m in [mp.mpf('0.3'), mp.mpf('0.03'), mp.mpf('0.003'), mp.mpf('0.0003')]:
            lE = x_level(delta, m)
            if lE > -2:
                continue
            Lam = -lE
            k = mp.e ** lE
            sig = min((1 - c) * delta / Lam, mp.mpf(1) / 2)
            kp = mp.mpf(4) ** (-c) * mp.e ** -2 / 2
            l = kp * k ** c * sig ** (2 * (1 - c))
            ul = u_of_x(l, m) if l > k else mp.nan
            lF = x_level(c * delta, m)
            bound = kp / 16 * k ** c * sig ** (2 * (1 - c))
            r3 = mp.e ** (lF - c * lE) / (delta / Lam) ** (2 * (1 - c))
            print(f" {float(delta):<8} {float(c):<5} {float(m):<8} {mp.nstr(lE, 8):>12}   {mp.nstr(ul + c * delta, 5):>12}            {mp.nstr(mp.e ** lF / bound, 6):>10}          {mp.nstr(r3, 6):>10}            {mp.nstr((2 / mp.e) ** (2 * (1 - c)), 6)}")
