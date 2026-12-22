"""Consistency check of the constants used in the proof (Lemmas 2-4 and the iteration of Section 5).
All growing quantities are handled through logarithms.  This only re-evaluates the formulas of the text.
"""
from math import e, log, sqrt, floor

B = 12 * e                                   # crude bound |P| <= B^n
A = floor(64 * log(B)) + 1                   # exponent in the localizing factor T
c0 = 1 / (8.4 * (2 * A + 1))
print(f"B = {B:.4f}, A = {A}, c0 = {c0:.3e} (= 1/{1/c0:.1f})")
assert A / 64 >= log(B)                      # T <= B^-n on 3/4 <= |x| <= 1
assert 1 / sqrt(1 - (7 / 8) ** 2) <= 2.1     # Bernstein factor on |x| <= 7/8
assert 2 * 2.1 * (2 * A + 1) * c0 <= 0.5 + 1e-12
assert c0 < 0.25
assert 8 / sqrt(7) <= 3.1 and 8 * e ** (3.1 / 8) <= 12   # Lemma 3

for s in range(2, 8):
    cs = (s / 2) * (8 * s) ** (s - 1)
    K = 4 * cs + 40
    p = max(17 + s, 3 / c0, 1e5)             # a value of p_1 for which all conditions below hold
    lp = log(p)
    assert 12 * e <= K and 2 * cs < K and cs >= 1
    ok = True
    lam = 0.0                                # running bound for log ||g_k||_A
    tot = 0.0
    rows = []
    for k in range(1, 9):
        lq = log(2 * K) + s * lp             # log p_{k+1} <= this; >= log K + s log p_k
        lqmin = log(K) + s * lp
        # D_k <= N_k = cs p_k^s must satisfy 2 D_k < p_{k+1} and D_k <= N_{k+1}/4
        ok &= log(2 * cs) + s * lp < lqmin
        # m_k <= 2 c0 p_k <= c0 p_{k+1}/2 <= n_{k+1}
        ok &= log(4) + lp <= lqmin
        # 12 e N_k n_{k+1}/(m_k N_{k+1}) <= 12 e (p_k/p_{k+1})^(s-1) <= 1/p_k
        ok &= log(12 * e) + (s - 1) * (lp - lqmin) <= -lp + 1e-9
        # delta_k = 2 p_k^{-c0 p_k}
        if lp < 600:
            pk = e ** lp
            ld = log(2) - c0 * pk * lp
            ok &= c0 * pk * (lp - 1) >= 1 + log(8)          # tail <= e^{-m_k}
            ok &= c0 * pk / 2 >= log(3)                      # 3 e^{-m_k} <= e^{-c0 p_k/2}
            tot += e ** ld if ld > -700 else 0.0
        # d_{k+1}/d_k <= 2 (p_k/p_{k+1})^(s-1) < 1/2
        ok &= log(2) + (s - 1) * (lp - lqmin) < log(0.5)
        rows.append((k, lp, 1 / log(lp)))
        lp = lq
    print(f"s={s}: c_s={cs:.4g} K={K:.4g}  all inequalities of Sections 5-6 hold: {ok}; "
          f"sum delta_k = {tot:.2e} <= 1/2: {tot <= 0.5};  terms 1/loglog p_k: "
          + ", ".join(f"{r[2]:.3f}" for r in rows))
    assert ok and tot <= 0.5
