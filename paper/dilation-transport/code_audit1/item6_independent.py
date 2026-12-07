"""Auditor-1 independent recomputation of the numbers of Remark 7.1 (single core).

Independent of code/p7_check.py: y0 by mpmath.findroot, B' summed to Z = 60 with the rigorous
tail bound 0 <= omitted <= e^{-Z} (the omitted part is a subset of (Z - tau, inf)).
Condition (7.1): the margin delta*h - N is 0 at y0 and at every c_j (by construction), increases on
each empty part (c_{j-1}, c_j - r_j] (N constant, h increasing) and decreases to 0 on each block
(c_j - r_j, c_j] (margin = (c_j - y) - delta*(h(c_j) - h(y))). So (7.1) holds, with equality exactly
at y0 and the c_j; 'worst_gapend' records the margin at the junctions c_j - r_j (the largest value on
each period) only as a sanity check.
"""
import mpmath as mp

mp.mp.dps = 40


def numbers(delta, m=None, tau=None, Z=60):
    delta = mp.mpf(delta)
    eps = (1 - 2 / mp.e) * min(1 - delta, 3 * delta / (8 * mp.e))
    if m is None:
        m = min(mp.mpf(1) / 2, eps / (8 * delta * (1 - delta)))
    if tau is None:
        tau = eps / (2 * (delta + eps))
    m, tau = mp.mpf(m), mp.mpf(tau)
    h = lambda y: y + mp.log(1 + (1 - m) * mp.exp(-y))
    y0 = mp.findroot(lambda y: delta * h(y) - y, 0.5)
    total = 1 - mp.exp(-y0)
    worst_gapend = mp.inf
    Nc = y0
    j = 1
    while True:
        cj, cjm = y0 + j * tau, y0 + (j - 1) * tau
        if cj > Z:
            break
        rj = delta * (h(cj) - h(cjm))
        total += mp.exp(-(cj - rj)) - mp.exp(-cj)
        # margin at the right end of the empty part (c_{j-1}, c_j - r_j]: delta*h(c_j - r_j) - N(c_{j-1})
        worst_gapend = min(worst_gapend, delta * h(cj - rj) - Nc)
        Nc += rj
        j += 1
    muB_lo = m * total
    muB_hi = m * (total + mp.exp(-Z))
    deficit = 1 - (1 - m) ** delta
    return dict(eps=eps, m=m, tau=tau, y0=y0, muCd=(1 - m) ** delta, muA_hi=1 - muB_lo, muA_lo=1 - muB_hi,
                gap_lo=muB_lo - deficit, proof=m * mp.exp(-tau) * (delta + eps) - deficit,
                worst_gapend=worst_gapend, n=j - 1)


for args in [(0.5,), (0.5, 0.3, 0.002), (0.2,), (0.8,)]:
    r = numbers(*args)
    print(args, {k: mp.nstr(v, 8) if not isinstance(v, int) else v for k, v in r.items()})
print("eps_{1/2} closed form 3/(16e)(1-2/e) =", mp.nstr(3 / (16 * mp.e) * (1 - 2 / mp.e), 10))
