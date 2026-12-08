"""Paper audit 2 (v2): Step C of Section 5.8 with M = 8 instead of M = 9 (Lemma 5.7 allows every M >= 5).
Lemma 5.7: ||f||_{C^3} <= 8(2 + 1/(M-4)) a^{1-4/M} Gamma^{4/M}.  Steps A, B: a <= C_F ||f||_{C^3}^2, C_F < 1416.
M = 8: a <= C_F * 18^2 * a * Gamma, so a > 0 forces 1 <= 324 C_F Gamma.
"""
import math
CF = 1415.1745451961  # code/constants_local_output.txt
for M in (7, 8, 9, 10):
    Cint = 8 * (2 + 1 / (M - 4)); p = 2 * (1 - 4 / M)
    if p > 1:
        thr = 1 / (Cint**2 * CF)  # 1 <= Cint^2 CF a^{p-1} Gamma^{8/M} <= Cint^2 CF Gamma
        print(f"M={M}: Cint={Cint:.4f}, exponent 2(1-4/M)={p:.4f} > 1: closes for Gamma < 1/(Cint^2 C_F) = {thr:.4e}")
    elif abs(p - 1) < 1e-15:
        thr = 1 / (Cint**2 * CF)
        print(f"M={M}: Cint={Cint:.4f}, exponent = 1 exactly: a <= Cint^2 C_F Gamma a, closes for Gamma < {thr:.4e};"
              f" with Gamma = 2e-6: Cint^2 * 1416 * 2e-6 = {Cint**2 * 1416 * 2e-6:.4f} < 1: {Cint**2 * 1416 * 2e-6 < 1}")
    else:
        print(f"M={M}: exponent {p:.4f} < 1: only a <= (Cint^2 C_F)^(1/(1-p)) Gamma^(8/(M(1-p))), no contradiction")
