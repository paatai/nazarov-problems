"""Paper audit 2: numerics for Proposition D, the ceiling remark and s_p s_{p'} <= 1 (evidence, 40 digits).

* sigma = (e^{1/2} int_0^1 e^{-t^2/2} dt - 1)/2 via erf, and the identity int_0^1 e^{-x^2/2}(1-x^2)^2 = 2 I_0 - 2 e^{-1/2};
* s'(2) = M(1)/2 with M = d/dalpha N_alpha at alpha = 2, by numerical differentiation of 1F1 in its parameter;
* s_p s_{p'} on a grid of p in (1,2) (must be <= 1), the quoted values at p = 1.1, 1.5, 1.9,
  and (1/s_p - s_{p'})/delta^2 -> 0.1188...;
* sqrt(2/p') = 1 - delta/4 + O(delta^2).
"""
import mpmath as mp

mp.mp.dps = 40


def N(alpha, x):
    return mp.hyp1f1(-mp.mpf(alpha) / 2, mp.mpf(1) / 2, mp.mpf(x) ** 2 / 2)


def s(alpha):
    alpha = mp.mpf(alpha)
    x0 = mp.sqrt(2 / alpha) if alpha >= 2 else mp.mpf(1)
    x, h = mp.mpf(0), mp.mpf('0.001')
    while N(alpha, x + h) > 0:
        x += h
    return mp.findroot(lambda t: N(alpha, t), (x, x + h), solver='anderson')


if __name__ == '__main__':
    I0 = mp.sqrt(mp.pi / 2) * mp.erf(1 / mp.sqrt(2))
    sigma = (mp.e ** mp.mpf('0.5') * I0 - 1) / 2
    print('e^{1/2} I_0 =', mp.nstr(mp.e ** mp.mpf('0.5') * I0, 25), ' (paper: 1.41068613464244799769...)')
    print('sigma       =', mp.nstr(sigma, 25), ' (paper: 0.2053430673212239988..., 0.20534306732122399884...)')
    lhs = mp.quad(lambda x: mp.e ** (-x ** 2 / 2) * (1 - x ** 2) ** 2, [0, 1])
    print('int_0^1 e^{-x^2/2}(1-x^2)^2 - (2 I_0 - 2 e^{-1/2}) =', mp.nstr(lhs - (2 * I0 - 2 * mp.e ** mp.mpf('-0.5')), 5))
    M1 = mp.diff(lambda a: N(a, 1), 2)
    print('M(1) = d/dalpha N_alpha(1)|_2 =', mp.nstr(M1, 25), ';  -(e^{1/2} I_0 - 1) =', mp.nstr(-(mp.e ** mp.mpf('0.5') * I0 - 1), 25))
    print("s'(2) = M(1)/2 =", mp.nstr(M1 / 2, 20), ';  central difference of s:',
          mp.nstr((s(2 + mp.mpf('1e-12')) - s(2 - mp.mpf('1e-12'))) / mp.mpf('2e-12'), 15))
    worst = None
    for i in range(1, 200):
        p = 1 + mp.mpf(i) / 200
        pr = p / (p - 1)
        v = s(p) * s(pr)
        if worst is None or v > worst[0]:
            worst = (v, p)
        assert v < 1, (p, v)
    print('max over p = 1.005, ..., 1.995 of s_p s_{p\'} =', mp.nstr(worst[0], 12), 'at p =', mp.nstr(worst[1], 6),
          ' (all < 1)')
    for p in ['1.1', '1.5', '1.9']:
        p = mp.mpf(p)
        print(f"   p={mp.nstr(p, 3)}: s_p = {mp.nstr(s(p), 12)}, s_p' = {mp.nstr(s(p / (p - 1)), 12)}, "
              f"s_p s_p' = {mp.nstr(s(p) * s(p / (p - 1)), 8)}")
    for d in ['1e-2', '1e-3', '1e-4', '1e-5']:
        d = mp.mpf(d)
        p = 2 - d
        sp, spp = s(p), s(p / (p - 1))
        print(f"   delta={mp.nstr(d, 2)}: (1/s_p - s_p')/delta^2 = {mp.nstr((1 / sp - spp) / d ** 2, 10)}, "
              f"(1-s_p')/delta = {mp.nstr((1 - spp) / d, 10)}, (1-sqrt(2/p'))/delta = {mp.nstr((1 - mp.sqrt(2 * (p - 1) / p)) / d, 10)}")
