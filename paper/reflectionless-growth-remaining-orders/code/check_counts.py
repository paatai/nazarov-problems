# Curated by Paata Ivanisvili
# Exact checks of the counts in "Growth of reflectionless measures ... II: the remaining orders".
# a = T^{-1-x}, t = T^tau, S/T = T^{-l}, t_2 = T^{tau_2}; all error exponents sigma, delta are set to 0.
from fractions import Fraction as F

def nonint(s):
    A = (s-3)/2 if s > 5 else F(1)
    tau = (1+A)/(1+2*A)                      # worst case x = 0
    return (s+1)*tau-1

def integer(s, c1=F(0)):
    A = F(s-3, 2) if s > 5 else F(1)
    B = (A-1)*(s+2)
    tau = (2*s+1+B+(s+2)*c1)/(3*s+3+2*B+(s+2)*c1)
    return (s+1)*tau-1

for n in range(31, 400):
    s = F(n, 10)
    if s.denominator == 1: continue
    G = (2*s-1)/3 if s <= 5 else s/2+F(3)/(2*(s-2))
    assert nonint(s) == G and G > s/2
for s in range(5, 200):
    assert integer(s) == F(s, 2)+F(3, s*s-7)
assert integer(4) == 2
for c1 in (F(1, 8), F(1, 100), F(1, 1000)):
    assert integer(4, c1) == 2+4*c1/(5+2*c1)

# s = 3: growth rate g on the scales between h_1 and t_3; regimes (D) and (F)
def three(g):
    # (D): -2-x+(2+g)(4tau+1)/5+(1-g)(2tau-1) >= 0, x = 0
    tau = (2-(2+g)/5+(1-g))/(4*(2+g)/5+2*(1-g))
    D = 4*tau-1
    # (F): 3tau_2 >= 2+(3/2)(1-g)l, tau_2 <= 1-l
    l = F(2)/(9-3*g)
    t2 = (2+F(3, 2)*(1-g)*l)/3
    Fv = 4*t2-l-1
    return D, Fv
assert three(F(3, 4)) == (F(41, 27), F(41, 27))
for n in range(50, 78):
    g = F(n, 100); D, Fv = three(g)
    assert D == Fv == (17-9*g)/(9-3*g)
assert (17-9*F(7, 9))/(9-3*F(7, 9)) == F(3, 2)
print("all counts agree with the formulas in the paper")
