# Curated by Paata Ivanisvili
# N213, text P: the numbers L_m(alpha) = 2^{-alpha (m-1)/2} (sum_j binom(m,j) kappa_j^2)^{1/2}, (cosh y)^alpha = sum kappa_j y^j/j!, alpha = 1 - 2/p.
# kappa in rational arithmetic; L_m^2 compared with 1 with 60 digits. For each p: the smallest m with L_m > 1, and the values.
from fractions import Fraction as Fr
from math import comb, factorial
from mpmath import mp, mpf, gamma, pi, cos, sqrt
mp.dps = 60
def kappa(al, M):
    c = [Fr(1, factorial(j)) if j % 2 == 0 else Fr(0) for j in range(M + 1)]; b = [Fr(1)] + [Fr(0)] * M           # b = c^al: k b_k = sum_{i>=1} (al i - k + i) c_i b_{k-i}
    for k in range(1, M + 1): b[k] = sum((al * i - k + i) * c[i] * b[k - i] for i in range(1, k + 1)) / k
    return [b[j] * factorial(j) for j in range(M + 1)]
def L(al, m, ka): 
    s = sum(comb(m, j) * ka[j]**2 for j in range(m + 1)); return sqrt(mpf(s.numerator) / s.denominator) * mpf(2)**(-mpf(al.numerator) / al.denominator * (m - 1) / 2)
if __name__ == "__main__":
    print("p=4: kappa_0,2,4,6,8 =", [str(kappa(Fr(1, 2), 8)[j]) for j in (0, 2, 4, 6, 8)])
    for p in [Fr(21, 10), Fr(5, 2), Fr(3), Fr(4), Fr(6), Fr(8), Fr(10), Fr(20), Fr(50), Fr(100), Fr(1000)]:
        al = 1 - 2 / p; ka = kappa(al, 40); v = [float(L(al, m, ka)) for m in range(1, 41)]; m0 = next(m for m in range(1, 41) if v[m - 1] > 1); allbig = all(x > 1 for x in v[m0 - 1:])
        print(f"p={float(p):7.1f} alpha={float(al):.4f}: smallest m with L_m>1: {m0}, L_m={v[m0-1]:.4f}; L_(m-1)={v[m0-2]:.4f}; L_8={v[7]:.3f}, L_10={v[9]:.3f}, L_12={v[11]:.3g}, L_20={v[19]:.3g}; L_m>1 for all m from {m0} to 40: {allbig}")
    al = Fr(1, 2); ka = kappa(al, 80); a1 = pi**2 / 4                                         # asymptotics: a1^k [s^k] cos(sqrt s)^al / c_k -> -G(a1), G(a1) = lim (cos sqrt s/(1-s/a1))^al = (pi/4)^al ... value at s = a1
    c = mpf(1); 
    for k in range(1, 41):
        c = c * (abs(mpf(1) / 2 - k + 1)) / k
        if k in (5, 10, 20, 40): print("k =", k, " -a1^k (-1)^k kappa_2k/((2k)! c_k) =", float(-a1**k * (-1)**k * mpf(ka[2 * k].numerator) / ka[2 * k].denominator / factorial(2 * k) / c))
    print("G(a1) =", float((pi / 4)**(mpf(1) / 2)))
