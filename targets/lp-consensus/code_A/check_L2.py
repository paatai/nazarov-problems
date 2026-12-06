"""Check the explicit sufficient conditions of Theorem B (broom, p1=2, p2=3, eps=1/4) in constructor_A.md, Section 3.

Parameters (fixed in the text):
  k = ceil(0.22 n) bristles at 1;  L = ceil(sqrt n);  N = n + L + 1.
  p=2 side: gamma2 = 0.02, K2 = ceil(sqrt n), j2 = ceil(8 ln n).
  p=3 side: delta-event s_1 <= floor(0.1 N), X' <= 0.15 k  =>  rho0 = 0.187;
            gamma3 = 0.02, K3 = 15540, j3 = 32, theta = 0.05, eta = 0.01, T = floor(theta N sqrt n).
"""
import math


def conditions(n):
    k = math.ceil(0.22 * n)
    L = math.ceil(math.sqrt(n))
    N = n + L + 1
    out = {}
    # ---- p = 2 side
    g2, K2, j2 = 0.02, math.ceil(math.sqrt(n)), math.ceil(8 * math.log(n))
    B = k / n + g2 + j2 * K2 / (n + 1)
    out["C2a: B <= 1/4"] = (B, B <= 0.25)
    PR = math.exp(-2 * g2 ** 2 * K2) / (1 - math.exp(-2 * g2 ** 2))
    PJ = 2.85 * K2 ** 0.97 * math.exp(-j2 / 2)
    Ccrude = N * (n + L) * (L + 1) * (math.log(16 * (L + 1) * (n + L)) + 1) + 1
    out["C2b: P(E2^c)*Ccrude/N <= 1"] = ((PR + PJ) * Ccrude / N, (PR + PJ) * Ccrude <= N)
    UB2 = N * (math.log(n) + 3)
    # ---- p = 3 side
    rho0, g3, K3, j3, theta, eta = 0.187, 0.02, 15540, 32, 0.05, 0.01
    assert 0.85 * 0.22 >= rho0 - 1e-12
    a = 1 / (1 + math.sqrt((1 - rho0 + 2 * g3) / (rho0 - 2 * g3)))
    out["K3 >= 1/(2 gamma3)"] = (K3, K3 >= 1 / (2 * g3))
    PR3 = math.exp(-2 * g3 ** 2 * K3) / (1 - math.exp(-2 * g3 ** 2))
    PJ3 = 2.85 * K3 ** 0.97 * math.exp(-j3 / 2)
    out["P(R3^c) <= 0.005"] = (PR3, PR3 <= 0.005)
    out["P(J1 > j3) <= 0.005"] = (PJ3, PJ3 <= 0.005)
    T = math.floor(theta * N * math.sqrt(n))
    loss = j3 * math.sqrt(K3 / (n - K3)) + 2 * (T / N) / math.sqrt(n)
    aT = a * math.exp(-loss)
    out["C3a: a_T > 1/4 + eta"] = (aT, aT > 0.25 + eta)
    Pa = 1 - math.exp(-0.1 + 1 / N) - 40 / k
    Phandle = (N / T + 4 * math.exp(-L ** 2 * N / (4 * T))) / eta
    P3 = Pa - PR3 - PJ3 - N / T - Phandle
    out["P(tau3 > T) lower bound"] = (P3, P3 > 0)
    LB3 = T * P3
    out["ratio lower bound E tau3 / E tau2"] = (LB3 / UB2, LB3 / UB2 > 1)
    out["a"] = (a, True)
    return out


if __name__ == "__main__":
    for n in [10 ** 9, 10 ** 10, 2 * 10 ** 10, 4 * 10 ** 10, 10 ** 11, 10 ** 12, 10 ** 14, 10 ** 16]:
        c = conditions(n)
        allok = all(v[1] for v in c.values())
        print(f"n = {n:.1e}: all conditions hold: {allok}")
        for key, (val, ok) in c.items():
            print(f"    {key:38s} {val:.6g}  {'ok' if ok else 'FAIL'}")
