# Curated by Paata Ivanisvili
# Audit test 7: Lemma 4 (i) of constructor_A.md.  F(theta) = (sin(l theta/2)/(l sin(theta/2)))^2, T = 1 - F^2.
#  - F >= 0, F <= 1/2 for pi/l <= |theta| <= pi,  F <= (pi/(l theta))^2,  1 - F >= l^2 theta^2/(4 pi^2) for |theta| <= pi/l
#  - l * (-(1/2 pi) int log T)  bounded
#  - the outer polynomial Q (|Q|^2 = T) from the zeros of z^{2l-2} T(z): degree 2l-2, no zeros in |z|<1, Q_1 = Q/Q(0):
#    Q_1(1) = 0, max_{|z|=1}|Q_1| = exp(c_l/l); compared with the optimal value sec(pi/(2(k+1)))^{k+1}, k = 2l-2.
import math
import numpy as np
import mpmath as mp

print("Curated by Paata Ivanisvili")
print("Audit test 7: the polynomial Q_1 of Lemma 4 (i)")


def F(l, th):
    return (np.sin(l * th / 2) / (l * np.sin(th / 2))) ** 2


w1 = w2 = w3 = 1e9
for l in list(range(2, 60)) + [100, 300, 1000]:
    th = np.linspace(math.pi / l, math.pi, 200001)
    w1 = min(w1, float(np.min(0.5 - F(l, th))))
    w2 = min(w2, float(np.min((math.pi / (l * th)) ** 2 - F(l, th))))
    th = np.linspace(1e-6 * math.pi / l, math.pi / l, 200001)
    w3 = min(w3, float(np.min((1 - F(l, th)) / (l * l * th * th / (4 * math.pi ** 2)))))
print("min of 1/2-F on [pi/l,pi]: %.3g;  min of (pi/(l th))^2-F: %.3g;  min of (1-F)/(l^2 th^2/(4 pi^2)) on (0,pi/l]: %.4f  (claims: >=0, >=0, >=1), l=2..1000" % (w1, w2, w3))

mp.mp.dps = 40
for l in (2, 3, 4, 6, 8, 12, 16):
    # mean of log T with the logarithmic singularity at 0 split off
    def f(t):
        with mp.workdps(160):              # 1-F^2 ~ c t^2 near 0: enough digits for the nodes next to the singularity
            return mp.log(1 - (mp.sin(l * t / 2) / (l * mp.sin(t / 2))) ** 4)
    zeros = [2 * mp.pi * k / l for k in range(1, l // 2 + 1)]
    val = mp.quad(f, [0] + zeros + ([mp.pi] if zeros[-1] < mp.pi else [])) / mp.pi       # = (1/2pi) int_{-pi}^{pi} log T
    # Laurent coefficients of F^2 and of T
    c = [mp.mpf(l - abs(j)) / l ** 2 for j in range(-(l - 1), l)]
    c2 = [mp.mpf(0)] * (4 * l - 3)
    for i, a in enumerate(c):
        for j, b in enumerate(c):
            c2[i + j] += a * b
    t = [-x for x in c2]
    t[2 * l - 2] += 1
    r = mp.polyroots(t[::-1], maxsteps=1000, extraprec=600, error=False)
    r = sorted(r, key=lambda z: abs(z))
    out = [z for z in r if abs(z) > 1 + mp.mpf(10) ** -12]
    on = [z for z in r if abs(abs(z) - 1) <= mp.mpf(10) ** -12]
    zs = out + [mp.mpf(1)] * (len(on) // 2)
    assert len(zs) == 2 * l - 2 and all(abs(z - 1) < 1e-10 for z in on)
    # Q_1(z) = prod (1 - z/z_j)
    M = 0
    for k in range(4000):
        z = mp.expjpi(2 * mp.mpf(k) / 4000)
        p = mp.mpf(1)
        for zz in zs:
            p *= (1 - z / zz)
        M = max(M, abs(p))
    k = 2 * l - 2
    print("l=%2d  l*(-mean log T)=%.4f   zeros of Q: %d outside, %d at 1   l*log max|Q_1|=%.4f (= half of it: %.4f)   optimal polynomial of the same degree: %.4f"
          % (l, -val * l, len(out), len(on) // 2, l * mp.log(M), -val * l / 2, l * (k + 1) * mp.log(1 / mp.cos(mp.pi / (2 * (k + 1))))))
