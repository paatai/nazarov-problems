"""Rigorous (interval-arithmetic) check of the single number that fixes the constant in claim A1 (blind_A.md, Step 7).

With sigma = 11/10, omega = 2 the function u -> F(sigma, omega; u)/u is nondecreasing on (0, 1/2] (proved in blind_A.md),
so C := F(11/10, 2; 1/2)/(1/2) is an admissible constant for all u <= 1/2.  We enclose C in an interval.
Also encloses the two constants of claim A2 (3 sqrt(pi) + 1 and 3/(2 sqrt(pi)) + 1/pi).
"""
from mpmath import iv, mpf

iv.prec = 120

PI = iv.pi
sigma = iv.mpf(11) / 10
omega = iv.mpf(2)
u = iv.mpf(1) / 2


def L(y):
    r = iv.sqrt(y)
    return iv.log((1 + r) / (1 - r))


g = iv.sqrt(2 * PI / omega**2 + 5 / omega + 2 / PI)
h = 1 / omega**2 + 2 / (PI * omega)
s = sigma * u * u
assert s.b < 1 and (u / (sigma * omega)).b < 1

term1 = (1 + omega / PI) * L(s) / u
term2 = g / sigma
term3 = (u / sigma**2) * h / (2 * (1 - u / (sigma * omega)))
C = term1 + term2 + term3
print("term1 (Remez)          in", term1)
print("term2 (exp. factor)    in", term2)
print("term3 (far zeros)      in", term3)
print("C = F(1.1,2;1/2)/(1/2) in", C)
assert C.b < mpf("5.9371")
print("certified: C < 5.9371")

c1 = 3 * iv.sqrt(PI) + 1
c2 = 3 / (2 * iv.sqrt(PI)) + 1 / PI
print("A2: 3 sqrt(pi)+1 in", c1, " ; 3/(2 sqrt(pi))+1/pi in", c2)
assert c1.b < mpf("6.32") and c2.b < mpf("1.17")
print("certified: 3 sqrt(pi)+1 < 6.32 and 3/(2 sqrt(pi))+1/pi < 1.17")
