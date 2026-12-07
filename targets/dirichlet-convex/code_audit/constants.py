"""Independent recomputation of the explicit constants of Corollary C and Proposition D (constructor_A.md §4-5),
plus brute-force checks of the intermediate inequalities on grids."""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
pi = mp.pi
B = mp.beta(mp.mpf(1) / 2, mp.mpf(1) / 4)
print("B(1/2,1/4)                 =", mp.nstr(B, 10), " check int_R (1+u^2)^(-3/4) du =",
      mp.nstr(mp.quad(lambda u: (1 + u * u) ** (-0.75), [-mp.inf, 0, mp.inf]), 10))
up = 2 / pi ** 2 * 2 * mp.sqrt(2) * B
print("Lt upper  2/pi^2*2sqrt2*B  =", mp.nstr(up, 10), "(claimed 3.0057)")
lo = 2 / pi ** 2 * 2 * mp.sqrt(2) * pi
print("Lt lower  4sqrt2/pi        =", mp.nstr(lo, 10), "(claimed 1.8006)")
c1 = 2 / (pi * mp.sqrt(6))
print("2/(pi sqrt6)               =", mp.nstr(c1, 10), "(claimed 0.2599)")
print("0.25990.../3.0057...       =", mp.nstr(c1 / up, 10), "(claimed >= 0.0864)")
print("16 zeta(3)/pi^2            =", mp.nstr(16 * mp.zeta(3) / pi ** 2, 10), "(claimed <= 1.949)")
print("32 zeta(2)/pi^2            =", mp.nstr(32 * mp.zeta(2) / pi ** 2, 10), "(claimed 16/3 =", mp.nstr(mp.mpf(16) / 3, 8), ")")
print("sqrt(16/3)                 =", mp.nstr(mp.sqrt(mp.mpf(16) / 3), 10), "(claimed 2.309)")
print("2 sqrt(16 zeta3/pi^2)      =", mp.nstr(2 * mp.sqrt(16 * mp.zeta(3) / pi ** 2), 10), "(claimed 2.792)")
print("2 sqrt3/pi                 =", mp.nstr(2 * mp.sqrt(3) / pi, 10), "(claimed 1.103)")
s = mp.sqrt(mp.mpf(16) / 3) + 2 * mp.sqrt(16 * mp.zeta(3) / pi ** 2)
print("2.309+2.792 exact          =", mp.nstr(s, 10), "(claimed 5.101)")
k0 = pi / (2 * mp.sqrt(2))
k1 = s / (mp.sqrt(2) * lo)
k2 = (2 * mp.sqrt(3) / pi) / (mp.sqrt(2) * lo)
print("pi/(2sqrt2)                =", mp.nstr(k0, 10), "(claimed 1.111)")
print("5.101/(sqrt2*1.8006)       =", mp.nstr(k1, 10), "(claimed 2.003)")
print("sum                        =", mp.nstr(k0 + k1, 10), "(claimed <= 3.12)")
print("1.103/(sqrt2*1.8006)       =", mp.nstr(k2, 10), "(claimed <= 0.434)")
# Proposition D
upD = 2 / pi ** 2 * 4 * (1 / mp.sqrt(2)) ** 0.5 * B
print("Prop D: Lt upper           =", mp.nstr(upD, 10), "(claimed 3.575)")
c15 = mp.sqrt(16 * mp.sqrt(2) / pi ** 2)
print("Prop D: sqrt(16sqrt2/pi^2) =", mp.nstr(c15, 10), "(claimed 1.514)")
print("Prop D: 1.514/(sqrt2*1.8006)=", mp.nstr(c15 / (mp.sqrt(2) * lo), 10), "(claimed 0.595 / 0.60)")
print("Prop D: 3.575*sqrt6*pi     =", mp.nstr(upD * mp.sqrt(6) * pi, 10), "(claimed < 28)")
print("Thm E: int_{|x|<1/2}|x|^-3/2 =", mp.nstr(2 * pi * 2 * mp.sqrt(0.5), 10), " 2sqrt2 pi =", mp.nstr(2 * mp.sqrt(2) * pi, 10))

# ---- brute-force checks of the intermediate inequalities (b = 1 w.l.o.g. after scaling y) ----
print("\nGrid checks of the inequalities in the proof of Corollary C (b=1):")
rng = np.random.default_rng(0)


def colsum(alpha, y0, J=200000):
    j = np.arange(-J, J + 1)
    return ((alpha ** 2 + (y0 + j) ** 2) ** -1.5).sum()


worst = {}
for a in [1.0, 2.0, 4.0, 16.0, 64.0, 1000.0]:
    for _ in range(300):
        x1 = rng.uniform(-0.5, 0.5)
        x2 = rng.uniform(-0.5, 0.5)
        al = a * abs(x1)
        # (L) lower bound used for S: if alpha >= b: sum_j f >= 1/(b alpha^2)
        if al >= 1:
            v = colsum(al, x2) * al ** 2
            worst["low(alpha>=b): sum*alpha^2 (>=1)"] = min(worst.get("low(alpha>=b): sum*alpha^2 (>=1)", 9), v)
        # (U1) n1 != 0 columns: total (a^2/pi^2) sum <= 16/3
        tot = 0.0
        for n1 in range(1, 60):
            for sg in (1, -1):
                tot += colsum(a * abs(x1 + sg * n1), x2, J=3000)
        tot *= a * a / np.pi ** 2
        worst["U1: (a^2b^2/pi^2) sum_{n1!=0} / (16b/3) (<=1)"] = max(worst.get("U1: (a^2b^2/pi^2) sum_{n1!=0} / (16b/3) (<=1)", 0), tot / (16 / 3))
        # (U2) n1 = 0, j != 0: <= 1.949 a^2/b always; <= 3b/(pi^2 x1^2) if |x1| >= b/a
        j = np.arange(-200000, 200001)
        j = j[j != 0]
        s0 = ((al ** 2 + (x2 + j) ** 2) ** -1.5).sum() * a * a / np.pi ** 2
        worst["U2a: s0/(1.949 a^2) (<=1)"] = max(worst.get("U2a: s0/(1.949 a^2) (<=1)", 0), s0 / (1.949 * a * a))
        if al >= 1:
            worst["U2b: s0/(3/(pi^2 x1^2)) (<=1)"] = max(worst.get("U2b: s0/(3/(pi^2 x1^2)) (<=1)", 0), s0 / (3 / (np.pi ** 2 * x1 ** 2)))
for k, v in worst.items():
    print(f"  {k}: worst = {v:.5f}")
