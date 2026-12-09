"""s_alpha = smallest positive zero of N_alpha = 1F1(-alpha/2; 1/2; x^2/2); expansion of s_{p'} near p = 2."""
import mpmath as mp
mp.mp.dps = 40

def N(alpha, x):
    return mp.hyp1f1(-alpha/2, mp.mpf(1)/2, x**2/2)

def s(alpha):
    # s_alpha in (0,1] for alpha >= 2 (INV18 Lemma A.1); bracket with the lower bound sqrt(2/alpha)
    lo = mp.sqrt(2/alpha) * (1 - mp.mpf('1e-30'))
    return mp.findroot(lambda x: N(alpha, x), (lo, mp.mpf(1)), solver='anderson')

def s_of_p(p):
    return s(p/(p-1))

if __name__ == '__main__':
    # derivative of N_alpha(1) in alpha at alpha = 2 via the series
    S = mp.nsum(lambda m: 1/(m*(m-1)*mp.fac2(2*m-1)), [2, mp.inf])
    dN = -mp.mpf(1)/2 + S/2          # d/dalpha N_alpha(1) at alpha=2
    ds = -dN/(-2)                     # s' = -dN/N_2'(1), N_2'(1) = -2
    print('sum_{m>=2} 1/(m(m-1)(2m-1)!!) =', S)
    print('dN_alpha(1)/dalpha at 2 =', dN, ' numeric:', mp.diff(lambda a: N(a, 1), 2))
    print('ds_alpha/dalpha at 2 =', ds, ' numeric:', mp.diff(s, 2))
    print('identify S:', mp.identify(S, ['e', 'sqrt(e*pi/2)*erf(1/sqrt(2))', 'sqrt(pi/2)*erf(1/sqrt(2))', 'sqrt(e)']))
    for p in ['1.1', '1.3', '1.5', '1.7', '1.9', '1.95', '1.99', '1.999']:
        p = mp.mpf(p); d = 2 - p
        sp = s_of_p(p)
        print(f'p={float(p):6.3f} s_p\'={mp.nstr(sp,12):>16} (1-s)/delta={mp.nstr((1-sp)/d,10):>14} sqrt(2/p\')={mp.nstr(mp.sqrt(2*(p-1)/p),10)} s^p={mp.nstr(sp**p,10)}  0.5(2/pi)^p={mp.nstr(0.5*(2/mp.pi)**p,10)}')
