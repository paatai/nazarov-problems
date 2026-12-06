"""High-precision data of the extremal configuration (wide-limit pentagon)."""
import mpmath as mp
mp.mp.dps = 50
p6 = lambda t: t**6 + 2*t**5 + 8*t**4 + 6*t**3 + 7*t**2 + 16*t - 4
t = mp.findroot(p6, mp.mpf('0.2228'))
s = t**5/36 - t**4/12 + 5*t**3/36 - 19*t**2/36 + 4*t/3 + mp.mpf(7)/9
m = s*(1-t); a = 1-m
A = 1 - s*(1-t)**2/2
Ma = -mp.mpf(1)/2 + s*(1-t)**2*(2+t)/6
ca = Ma/A
cp = -(A + s*t**2)/(2*(1+s*t))
P = 2 + 2*s*t
for name, v in [('t*', t), ('s*', s), ('m* = s*(1-t*)', m), ('a* = W(-1) = 1-m*', a), ('A*/ell', A), ('P*/ell', P),
                ('c_a*', ca), ('c_p*', cp), ('kappa = c_p*-c_a*', cp-ca)]:
    print('%-22s %s' % (name, mp.nstr(v, 40)))
print('(2-sqrt3)/3 =', mp.nstr((2-mp.sqrt(3))/3, 30), ' 1/12 =', mp.nstr(mp.mpf(1)/12, 30))
