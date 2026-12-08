"""Explicit margins of every inequality used in the reconstruction of Lemma T(a) (band), in log10.
Worst cases: E(p) in [2^-n/4, 1], pi_0 in [7/8, 9/8] eps E(p), gamma <= 2.1 eps n E(p) (local bound),
sigma >= n beta_*.  A positive margin means the inequality holds."""
import sys
from math import log10, sqrt, pi, log

for n in [int(a) for a in sys.argv[1:]] or [1008, 2016, 6188, 28000]:
    m = n // 2
    om = sqrt(n + 0.5)
    eps = n ** -6.0
    lt = -n * log10(2) - 10 * log10(n)           # log10 t
    bs = pi ** -0.5 * (pi / 2 * (n * n - 1)) ** (1 / 3)
    rb = bs / (40 * sqrt(2) * n * n * om)
    b2 = (1 - 1 / (2 * pi)) / pi * bs * rb
    pi1 = eps * (1 + 10 ** (lt - log10(eps)) * om)  # eps + t omega
    sig = n * bs
    rows = [
        ("tube graph: beta_* n r_b/(2pi) > n pi_1", log10(bs * n * rb / (2 * pi)) - log10(n * pi1)),
        ("parallel long side: 0.495 beta_* r_b n r_b/pi > pi_1", log10(0.495 * bs * rb * n * rb / pi) - log10(pi1)),
        ("meridian tube: m beta_2/2 > n pi_1", log10(m * b2 / 2) - log10(n * pi1)),
        ("off tubes: beta_2 n r_b/pi > pi_1", log10(b2 * n * rb / pi) - log10(pi1)),
        ("(D2) rho = 5 n^2 pi_1 <= sigma/20", log10(sig / 20) - log10(5 * n * n * pi1)),
        ("(D3) gamma <= 2.1 n^-5 <= sigma r_b/20", log10(sig * rb / 20) - log10(2.1 * n ** -5.0)),
        ("(D4) 8 gamma^2/sigma <= pi_0 (ratio 40.3 eps n/beta_*)", -log10(40.3 * eps * n / bs)),
        ("(D5) pi_0 <= (9/8) eps <= sigma r_b^2/20", log10(sig * rb * rb / 20) - log10(9 / 8 * eps)),
        ("(S1) t omega <= eps 2^-n/32", (-n * log10(2) + log10(eps / 32)) - (lt + log10(om))),
        ("slope bound in T_par: 2 m pi_1/(beta_* (n r_b/pi)^2) < 1/2 (log10 of 1/2 over it)",
         log10(0.5) - log10(2 * m * pi1 / (bs * (n * rb / pi) ** 2))),
    ]
    print(f"n={n}: beta_*={bs:.4f} r_b={rb:.4e} beta_2={b2:.4e} pi_1={pi1:.4e} sigma>={sig:.4e}")
    for name, mg in rows:
        print(f"   {name:75s} log10 margin = {mg:7.2f}")
