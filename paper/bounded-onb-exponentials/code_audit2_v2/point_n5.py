"""Paper audit 2 of version 2: sup_I |g| for n = 5 just above the switch D = 1.17(n+1) = 7.02 (L = 3), in mpmath
(40 digits) from R = e^{i Lambda t} - sum_{k<5} gamma_k U_k, on 20001 points of |t| <= 1/3.  Writes point_n5_output.txt."""
import os
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 40
out = open(os.path.join(HERE, "point_n5_output.txt"), "w")
n = 5
for D in ("7.020001", "7.03", "7.05", "7.1"):
    D = mp.mpf(D); Lam = mp.mpf(3) * D / 2
    gam = [(2 / Lam) * (k + 1) * (1j) ** k * mp.besselj(k + 1, Lam) for k in range(n)]
    nR = mp.sqrt(1 - mp.fsum(abs(g) ** 2 for g in gam))
    best = (mp.mpf(0), None)
    for i in range(20001):
        t = mp.mpf(-1) / 3 + mp.mpf(2 * i) / (3 * 20000)
        ph = mp.acos(t)
        R = mp.exp(1j * Lam * t) - mp.fsum(gam[k] * mp.sin((k + 1) * ph) / mp.sin(ph) for k in range(n))
        v = abs(R) / nR
        if v > best[0]:
            best = (v, t)
    line = (f"n = 5, D = {mp.nstr(D, 8)} (D/(n+1) = {mp.nstr(D / 6, 8)} > 1.17, L = 3): sup_I|g| = {mp.nstr(best[0], 8)} "
            f"at t = {mp.nstr(best[1], 6)};  ||R||^2 = {mp.nstr(nR ** 2, 6)}")
    print(line, flush=True); out.write(line + "\n")
out.close()
