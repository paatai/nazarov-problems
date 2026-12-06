"""Constants of Corollary 1.2(b) and comparison with the constant of [INV17, Thm 1.1].

Corollary 1.2(b) (f >= 0):  H_k'(R_k)^{p-1} (E f^p - (E f)^p) <= E |grad f|^p,  k = 1/(p-1),
and H_k'(R_k)^{p-1} = 1/kappa_p.
[INV17, Theorem 1.1] (real f): s_{p'}^p (E|f|^p - |E f|^p) <= E |grad f|^p,  where s_q is the
smallest positive zero of 1F1(-q/2; 1/2; x^2/2) and p' = p/(p-1).
For f >= 0 both apply.

Part 1: R_k, kappa_p, both constants and their ratio (Table 1).
Part 2: the ratio on the grid p = 1.01, 1.02, ..., 1.99, 1.995, 1.999.
Part 3: indicator functions (Remark 5.3(a)).  For |A| = mu 2^n, |grad 1_A|^2 = w_A/4 and
  |grad(2 1_A - 1)|^2 = w_A, so for 0 < mu <= 1/2
    Corollary 1.2(b) with f = 1_A:         2^{-n} sum_x w_A^{p/2} >= ours(mu) = 2^p H_k'(R_k)^{p-1} (mu - mu^p),
    [INV17, Thm 1.1] with f = 2 1_A - 1:   2^{-n} sum_x w_A^{p/2} >= inv(mu)  = s_{p'}^p (1 - (1 - 2 mu)^p).
  Printed: ours(1/2), inv(1/2), the points mu in (0, 1/2) where ours - inv changes sign,
  and the ratio of the slopes at mu = 0+, 2^p H_k'(R_k)^{p-1} / (2 p s_{p'}^p).
"""
import mpmath as mp
from bc_lib import Mp

mp.mp.dps = 30


def s_q(q):
    N = lambda x: mp.hyp1f1(-q / 2, mp.mpf(1) / 2, x * x / 2)
    x, step = mp.mpf('0.001'), mp.mpf('0.001')
    while N(x + step) > 0:
        x += step
    return mp.findroot(N, (x, x + step), solver='bisect')


def constants(pp):
    m = Mp(pp)
    return m, 1 / m.kappa, mp.power(s_q(pp / (pp - 1)), pp)


print("Part 1: Table 1")
print("%6s %8s %14s %14s %16s %14s %9s" % ('p', 'k', 'R_k', 'kappa_p', "H_k'(R_k)^(p-1)",
                                         "s_{p'}^p", 'ratio'))
table = []
for p in ['1.05', '1.1', '1.2', '1.25', '1.3', '4/3', '1.4', '1.5', '1.6', '1.7', '1.75', '1.8', '1.9',
          '1.97']:
    pp = mp.mpf(4) / 3 if p == '4/3' else mp.mpf(p)
    m, ours, theirs = constants(pp)
    table.append((p, pp, ours, theirs))
    print("%6s %8s %14s %14s %16s %14s %9s" % (p, mp.nstr(m.k, 6), mp.nstr(m.R, 10), mp.nstr(m.kappa, 10),
                                             mp.nstr(ours, 10), mp.nstr(theirs, 10),
                                             mp.nstr(ours / theirs, 5)))

print()
print("Part 2: ratio H_k'(R_k)^(p-1) / s_{p'}^p on the grid p = 1.01, 1.02, ..., 1.99, 1.995, 1.999")
grid = [mp.mpf(j) / 100 for j in range(101, 200)] + [mp.mpf('1.995'), mp.mpf('1.999')]
ratios, consts = [], []
for pp in grid:
    m, ours, theirs = constants(pp)
    ratios.append(ours / theirs)
    consts.append((ours, theirs))
for pp, r in zip(grid, ratios):
    if mp.nstr(pp, 4) in ('1.01', '1.05', '1.5', '1.9', '1.97', '1.99', '1.995', '1.999'):
        print("  p = %-6s ratio = %s" % (mp.nstr(pp, 4), mp.nstr(r, 6)))
print("  ratio > 1 at every grid point:", all(r > 1 for r in ratios))
print("  ratio strictly decreasing along the grid:", all(a > b for a, b in zip(ratios, ratios[1:])))
print("  at p = 1.999: H_k'(R_k)^(p-1) = %s, s_{p'}^p = %s" % (mp.nstr(consts[-1][0], 8),
                                                           mp.nstr(consts[-1][1], 8)))


def ours_set(pp, c_ours, mu):
    return mp.power(2, pp) * c_ours * (mu - mp.power(mu, pp))


def inv_set(pp, c_inv, mu):
    return c_inv * (1 - mp.power(1 - 2 * mu, pp))


def sign_changes(pp, c_ours, c_inv):
    d = lambda mu: ours_set(pp, c_ours, mu) - inv_set(pp, c_inv, mu)
    mus = [mp.mpf(10) ** (-e) for e in range(12, 0, -1)] + [mp.mpf(j) / 1000 for j in range(100, 500)]
    out = []
    for a, b in zip(mus, mus[1:]):
        if d(a) * d(b) < 0:
            out.append(mp.findroot(d, (a, b), solver='bisect'))
    return out


print()
print("Part 3: indicator functions, 0 < mu <= 1/2 (bounds for 2^{-n} sum_x w_A(x)^{p/2})")
print("%6s %16s %16s %22s %14s" % ('p', 'ours(1/2)', 'inv(1/2)', 'sign changes of ours-inv',
                                   'slope ratio'))
half = mp.mpf(1) / 2
for p, pp, c_ours, c_inv in table:
    sc = sign_changes(pp, c_ours, c_inv)
    slope = mp.power(2, pp) * c_ours / (2 * pp * c_inv)
    print("%6s %16s %16s %22s %14s" % (p, mp.nstr(ours_set(pp, c_ours, half), 10),
                                       mp.nstr(inv_set(pp, c_inv, half), 10),
                                       ', '.join(mp.nstr(x, 5) for x in sc), mp.nstr(slope, 6)))
ok_half = all(ours_set(pp, a, half) < inv_set(pp, b, half) for pp, (a, b) in zip(grid, consts))
ok_slope = all(mp.power(2, pp) * a / (2 * pp * b) > 1 for pp, (a, b) in zip(grid, consts))
print("  on the grid of Part 2: inv(1/2) > ours(1/2) everywhere:", ok_half)
print("  on the grid of Part 2: slope ratio > 1 everywhere (ours better for small mu):", ok_slope)
print("  p = 3/2: ours(1/2) = 2 - sqrt(2) =", mp.nstr(2 - mp.sqrt(2), 10))
