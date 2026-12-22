# Curated by Paata Ivanisvili
# Checks of the numerical inequalities that are used in the text of the paper.  Exact rational arithmetic where possible; logarithms
# and square roots are enclosed by rational numbers (error below 10^-40), and all comparisons are made with these enclosures.
#   python3 check_constants.py
from fractions import Fraction as F
from math import isqrt
S = 10**45
def sq(n):                                   # enclosure of the square root of an integer
    r = isqrt(n*S*S); return F(r, S), F(r+1, S)
def lg(x):                                   # enclosure of log x, x > 1 rational: log x = k log 2 + 2 artanh((y-1)/(y+1)), 1 <= y < 2
    def art(y):
        z = (y-1)/(y+1); z = F(z.numerator*S//z.denominator, S); s = F(0); t = z; k = 0
        while t > F(1, S):
            s += t/(2*k+1); t = F((t*z*z).numerator*S//(t*z*z).denominator, S); k += 1
        return 2*s, 2*s + F(20*k+20, S)
    k = 0; y = F(x)
    while y >= 2: y /= 2; k += 1
    l2, u2 = art(F(2)) ; l, u = art(y) if y > 1 else (F(0), F(0))
    return k*l2+l, k*u2+u
def d(x_lo, x_hi):                           # enclosure of log 2/log x for x in [x_lo,x_hi]
    a, b = lg(F(2)); return a/lg(F(x_hi))[1], b/lg(F(x_lo))[0]
ok = True
def check(name, cond):
    global ok; ok &= bool(cond); print(("ok     " if cond else "FAILED ") + name)
r13, r5, r2, r17, r21, r7 = (sq(n) for n in (13, 5, 2, 17, 21, 7))
tau = lambda a: a/(1-2*a)
# --- Corollary 5
check("Lambda((3+sqrt13)/2) = 3/(13-2 sqrt13) < 0.519", 3/(13-2*r13[1]) < F(519, 1000))
check("Lambda(2+sqrt5) = 4/(20-4 sqrt5) < 0.362", 4/(20-4*r5[1]) < F(362, 1000))
check("sums below 1", F(519+362, 1000) < 1 and F(519, 1000)+F(1, 3) < 1)
check("(3+sqrt13)/2 < 3.303, 2+sqrt5 < 4.237", (3+r13[1])/2 < F(3303, 1000) and 2+r5[1] < F(4237, 1000))
check("d(3)+d(5.2) > 1.05", d(3, 3)[0]+d(F(26, 5), F(26, 5))[0] > F(105, 100))
check("d(3.303)+d(4.237) > 1.06", d(F(3303, 1000), F(3303, 1000))[0]+d(F(4237, 1000), F(4237, 1000))[0] > F(106, 100))
check("d(3.303)+d(5) > 1.01", d(F(3303, 1000), F(3303, 1000))[0]+d(5, 5)[0] > F(101, 100))
# --- Remarks on 3+sqrt5 and 1+sqrt2
check("1/2+1/sqrt5 < 1 and d(3)+d(3+sqrt5) > 1", F(1, 2)+1/r5[0] < 1 and d(3, 3)[0]+d(3+r5[0], 3+r5[1])[0] > 1)
check("d(1+sqrt2)+d(q) > 1 for q = 25, < 1 for q = 26", d(1+r2[0], 1+r2[1])[0]+d(25, 25)[0] > 1 and d(1+r2[0], 1+r2[1])[1]+d(26, 26)[1] < 1)
check("(2+sqrt2)/4+1/7 < 1 < (2+sqrt2)/4+1/6", (2+r2[1])/4+F(1, 7) < 1 < (2+r2[0])/4+F(1, 6))
check("(sqrt2-1)(q-2) <= 1 for q = 4, > 1 for q = 5", (r2[1]-1)*2 <= 1 and (r2[0]-1)*3 > 1)
# --- Theorem 6
a, b = F(2826, 10000), F(3755, 10000)
check("a = 1413/5000, b = 751/2000, product of thicknesses 353721/360884 = 0.980...", a == F(1413, 5000) and b == F(751, 2000) and tau(a)*tau(b) == F(353721, 360884) and F(980, 1000) < tau(a)*tau(b) < F(981, 1000))
check("751 is prime and divides none of 1413, 2000, 5000", all(751 % p for p in range(2, 28)) and all(n % 751 for n in (1413, 2000, 5000)))
# --- Remark on Pisot numbers below the thickness line
A1, A2, B1, B2 = F(28077, 10**5), F(28079, 10**5), F(37608, 10**5), F(37610, 10**5)
f = lambda x: x*x-3*x-2
g = lambda x: x**3-2*x*x-x-2
check("1/theta in (0.28077,0.28079), 1/rho in (0.37608,0.37610)", f(1/A2) < 0 < f(1/A1) and g(1/B2) < 0 < g(1/B1))
check("rho = 2.6589..., 2/rho < 1", g(F(26589, 10000)) < 0 < g(F(26590, 10000)))
x = (2-r7[1])/3, (2-r7[0])/3
check("x^3-2x^2-x-2 < 0 at (2-sqrt7)/3", max(g(x[0]), g(x[1])) + F(1, 10**20) < 0)
check("no rational zero of the cubic and of x^2-3x-2", all(g(F(s)) != 0 and f(F(s)) != 0 for s in (1, -1, 2, -2)))
check("P_6(1/0.28079) < 0", (1/A2)**6*f(1/A2)+1 < 0)
check("a, b > 1/4 on Q_1 and product of thicknesses < 0.973", A1 > F(1, 4) and B1 > F(1, 4) and tau(A2)*tau(B2) < F(973, 1000))
# --- Section 5
t = F(207, 100); T = F(217, 100)
check("2.17^2 < 5, 2.07 > 2, (3/2)(2.17+1) <= 5", T*T < 5 and t > 2 and F(3, 2)*(T+1) <= 5)
check("2.07^(-1/2) < 7/10, 625*2.07^(-20) < 1/3000, 0.7^4 < 1/4", F(49, 100)*t > 1 and 625/t**20 < F(1, 3000) and F(7, 10)**4 < F(1, 4))
check("h_1 < 0.15 < 0.36 < log(2.07)/2", (1+lg(F(100))[1]+3*lg(F(21))[1])/100 < F(15, 100) and lg(t)[0]/2 > F(36, 100))
check("5 gamma/(1-gamma) <= 1/500 for gamma = 1/3000", 5*F(1, 3000)/(1-F(1, 3000)) <= F(1, 500))
check("d(2.17)+d(M) > 1 for 3 <= M <= 722", all(d(T, T)[0]+d(M, M)[0] > 1 for M in (3, 100, 722)))
check("(0.07)(M-2) > 1 for M = 17", F(7, 100)*15 > 1)
bb = F(2854, 10000)
check("d(2.17)/2 + d_b > 1 for b = 0.2854", d(T, T)[0]/2+d(1/bb, 1/bb)[0] > 1)
check("bounds in the remark on transcendental a*", F(1, 50)+10*F(1, 2**9) <= F(4, 100) and F(20, 2**9) <= F(4, 100) and F(4, 100)*F(8, 7) <= F(5, 100))
# --- Section 6
check("d(3)+d(6) > 1, d(3)+d(7) < 1, d(4)+d(5) < 1", d(3, 3)[0]+d(6, 6)[0] > 1 and d(3, 3)[1]+d(7, 7)[1] < 1 and F(1, 2)+d(5, 5)[1] < 1)
check("2 pi/7 < 1", 2*F(22, 7)/7 < 1)
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
