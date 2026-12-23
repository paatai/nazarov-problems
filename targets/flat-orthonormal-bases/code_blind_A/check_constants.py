"""All numerical inequalities between explicit constants that are used in the proofs."""
from math import log, exp, sqrt, e, pi, atan

checks = {
    # Lemma L2
    "2 log 28 > 6": 2 * log(28) > 6,
    "-log(1-p) <= (28/27) p for p <= 1/28 and (28/27)/28 <= 1/20": (28 / 27) / 28 <= 1 / 20,
    "2^{1/2} e^{-1} <= e^{-1/2}": sqrt(2) * exp(-1) <= exp(-0.5),
    "3/8 + 1/20 - log 2 <= -1/4": 3 / 8 + 1 / 20 - log(2) <= -1 / 4,
    "6*(28/27)/28 <= 2/9": 6 * (28 / 27) / 28 <= 2 / 9 + 1e-15,
    "1 + (1/6)(2/9) <= 2": 1 + (1 / 6) * (2 / 9) <= 2,
    # Lemma L3, n >= 20
    "1/2 - sqrt(3*2e^{-5}) >= 1/4": 0.5 - sqrt(3 * 2 * exp(-5)) >= 0.25,
    "16*3/(1-2e^{-5}) <= 96": 16 * 3 / (1 - 2 * exp(-5)) <= 96,
    # Lemma L4
    "48*(1/3072)*2 <= 1/32": 48 * (1 / 3072) * 2 <= 1 / 32,
    "e^{1/192} < 2": exp(1 / 192) < 2,
    "1/96 - 3072/(3072*192) = 1/192": abs(1 / 96 - 1 / 192 - 1 / 192) < 1e-15,
    # end of the proof of Theorem 1
    "epsilon = 1/(192 log 2) < 1": 1 / (192 * log(2)) < 1,
    "3072*192*log 2 > 40": 3072 * 192 * log(2) > 40,
    # Theorem 2 (Lemma L1)
    "sqrt 8 + 2(sqrt 2 + 1) < 8": sqrt(8) + 2 * (sqrt(2) + 1) < 8,
    # Lemma L6 (K >= 1, N >= 1)
    "log 12 + log 6 + log 4 <= 6": log(12) + log(6) + log(4) <= 6,
    # Lemma L7
    "6*8/pi <= 16": 6 * 8 / pi <= 16,
    # K-dependence remark
    "2e <= 6": 2 * e <= 6,
}
bad = [k for k, v in checks.items() if not v]
for k, v in checks.items():
    print("ok " if v else "BAD", k)
print("B_K/K = 512 e^2/pi =", round(512 * e ** 2 / pi, 1))
assert not bad
