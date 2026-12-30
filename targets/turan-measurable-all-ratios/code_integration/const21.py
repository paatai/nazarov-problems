# Curated by Paata Ivanisvili
# Independent interval check (mpmath.iv) of the constant 21 in Theorem U; rho = 3, tangent point a0 = 3/2, Turan's constant 4e.
from mpmath import iv
iv.dps = 40
rho, a0 = iv.mpf(3), iv.mpf(3)/2
K = 1 + 2*iv.log(2)                                   # log(4e)
art = iv.log((rho+1)/(rho-1))/2                       # artanh(1/rho)
dY = 2/iv.pi*(art + (art - 1/rho)*rho**2)
g0 = K/2 + iv.log(1 + rho + 4*iv.sqrt(rho)/iv.pi)
om = K + iv.log((1+iv.sqrt(rho))**2/(1+rho))
dG = 2*om*rho/(iv.pi*(rho**2-1))
kap = 2*rho/(rho-1)**2
A0 = 1/(rho-1) + dG + kap*g0
A1 = iv.mpf(1)/2 + rho/(iv.pi*(rho-1)) + dY/2 + kap*rho/iv.pi
l0 = iv.log(1+a0)/a0; Q = iv.exp((1+1/a0)*iv.log(1+a0))
c1, c2 = Q*l0, Q*(1-l0)/a0
al1, al2 = 2*c1 + c2*A0, 2*c1*rho/iv.pi + c2*A1
C = iv.sqrt(al1**2 + 4*al2**2)
for n, v in [('A0',A0),('A1',A1),('c1',c1),('c2',c2),('alpha1',al1),('alpha2',al2),('C',C)]:
    print('%-7s in [%s, %s]' % (n, iv.nstr(v.a,10), iv.nstr(v.b,10)))
assert C.b < 21
# the rounded values that are printed in the paper (all rounded up)
r = iv.mpf
b1 = 2*r('2.8131') + r('1.1947')*r('5.75'); b2 = 2*r('2.8131')*3/iv.pi + r('1.1947')*r('2.56')
assert c1.b < r('2.8131').a and c2.b < r('1.1947').a and A0.b < r('5.75').a and A1.b < r('2.56').a
print('with the rounded values:', iv.nstr(iv.sqrt(b1**2+4*b2**2).b, 8), '< 21'); assert iv.sqrt(b1**2+4*b2**2).b < 21
# Goluzin step: 2 log(1/cos(2.19/2)) < pi/2
assert (2*iv.log(1/iv.cos(r('2.19')/2))).b < (iv.pi/2).a; print('sign rule: ok')
