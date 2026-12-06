"""Comparison of the constant in Corollary 1.2(b) with the constant of [INV17, Thm 1.1].

Corollary 1.2(b) (f >= 0):  H_k'(R_k)^{p-1} (E f^p - (E f)^p) <= E |grad f|^p,  k = 1/(p-1).
[INV17, Theorem 1.1] (real f): s_{p'}^p (E|f|^p - |E f|^p) <= E |grad f|^p,  where s_q is the
smallest positive zero of 1F1(-q/2; 1/2; x^2/2) and p' = p/(p-1).
For f >= 0 both apply; the table lists both constants and their ratio.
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


print("%6s %16s %16s %10s" % ('p', 'H_k\'(R_k)^(p-1)', "s_{p'}^p", 'ratio'))
for p in ['1.05', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.7', '1.8', '1.9', '1.97']:
    pp = mp.mpf(p)
    m = Mp(pp)
    ours = 1 / m.kappa
    q = pp / (pp - 1)
    theirs = mp.power(s_q(q), pp)
    print("%6s %16s %16s %10s" % (p, mp.nstr(ours, 10), mp.nstr(theirs, 10), mp.nstr(ours / theirs, 6)))
