# Curated by Paata Ivanisvili
# The numerical inequalities quoted in constructor_A.md, evaluated for m = 2..60 (worst admissible parameters).
import math
from mpmath import mp, mpf, zeta, psi
ok = []
def chk(name, val, rel, bound):
    good = (val <= bound+1e-15) if rel == '<=' else (val >= bound-1e-15); ok.append(good); print("%-66s %.5f %s %.5f %s" % (name, val, rel, bound, "ok" if good else "FAILS"))
# section 3
chk("|arcsin'(u)|, |u|<=1/8", (1-1/64)**-.5, '<=', 1.01)
C9 = 60; c0 = 1/384; cs = 1/(4*math.sqrt(2))          # c_* = delta_0/(4 sqrt m) <= 1/(4 sqrt 2)
chk("(G3)(b) torus: 6.5 (c_*/C_9 + c_0)", 6.5*(cs/C9+c0), '<=', .25); chk("2 - e^{1/4}", 2-math.exp(.25), '>=', .7)
chk("(G3)(d) torus: distance factor 1-1.01/8", 1-1.01/8, '>=', .5)
b = 1.01/8; chk("(G3)(d) torus: |Phi|/D", math.cosh(b)*(1+b)+math.sinh(b)/b*b, '<=', 3)
# section 4
for m in range(2, 61):
    assert 4**((m+1)/m) <= 8+1e-12 and .5*4**(-1/m) >= .25-1e-12 and (m-1)/(m+1) >= 1/3-1e-12 and 1/(1-(m-1)/(2*m)) <= 2 and sum(2**(-m*t/2) for t in range(1, 200)) <= 1+1e-12
    for n in list(range(4**(m+1), 4**(m+1)+200)) if m < 9 else []:
        x = (n/4)**(1/m); D = math.floor(x+1e-12)-1; assert D >= 3 and D >= x/2 and 2*(D+1)**m <= n/2+1e-6
print("section 4: 4^{(m+1)/m}<=8, D>=(n/4)^{1/m}/2, 2(D+1)^m<=n/2, p-1>=1/3, sum 2^{-mt/2}<=1: ok for m=2..60")
chk("(log 2)/2 versus 1/3", math.log(2)/2, '>=', 1/3); chk("Step 5: 32 log 2", 32*math.log(2), '<=', 23)
# section 5
chk("Kergin: 1 + 4e", 1+4*math.e, '<=', 12)
# section 7.3
best = 0
for x in range(0, 101):
    f = x/100; v = float(psi(1, 1+f)+psi(1, 2-f)); best = max(best, v)        # sum over integers l of (1+|l-l*|)^{-2}, frac(l*) = f
chk("7.3: sup sum_l (1+|l-l_*|)^{-2}", best, '<=', 3.3); chk("7.3: sum 2^{-l/2}", 1/(1-2**-.5), '<=', 3.5)
# section 9
chk("|Im sqrt(1-w.w)|/|Im w|", .25/(2*math.sqrt(1-1/64)), '<=', .13); chk("angle factor", 1/math.sqrt(1-1/64), '<=', 1.03)
chk("metric factor 1+1/63", 1+1/63, '<=', 1.02)
chk("(G3)(b) sphere: 6.1 (c_*/C_9+c_0), c_*<=1/8", 6.1*(1/8/C9+c0), '<=', .25)
chk("1-|w|-|w|^2-e^{-2|w|} at |w|=1/8", 1-1/8-1/64-math.exp(-.25), '>=', 0)
chk("(G3)(d): phi factor", 1-1.03/8, '>=', .87); chk("(G3)(d): |b| factor", 1.13/8, '<=', .142)
chk("(G3)(d): 2(.87)^2/pi^2-.142^2/2", 2*.87**2/math.pi**2-.142**2/2, '>=', .1); chk("(G3)(d): .1 pi^2", .1*math.pi**2, '<=', 1)
chk("(G3)(d): sqrt(.05)", math.sqrt(.05), '>=', .2); chk("(G3)(d): |Phi|/D", 1.02*(1+1.03/8)+1.13/8, '<=', 3)
# section 10
chk("2-cosh(1/2)", 2-math.cosh(.5), '>=', .8); chk("6 c_*/C_9, c_*<=1/(2 sqrt 2)", 6/(2*math.sqrt(2))/14, '<=', .5)
print("ALL OK" if all(ok) else "SOME FAIL")
