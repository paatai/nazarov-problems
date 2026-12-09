"""Constructor C: random-sampling sanity check of the interval bounds c9, c10, c11
(sampled ratios must stay below the rigorous constants of constants_C.txt)."""
import math, random
import sympy as sp

ETA0, LAM0 = 0.01, 0.4
P, P1, P2, S, C, B, E = sp.symbols('P P1 P2 S C B E', real=True)
bth = 1 + B / (P * S)
bu = -1 / (P * S)


def Dth(ex):
    return (sp.diff(ex, P) * P1 * bth + sp.diff(ex, P1) * P2 * bth + sp.diff(ex, S) * C * (bth - 1)
            + sp.diff(ex, C) * (-S * (bth - 1)) + sp.diff(ex, B) * (E - P1 * bth * S))


def Du(ex):
    return (sp.diff(ex, P) * P1 * bu + sp.diff(ex, P1) * P2 * bu + sp.diff(ex, S) * C * bu
            + sp.diff(ex, C) * (-S * bu))


Xi = -1 / (P * S ** 3)
ft = sp.lambdify((P, P1, P2, S, C, B, E), Dth(Xi))
ftt = sp.lambdify((P, P1, P2, S, C, B, E), Dth(Dth(Xi)))
fuu = sp.lambdify((P, P1, P2, S, C, B, E), Du(Du(Xi)))
u0 = LAM0 * (1 + ETA0)
Cp = u0 + ETA0
random.seed(1)
m9 = m10 = m11 = 0
for _ in range(200000):
    d = random.uniform(1e-4, ETA0)          # plays the role of d_4 (>= d_3 >= d_2 >= d_1)
    u = random.uniform(-u0, u0)
    al = math.acos(max(-Cp, min(Cp, u + random.uniform(-1, 1) * d)))
    p = 1 + random.uniform(-1, 1) * d
    p1, p2, b, e = (random.uniform(-1, 1) * d for _ in range(4))
    s, c = math.sin(al), math.cos(al)
    m9 = max(m9, abs(ft(p, p1, p2, s, c, b, e)) / d)
    m10 = max(m10, abs(ftt(p, p1, p2, s, c, b, e)) / d)
    sB = math.sqrt(1 - u * u)
    m11 = max(m11, abs(fuu(p, p1, p2, s, c, b, e) - fuu(1, 0, 0, sB, u, 0, 0)) / d)
txt = ("sampled sup |Xi_t|/d = %.3f (rigorous c9 = 3.395)\n"
       "sampled sup |Xi_tt|/d = %.3f (rigorous c10 = 5.501)\n"
       "sampled sup |Xi_uu - Xi_uu^B|/d = %.3f (rigorous c11 = 100.86)\n" % (m9, m10, m11))
print(txt)
open(__file__.replace('.py', '_output.txt'), 'w').write(txt)
