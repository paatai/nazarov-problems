"""Hostile check of constructor_A Sec. 1 (A1) and the Davis-constant values used in Sec. 3.
Independent of code_A/s_alpha.py: zeros located by sign scanning of the power series (not hyp1f1 + bracket guess)."""
import mpmath as mp
mp.mp.dps = 50

def N(alpha, x):
    a = mp.mpf(alpha) / 2
    s, term, m = mp.mpf(1), mp.mpf(1), 0
    while True:                       # term_m = c_m(a) (-2x^2)^m/(2m)!, c_m = a(a-1)...(a-m+1)
        m += 1
        term = term * (a - m + 1) * (-2 * x**2) / ((2*m - 1) * (2*m))
        s += term
        if abs(term) < mp.mpf(10)**(-60) and m > 10:
            return s

def zeros(alpha, xmax=3, steps=3000):
    out, prev = [], N(alpha, mp.mpf(0))
    for i in range(1, steps + 1):
        x = mp.mpf(xmax) * i / steps
        v = N(alpha, x)
        if prev * v <= 0:
            out.append(mp.findroot(lambda t: N(alpha, t), (mp.mpf(xmax)*(i-1)/steps, x), solver='illinois'))
        prev = v
    return out

def s(alpha):
    return zeros(alpha, xmax=2, steps=400)[0]

F1 = mp.e**mp.mpf('0.5') * mp.quad(lambda t: mp.e**(-t**2/2), [0, 1])
F1b = mp.sqrt(mp.e*mp.pi/2) * mp.erf(1/mp.sqrt(2))
T1 = mp.nsum(lambda m: 1/(m*(m-1)*mp.fac2(2*m-1)), [2, mp.inf])
print('F(1) quad      =', F1)
print('F(1) erf form  =', F1b)
print('T(1) series    =', T1, '  3-2F(1) =', 3 - 2*F1, ' diff', T1 - (3 - 2*F1))
dN = mp.diff(lambda a: N(a, mp.mpf(1)), 2)
print('d/dalpha N_alpha(1) at 2 (numerical diff) =', dN, '  1-F(1) =', 1 - F1)
print('d/dx N_2(1) =', mp.diff(lambda x: N(2, x), 1))
sigma = (F1 - 1) / 2
print('sigma = (F(1)-1)/2 =', sigma)
for h in ['1e-6', '1e-8']:
    h = mp.mpf(h)
    sp, sm = s(2 + h), s(2 - h)
    print(f'h={mp.nstr(h,2)}: (s(2+h)-1)/h = {mp.nstr((sp-1)/h, 15)}, (1-s(2-h))/h = {mp.nstr((1-sm)/h, 15)}  (both should be -sigma)')
print('\nzeros of N_alpha on (0,3) at alpha = p\' (sanity: smallest one is s_{p\'}):')
for p in ['1.1', '1.5', '1.9', '1.99']:
    p = mp.mpf(p); a = p/(p-1)
    print(f'  p={mp.nstr(p,4)} alpha={mp.nstr(a,8)}: zeros {[mp.nstr(z,10) for z in zeros(a)]}')
print('\nexpansion of s_{p\'} and 1/s_p:  (1-s_{p\'})/delta and (1-1/s_p)/delta  -> sigma')
for d in ['0.1', '0.01', '0.001', '0.0001']:
    d = mp.mpf(d); p = 2 - d
    a = p/(p-1)
    spp = s(a); sp = s(p)
    print(f'  delta={mp.nstr(d,3)}: s_p\'={mp.nstr(spp,12)}, 1/s_p={mp.nstr(1/sp,12)}, (1-s_p\')/d={mp.nstr((1-spp)/d,10)}, (1-1/s_p)/d={mp.nstr((1-1/sp)/d,10)}, (1/s_p - s_p\')/d^2={mp.nstr((1/sp-spp)/d**2,8)}')
print('\nDavis constants s_p (only positive zero of N_p for 0<p<2) and values quoted in constructor_A Sec. 3:')
for p in ['1', '1.1', '1.3', '1.5', '1.7', '1.9', '1.99']:
    p = mp.mpf(p)
    zs = zeros(p, xmax=4, steps=800)
    print(f'  p={mp.nstr(p,4)}: zeros of N_p on (0,4): {[mp.nstr(z,10) for z in zs]}, 1/s_p = {mp.nstr(1/zs[0],8)}', end='')
    if p > 1:
        print(f', s_p\' = {mp.nstr(s(p/(p-1)),8)}, s_p\'*s_p = {mp.nstr(s(p/(p-1))*zs[0],8)}')
    else:
        print()
