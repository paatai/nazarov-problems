"""Auditor 2: numbers used in the blind derivations (items 5, 7, 8, 9).

Single-threaded, standard library only.
"""
import math

alpha = math.log(2) / math.log(3)
c0 = 3.0 ** -6
CF = 4 / (1 - alpha)

# Lemma 5.2: Lambda <= 5 and the norm bound
print("Lemma 5.2: (sqrt5+sqrt6)/2 =", (math.sqrt(5) + math.sqrt(6)) / 2)
m = lambda r: math.log(math.e / r) ** -0.5
print("c1 = (1-m(1/2))/3 =", (1 - m(0.5)) / 3)
# sup over theta of |1-t|^2 w(t) for a few rho (point masses of nu) + the |1+t|^2/4 term
worst = 0.0
for rho in [0.0, 0.5, 0.9, 0.99, 0.999]:
    for i in range(20001):
        th = -math.pi + 2 * math.pi * i / 20000
        c = math.cos(th)
        val = (2 - 2 * c) * (1 - rho**2) / (1 - 2 * rho * c + rho**2) + (2 - 2 * c) * (2 + 2 * c) / 4
        worst = max(worst, val)
print("max |1-t|^2 (P_rho + |1+t|^2/4) over sampled rho, theta =", worst)

# Lemma 5.3(e): c_K
print("c_K = pi/9216 =", math.pi / 9216, " (1/4)(1/18)(1/64)(pi/2) =", 0.25 / 18 / 64 * math.pi / 2)

# Lemma 6.1, blind route: lower bound for Hl omega(1/3 + tau) at tau = 3^-7
tau = 3.0 ** -7
pos = sum(2.0 ** (-j - 2) / (tau + 3.0 ** (-j - 1)) for j in range(200))
neg = 0.5 / (1 / 3 - tau)
far = CF * 4 ** (alpha - 1) * 1.5
print("zero lemma: positive part >=", pos, " local negative <=", neg, " far part (units (3/2)^k) <=", far)
print("  margin:", pos - neg - far)

# (G1): 2^(1+alpha) <= 4
print("(G1) 2^(1+alpha) =", 2 ** (1 + alpha))
# constants of Prop 6.4
Csig = 18 / 5 * (6 / c0) ** (2 - alpha)
Cp = max(9 / 5, (2 / alpha + 8) * Csig)
A2 = 32 * Cp / (2 - alpha)
print("C_sigma =", Csig, " C' =", Cp, " A2 bound =", A2)
print("blind A2 bound 32(2/alpha+1)C_sigma/(2-alpha) =", 32 * (2 / alpha + 1) * Csig / (2 - alpha))

# Prop 7.3: Sigma
S = 0.0
for n in range(1, 80):
    for k in range(1, 80):
        if n != k:
            S += (9 / 5) * 8.0 ** -n * 8.0 ** -k * (2.0 ** (min(n, k) + 2)) ** 2
print("Sigma (glued) <=", S, " exact (9/5)*16*2/105 =", 9 / 5 * 16 * 2 / 105)

# Lemma 7.4 / Prop 7.5 constants
rho = c0 / 8
prod = (16 / 25) * (1 / 12) * 0.5 * (96 / 625)
print("product of (c)(a)(d)(b) constants:", prod, " (2/9)*prod =", 2 / 9 * prod, " c4*pi^2 = 128/15625 =", 128 / 15625)
c4 = 128 / (15625 * math.pi**2)
cstar = math.pi * c4 * rho / (27 * math.sqrt(2))
print("c_star =", cstar)
# blind lower bound for |V'| constant
print("blind |V'| constant (12/25)(256/361)(9/4)/2 =", 12 / 25 * 256 / 361 * 9 / 4 / 2, " vs paper 96/625 =", 96 / 625)
