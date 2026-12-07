"""Arithmetic of the constants used in blind_B1.md (exact rationals/mpmath, 30 digits)."""
from mpmath import mp, mpf, pi, sqrt, exp

mp.dps = 30

# Bounds with u = n'-1, v = sigma/pi, N <= u+v, Sigma_W <= u+2v (W = 1).
reb_u = 3 * sqrt(pi) / 2                 # |Re beta| <= (3 sqrt(pi)/2)(u+v)
reb_s = reb_u / pi
eta = mpf(1) / 2
# |Im beta| <= sigma + pi(2u+N)/(2 eta) + Sigma_W * eta/(2(1-eta))
imb_u = 3 * pi / (2 * eta) + eta / (2 * (1 - eta))
imb_s = 1 + (pi / (2 * eta)) / pi + (2 * eta / (2 * (1 - eta))) / pi
rr_u, rr_s = mpf(1), 2 / pi                # sup_I |R'/R| <= Sigma_W
tot_u = reb_u + imb_u + rr_u
tot_s = reb_s + imb_s + rr_s
print("Re beta coeffs  ", reb_u, reb_s)
print("Im beta coeffs  ", imb_u, imb_s)
print("R'/R coeffs     ", rr_u, rr_s)
print("TOTAL (n-1), sigma:", tot_u, tot_s, " <= 13.6, 3.81 ?", tot_u <= 13.6, tot_s <= 3.81)

# Freezing: delta = e^{eps0}-1 with eps0 <= 1/4.
e0 = mpf(1) / 4
delta = exp(e0) - 1
q = delta / (4 * e0)                     # delta*Gamma_k/2 <= (e^{e0}-1)/(4 e0) since Gamma_k = 1/(2 eps0)
print("delta(1/4) =", delta, " delta*Gamma/2 <=", q)
print("final factor (1+delta)/(2(1-q)) =", (1 + delta) / (2 * (1 - q)), "<= 1 ?")

# Davis constant for H = (1/pi) p.v. int f(t)/(x-t) dt (weak (1,1)), for orientation only
from mpmath import catalan
CH = (pi**2 / 8) / catalan
print("C_H (Davis) =", CH, " C_Z = 2 pi (1+C_H) =", 2 * pi * (1 + CH))

# Ingham constant with Ingham's cosine weight, |J| = 4 pi / gamma (T = 2 pi / gamma): C_I = 8 pi / 15
print("C_I (cos weight) = 8 pi/15 =", 8 * pi / 15)
