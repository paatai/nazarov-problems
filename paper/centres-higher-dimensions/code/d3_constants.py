# Curated by Paata Ivanisvili
#
# Certifies with ball arithmetic the inequalities between explicit numbers that are used in Section 5 of the paper (d = 3): in the subsections
# "Notation, and the function e", "Small m: restrictions" and "m <= 10^-5: a contradiction by hand" (Sections 2.0, 2.8, 2.9 of HIGHER_1.md).
# Every inequality is a statement about explicit real numbers; it is accepted only if the balls are disjoint.
# Needs python-flint.   Run:  python3 d3_constants.py      Expected last line:  "all 34 inequalities are certified"
from flint import arb, acb, ctx, fmpq
ctx.prec = 120
pi = arb.pi(); R = lambda a, b=1: arb(fmpq(a, b)); D = lambda s: arb(fmpq(int(s.replace('.', '')), 10**len(s.split('.')[1])))
e = lambda b: b/(2*(1+b*b).sqrt()) - pi*b/12 - b*b.atan()/6
e1 = lambda b: 1/(2*(1+b*b)*(1+b*b).sqrt()) - pi/12 - b.atan()/6 - b/(6*(1+b*b))
n = 0; bad = 0
def less(text, x, y):
    global n, bad
    n += 1; ok = bool(x < y); bad += not ok
    print("%2d %s  %s   %s < %s" % (n, "ok " if ok else "BAD", text, x.str(10, radius=False), y.str(10, radius=False)))

print("the function e")
bs = -2/arb(77).sqrt(); b0 = D("0.4265")
less("beta_* < -0.2279", bs, -D("0.2279")); less("e'(beta_*)", e1(bs), D("0.2751")); less("e'(0.4265) > 0", arb(0), e1(b0)); less("e'(0.4265)", e1(b0), D("0.0000001"))
less("e'(0.43) < 0", e1(D("0.43")), arb(0)); less("tangent at 0.4265 on [0,0.43]", e(b0)+e1(b0)*D("0.0035"), D("0.055841")); less("margin", D("0.055841"), D("0.05585"))

print("small m: restrictions")
z1 = R(1, 3)+D("3.3")*D("0.0011"); E0 = R(1, 2)-pi/12
less("pi^2/3+pi/6", pi*pi/3+pi/6, D("3.82")); less("pi^2/3", pi*pi/3, D("3.29"))
less("J_0(z)", z1*z1/2-z1**3/6, D("0.0504")); less("R(z)", 5*z1+4*(1-z1)*(1-z1).log(), D("0.595")); less("z^2/2", z1*z1/2, D("0.0568"))
less("0.2975*5", D("0.2975")*5, D("1.49")); less("psi/m", (D("1.49")+D("1.645"))/(R(1, 12)-D("0.0504")), arb(96)); less("a^2/m", 192+9216*D("0.0011"), arb(203))
less("(1/3-z)/m", 16+D("3.82"), arb(20)); less("psi-term in (iii)", 96*D("0.0568"), D("5.5")); less("(iii)", D("0.031"), R(1, 24)-D("9.1")*D("0.0011"))

print("m <= 10^-5")
less("a", D("0.00203").sqrt(), D("0.0451")); less("4 log(3/2)+1.001", 4*R(3, 2).log()+D("1.001"), D("2.63")); less("half of 2.63*3.3", D("2.63")*D("3.3")/2, D("4.5"))
less("slopes on [0,T]", D("0.0451")+2*pi*D("0.00001"), D("0.2279")); less("cut of q", (pi/6+E0)/2, D("0.381")); less("value at 1.15m", D("0.383"), D("1.15")/3-D("1.15")**2*D("0.00001")/2)
I2 = R(1, 18)+31*pi/1152                                   # closed form; checked by rigorous integration on [0.05,pi/2]; on [0,0.05] k <= 0.62 chi^3, so this part is < 2e-8
k = lambda x: (x.sin()**3/2+(x-x.sin()*x.cos())/6)/x.sin()
num = acb.integral(lambda x, a: k(x)**2, acb(D("0.05")), acb(pi/2)).real/2
less("closed form of I_2", abs(num-I2), D("0.0000001"))
less("e'(0.0451)", D("0.2216"), e1(D("0.0451"))); less("e'(-0.0451)", e1(-D("0.0451")), D("0.2520"))
less("first bracket in Step 6", D("0.0514"), pi/12-3*I2/4+D("0.1108")-R(35, 162)); less("second bracket, C", 8+D("1.65")+R(35, 27), D("10.95")); less("(3/2)C^2", 3*D("10.95")**2/2, arb(180))
less("alpha/m", (R(7, 3)+D("3.3"))/2+D("0.126"), D("2.943")); less("6 alpha^2", 6*D("2.943")**2, arb(52)); less("3 I_2", 3*I2, D("0.43")); less("sum of third order", 180+52+D("4.93"), arb(240))
print("all %d inequalities are certified" % n if not bad else "%d FAILED" % bad)
