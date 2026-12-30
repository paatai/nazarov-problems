# Curated by Paata Ivanisvili
# N213, text P: check of the lower bound with u = 1 - cos(theta S), f = x_1...x_m, m divisible by 4 (hostile audit 2.7, "Other u"; derived again by the integrator).
# E f F(S) = 2^{-m} sum_j (-1)^j binom(m,j) F(m-2j);  P_s u = 1 - r^m cos(phi S), tan(phi) = rho tan(theta), r^2 = cos^2 + rho^2 sin^2.
from mpmath import mp, mpf, tan, atan, cos, sin, sqrt, log, exp, pi, binomial, ceil
mp.dps = 420
def direct(m, s, k, al):
    rho = exp(-s); th = atan(tan(pi / (2 * k)) / rho); r = sqrt(cos(th)**2 + rho**2 * sin(th)**2); phi = pi / (2 * k)
    val = sum((-1)**j * binomial(m, j) * (1 - r**m * cos(phi * (m - 2 * j)))**al for j in range(m + 1)) / mpf(2)**m
    nu = sqrt(sum(binomial(m, j) * (1 - cos(th * (m - 2 * j)))**2 for j in range(m + 1)) / mpf(2)**m)
    return log(-val / nu**al), log(abs(binomial(al, k)) * mpf(2)**(1 - k)) + k * m * log(r) - al / 2 * log(2), nu
for al in [mpf(1) / 2, mpf(1) / 5]:
    for m, s in [(16, 1), (64, 1), (256, 1), (256, mpf(1) / 10), (512, mpf(1) / 16)]:
        best = max((direct(m, mpf(s), k, al) + (k,) for k in range(2, 3 * int(ceil(sqrt(m * s))) + 4)), key=lambda q: q[0])
        print(f"alpha={float(al):.2f} m={m} sigma={float(s):.2f}: log of the quotient = {float(best[0]):.3f} (lower bound of the proof {float(best[1]):.3f}, k={best[3]}, |u|_2={float(best[2]):.3f} <= sqrt 2);  -m sigma = {-float(m*s):.1f}, -sqrt(m sigma) = {-float(sqrt(m*s)):.2f}")
