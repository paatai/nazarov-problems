# Curated by Paata Ivanisvili
# Test of Proposition 11.1(a) (measure with one atom, C(nu) not 0) and of the examples of Remark 11.3.
from mpmath import mp, mpf, mpc, quad, sqrt, pi, linspace
mp.dps = 25
# nu = m*delta_2 + sqrt(1-t^2) dt on [-1,1], m complex
m = mpc('0.7', '0.4')
def CT(z):                      # Cauchy transform of the semicircle density
    s = sqrt(z-1)*sqrt(z+1)
    return pi*(z - s)
def lhs(z): return (m/(z-2) + CT(z))**2
def rhs(z):
    at = m**2/(z-2)**2
    c2 = CT(mpf(2)).real        # C(nu)(2): the mass at 2 is not seen
    f = lambda t: (m/(t-2) + pi*t)*sqrt(1-t*t)/(z-t)   # C(nu)(t) = m/(t-2) + pi t on (-1,1)
    return at + 2*(m*c2/(z-2) + quad(f, linspace(-1, 1, 9)))
for z in [mpc(0.3, 0.7), mpc(-1.4, 0.2), mpc(2.1, -0.5), mpc(5, 3)]:
    print('(a)  z =', mp.nstr(z, 4), ' |lhs-rhs| =', mp.nstr(abs(lhs(z)-rhs(z)), 3))
# Remark 11.3(c)
I = quad(lambda t: sqrt(1-t*t)/(1+t*t), [-1, 0, 1])
print('11.3(c) total mass', mp.nstr(2 - sqrt(2)/pi*I, 15), ' sqrt2 =', mp.nstr(sqrt(2), 15))
for z in [mpc(0.4, 0.3), mpc(-2, 1), mpc(0.1, -1.7)]:
    cn = 1/(z-1) + 1/(z+1) - sqrt(2)/pi*quad(lambda t: sqrt(1-t*t)/(1+t*t)/(z-1j*t), linspace(-1, 1, 9))
    print('11.3(c) z =', mp.nstr(z, 4), ' |C^2 - sum| =', mp.nstr(abs(cn**2 - (z-1)**-2 - (z+1)**-2), 3))
# Remark 11.3(b): circle |w-3|=1
for z in [mpc(3.2, 0.4), mpc(0.5, 1), mpc(5, -2)]:
    f = lambda th: 1/(pi*1j)*1j*mp.expj(th)/(3+mp.expj(th))/(z-3-mp.expj(th))
    cn = 1/z + quad(f, linspace(0, 2*pi, 9))
    print('11.3(b) z =', mp.nstr(z, 4), ' z*C(nu) =', mp.nstr(z*cn, 12))
# Remark 10.2/11.3(a): e=.5,a=1,b=2: mass at 0 and total mass
e, a, b = mpf('0.5'), mpf(1), mpf(2)
dens = lambda x: (x*x-e)/(pi*x*sqrt((x*x-a*a)*(b*b-x*x)))
print('10.2 total mass', mp.nstr(e/(a*b) + 2*quad(dens, [a, (a+b)/2, b]), 12), ' atom', mp.nstr(e/(a*b), 6))
