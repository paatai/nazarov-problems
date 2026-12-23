# Curated by Paata Ivanisvili
# A second, simpler example for "every pair of ratios incommensurable" (needs no return words, no limit):
#   first system : x/20 + i/5  and  x/21 + 11/20 + j/5   (i,j = 0,1,2),
#   second system: the nine compositions f_i o g_j       (ratio 1/420 = (1/20)(1/21)), equal weights 1/9.
# nu = mu * mu' satisfies  nu >= sum_{i,j,k,l} (p_a p_b / 9) h_{ijkl} nu  with  h(z) = z/420 + f_i g_j(0) + f_k g_l(0).
# Everything is checked with rational arithmetic; the numbers use the interval arithmetic of constants_exact.py.
from fractions import Fraction as F
from collections import Counter
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import constants_exact as ce

f = [(F(1, 20), F(i, 5)) for i in range(3)]
g = [(F(1, 21), F(11, 20) + F(j, 5)) for j in range(3)]
comp = lambda a, b: (a[0] * b[0], a[0] * b[1] + a[1])
sec = [comp(a, b) for a in f for b in g]


def separated(S):
    iv = sorted((t, t + r) for r, t in S)
    return iv[0][0] >= 0 and iv[-1][1] <= 1 and all(iv[k][1] < iv[k + 1][0] for k in range(len(iv) - 1))


print("strong separation (images of [0,1]):", separated(f + g), separated(sec))
# irrationality: 20^m = 420^n or 21^m = 420^n with m+n > 0 is impossible (compare the primes 7 resp. 2)
print("common ratio of the second system:", set(r for r, _ in sec), " 20*21 =", 20 * 21)
cnt = Counter(a[1] + b[1] for a in sec for b in sec)
E = sum(m * m for m in cnt.values())
print("81 maps h, distinct:", len(cnt), " sum of squared multiplicities:", E, "= 19^2:", E == 361)

L = {n: ce.log_rat(n) for n in (3, 9, 20, 21, 420)}
D2 = L[9] / L[420]
# weights 1/6 each
t1 = ce.solve(lambda t: F(3, 36) * (ce.exp(t * L[20]) + ce.exp(t * L[21])) - 1, F(1, 10), 1)
T1 = ce.log(F(36 ** 2 * 81, 361)) / L[420]
print("equal weights    : D(mu) =", t1, " D(mu') =", D2, " sum =", t1 + D2, " bound for D_+ =", T1, " drop certified:", T1.lt(t1 + D2) and (t1 + D2).lt(1))
# natural weights 20^-s, 21^-s: normalized Hausdorff measure
s = ce.solve(lambda t: 1 - 3 * ce.exp(-t * L[20]) - 3 * ce.exp(-t * L[21]), F(1, 10), 1)
T2 = 2 * s + ce.log(F(81, 361)) / L[420]
print("Hausdorff measure: s =", s, " sum =", s + D2, " bound for D_+ =", T2, " drop certified:", T2.lt(s + D2) and (s + D2).lt(1))
