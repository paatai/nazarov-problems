# Curated by Paata Ivanisvili
"""
Exact checks (python-flint rationals) of the auxiliary statements of PROOF_n3_n4.md, Part 1 (n = 3).
 USED IN THE PROOF (the program stops with an error if one of them fails):
 (1) marginal comparison (F6): H/L <= sqrt(I2(k)/J2(k)) < 13/10 for all k in [0,1]
 (2) the local estimate of Section 1.5 with L = .997, H = 1.02, K_0 = 2.443
 (3) L >= .997 in the normalization c = 1 gives .997 <= rho' <= 1.02 (F7)
 INFORMATION ONLY, not used in the proof: rows 1-3 of the table in Proposition "small3" of arXiv:2612.41854 (source lines 600-609), the functions l(k), H0(k)
 at the points used there, the bound 1.285 for k in [.381966,.44924], the numerical maximum of the quotient in (1).
Usage: python3 lemmas.py
"""
from flint import fmpq, fmpq_poly, arb, ctx
from math import comb
ctx.prec = 200
q = lambda s: fmpq(*map(int, s.split('/'))) if '/' in s else fmpq(int(round(float(s) * 10 ** 12)), 10 ** 12)
f = lambda z: float(z.p) / float(z.q)
def bern_pos(p, lo, hi, depth=0):
    """p>0 on [lo,hi] by Bernstein coefficients with bisection"""
    n = p.degree(); sh = p(fmpq_poly([lo, hi - lo])); c = [sh[i] for i in range(n + 1)]
    b = [sum((c[l] * fmpq(comb(i, l), comb(n, l)) for l in range(i + 1)), fmpq(0)) for i in range(n + 1)]
    if all(z > 0 for z in b): return True
    if depth > 20: return False
    m = (lo + hi) / 2
    return bern_pos(p, lo, m, depth + 1) and bern_pos(p, m, hi, depth + 1)
k = fmpq_poly([0, 1])
I2 = fmpq(1, 3) - k / 2 + k * k / 5
I0 = 1 - k + k * k / 3
b = (3 * I0 - 1) / 2
assert b == (1 - k) * (2 - k) / 2
J2 = b * b * b / 3 + (1 - b) * (b * b / 3 + b * (1 - b) / 6 + (1 - b) * (1 - b) / 30)
c1 = bern_pos(fmpq(169, 100) * J2 - I2, fmpq(0), fmpq(1)); print('(1) H/L < 1.3 for all k in [0,1]:', c1)
def small3(L, H, K, Vs):
    """the inequality of Section 1.5: returns (choice of K_0 admissible, left side, right side, D^2)"""
    de = H / (L + H); D2 = fmpq(64, 25) * H ** 6 * K * K
    left = 1 / (H * (H + 1)) - fmpq(5, 16) - fmpq(15, 16) * (3 * H / 4) ** 2 * Vs
    right = (1 - L * L) * H * de / 2 * (1 + K * K) * fmpq(16, 25) * D2
    return (1 - de) * K * K > K + de, left, right, D2
L, H = q('0.997'), q('1.02'); kk, le, ri, D2 = small3(L, H, q('2.443'), (1 - L * L) * (H * H - 1)); c2 = bool(kk and le > ri > 0)
print('(2) local estimate: %.6f > %.6f : %s' % (f(le), f(ri), c2))
c3 = 1 / L ** 3 <= H; print('(3) .997^-3 = %.6f <= 1.02 : %s' % (f(1 / L ** 3), c3))
print('information only:')
for Ls, Hs, Ks in (('0.88', '1.19', '2.831'), ('0.992', '1.0165', '2.445'), ('0.9957', '1.0086', '2.431')):
    kk, le, ri, D2 = small3(q(Ls), q(Hs), q(Ks), fmpq(5, 10 ** 7)); e = arb(fmpq(32, 25) * fmpq(22, 7) / 2 * D2 * fmpq(5, 10 ** 7)).sqrt().upper()
    print('   small3 (%s,%s): K_0 ok %s, left %.6f right %.6f, contradiction %s; V<=5e-7 gives [%.6f,%.6f]' % (Ls, Hs, kk, f(le), f(ri), le > ri, float((1 / (1 + e)).lower()), float(((1 + e) / (1 - e)).upper())))
print('   H/L < 1.285 for k in [.381966,.44924]:', bern_pos(q('1.285') ** 2 * J2 - I2, q('0.381966'), q('0.44924')),
      '; numerical maximum of the quotient %.5f at k = %.2f' % max(((float(I2(fmpq(i, 1000))) / float(J2(fmpq(i, 1000)))) ** .5, i / 1000) for i in range(1, 1000)))
print('   (k, l, H0):', '  '.join('(%s, %.6f, %.6f)' % (s, (f(I0(q(s)) / (5 * I2(q(s))))) ** .5, (f(I0(q(s)) / (5 * J2(q(s))))) ** .5) for s in ('0.22', '0.381966', '0.44924', '0.62')))
assert c1 and c2 and c3, 'a statement used in the proof failed'
