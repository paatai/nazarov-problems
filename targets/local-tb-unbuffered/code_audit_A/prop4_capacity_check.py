"""Curated by Paata Ivanisvili

Bookkeeping check of Proposition 4 of constructor_A2.md (flow through a grid of wires, d >= 3, sigma > d/(d-1)).
All constants C, c are set to 1; only the exponents are tested, in log_2 arithmetic.  For given h = 2^-m, k0, delta = t_K the
fractions of the capacity used by the flow with Lambda = 1 are computed from  flow density / (f g |x-y|^{-d})  for representative
blocks and compared with the closed formulas
   (11) long range 2^{k0 b}/L_h ,   (12) radial max_k (t_k/h)^A ,   (13) cores h^{d-1-a s} delta^{a s-d} .
Then Lambda = 1/max is maximized over k0.
"""
import numpy as np

def check(d, p, q, m, k0, K, frac=.5):
    s = 1 / p + 1 / q
    a = d / s + frac * (d - 1 - d / s)
    assert d / s < a < d - 1
    A, b = a * s - (d - 1), d - 1 - a / q
    h = -float(m)                                   # log2 h
    t = lambda k: h - k - 1.0                       # log2 t_k
    F = lambda k: a * (h - t(k))                    # log2 F_k, k >= 1
    Lh = m - 6.0
    V = (d - 1) * (t(k0) - h)
    r11 = -(np.log2(Lh) + V) - F(k0) / q
    ks = np.arange(k0, min(K, k0 + 2000), dtype=float)
    r12 = np.max((d - 1) * h + t(ks + 1) - d * t(ks) - d * t(ks + 1) - (F(ks) / p + F(ks + 1) / q - d * t(ks)))
    r13 = (d - 1) * h - 2 * d * t(K) - (s * F(K) - d * t(K))
    f11, f12, f13 = (k0 + 1) * b - np.log2(Lh), A * (t(k0) - h), (d - 1 - a * s) * h + (a * s - d) * t(K)
    return dict(a=a, A=A, b=b, dif=(r11 - f11, r12 - f12, r13 - f13), Lam=-max(r11, r12, r13),
                intF=np.sum(2.0 ** (np.arange(1, min(K, 2000) + 1) * (a - d + 1.0))))

if __name__ == "__main__":
    for (d, p, q) in [(3, 1.2, 1.2), (3, 1.05, 1.8), (4, 1.3, 1.4)]:
        s = 1 / p + 1 / q
        print(f"d={d} p={p} q={q} sigma={s:.3f} > d/(d-1)={d/(d-1):.3f}", flush=True)
        a1, a2 = check(d, p, q, 40, 3, 400), check(d, p, q, 90, 6, 900)
        print("   log2(fraction) - log2(closed formula), two choices of (h,k0,delta):", np.round(a1["dif"], 3), np.round(a2["dif"], 3),
              " int F <=", round(a2["intF"], 2), flush=True)
        gam = a1["A"] / (a1["A"] + a1["b"])
        for m in (30, 100, 1000, 10000, 100000):
            K = int(30 + 2.0 * m / (a1["a"] * s - d))              # delta small enough for (13)
            Lam, k0 = max((check(d, p, q, m, k0, K)["Lam"], k0) for k0 in range(1, 21))
            print(f"   h=2^-{m:<6d} best Lambda = {2**Lam:9.3f} (k0={k0})   Lambda / L_h^(A/(A+b)) = {2**Lam/(m-6)**gam:.3f}", flush=True)
