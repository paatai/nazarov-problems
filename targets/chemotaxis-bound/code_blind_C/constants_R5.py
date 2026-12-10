"""Explicit constants of the R5 / R3 argument in blind_reconstruction_C.md (formulas as stated there, section 4).
w0 = 16/gamma^2;  B = gamma^2 e^{16/gamma + 32/gamma^2} / (16 sqrt(pi))   (Girsanov density bound for tau_a on [w0, 2w0])
   [check: zeta e^{sqrt(th) zeta/4 - zeta^2} has max 1 at zeta = 1 for th = 16, and M(th)/th decreases on [16, 32]]
eta = (1.5 log g + 6.5217)/g   (sup_{z in (a,2)} E_z tau_a: Lemma E + E_z tau_1 = (z^2-1)/(g/2-4))
rho = (log 2 / 2) (g/4)/(2^{g/4}-1)   (sup_{x in (a,1]} P_x(tau_2 < tau_a), scale function)
eps(s) = rho + min_k (k eta/s)^k   (tail bound, Markov iteration)
delta = 2 sqrt(B) eps(1/2 - w0)
c = sqrt2 + 2 sqrt(2 C_F) g^{1/4}, C_F = 0.655
R5 kernel bound: max{640 pi, 16 + 6 c (sqrt2 + delta)}.
R3: density of tau_a on [1/4, inf) <= B eps(1/4 - w0).
"""
import numpy as np
from math import log, sqrt, exp, pi

CF = 0.655


def M(th):
    b = sqrt(th) / 4
    z = (b + sqrt(b * b + 8)) / 4
    return z * exp(b * z - z * z)


def Bg(g):
    return g * g * exp(16 / g + 32 / g ** 2) / (16 * sqrt(pi))


def eps(g, s):
    eta = (1.5 * log(g) + 6.5217) / g
    rho = (0.5 * log(2)) * (g / 4) / (2 ** (g / 4) - 1) if g < 4000 else 0.0
    best = exp(min(k * log(k * eta / s) for k in range(1, 4000)))
    return rho + best


def main():
    # sanity checks of the Girsanov constant
    ths = np.linspace(16, 32, 1601)
    vals = [M(t) / t for t in ths]
    zz = np.linspace(1e-4, 6, 200001)
    print(f"M(16) = {M(16):.12f} (grid max {np.max(zz*np.exp(zz-zz**2)):.12f});  M(th)/th nonincreasing on [16,32]: {all(np.diff(vals) <= 0)}")
    print(f"B/gamma^2 at gamma=100: {Bg(100)/1e4:.5f};  limit 1/(16 sqrt pi) = {1/(16*sqrt(pi)):.5f}")
    rows = []
    for g in np.concatenate([np.arange(100, 3000, 2.0), np.exp(np.linspace(np.log(3000), np.log(1e12), 600))]):
        w0 = 16 / g ** 2
        B = Bg(g)
        d = 2 * sqrt(B) * eps(g, 0.5 - w0)
        c = sqrt(2) + 2 * sqrt(2 * CF) * g ** 0.25
        K = 16 + 6 * c * (sqrt(2) + d)
        R3 = B * eps(g, 0.25 - w0)
        rows.append((g, d, K, R3))
    for (g, d, K, r3) in [r for r in rows if r[0] in (100.0, 200.0, 300.0, 400.0, 600.0, 1000.0, 2000.0)] + rows[1500::100] + rows[-1:]:
        print(f"gamma={g:12.1f}  delta={d:10.4g}  K={K:9.4g}  K/(2pi)={K/(2*pi):9.4g}  vs 4.456+3.091g^1/4={4.456+3.091*g**0.25:8.4g}  R3 bound={r3:10.4g}")
    print("max K/(2pi) - 3.10 g^{1/4} over the grid:", max(K / (2 * pi) - 3.10 * g ** 0.25 for (g, d, K, r3) in rows))
    print("max K - 19.5 g^{1/4} over the grid:", max(K - 19.5 * g ** 0.25 for (g, d, K, r3) in rows))
    print("max K/(2pi) over gamma <= 1e6:", max(K / (2 * pi) for (g, d, K, r3) in rows if g <= 1e6))
    j = max(range(len(rows)), key=lambda i: rows[i][3])
    print(f"max R3 bound over gamma>=100: {rows[j][3]:.4g} at gamma={rows[j][0]:.0f}")
    print("R3 bound at gamma=400:", [r for r in rows if abs(r[0] - 400) < 1e-9][0][3])
    print("R3 bound at gamma=1000, 2000, 5000:", [round(Bg(g) * eps(g, 0.25 - 16 / g ** 2), 6) for g in (1000, 2000, 5000)])


if __name__ == "__main__":
    main()
