"""Hostile audit B: Lemma B1 (multipliers), independent check.

m_k(lam) = sqrt(1-lam^2) - sin(k arccos lam)/(k lam). Claims, for 0 < lam <= 1/2:
  k = 0 mod 4, k != 0:      m_k >= c0 = sqrt3/2 - 1/3
  k = 2 mod 4, |k| >= 6:     m_k >= (16/pi^2) lam^2
  m_{+-2} = 0;  m_k = (cos b/sin b) mu_k(pi/2 - b) with mu_k(a) = cos a - sin(k a)/(k sin a)  [ANRSY p.101/103]
We scan in beta = arcsin(lam) on a dense grid (uniform + geometric near 0), all even k <= KMAX, and refine the minimiser
with mpmath. Also checks the B1(c) integral formula by quadrature on a few (k, lam).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
KMAX = 20000
# double precision loses m_k (~ lam^2) to cancellation for lam < 1e-3; small lam is checked with mpmath below
betas = np.unique(np.concatenate([np.geomspace(1e-3, np.pi / 6, 6000), np.linspace(1e-3, np.pi / 6, 6000)]))
lams = np.sin(betas)


def m(lam, k):
    return np.sqrt(1 - lam ** 2) - np.sin(k * np.arccos(lam)) / (k * lam)


best2, best0 = (np.inf, None, None), (np.inf, None, None)
for k in range(4, KMAX + 1, 2):
    mk = m(lams, k)
    if k % 4 == 2:
        r = mk / (16 * lams ** 2 / np.pi ** 2)
        i = np.argmin(r)
        if r[i] < best2[0]:
            best2 = (r[i], k, lams[i])
    else:
        r = mk / (np.sqrt(3) / 2 - 1 / 3)
        i = np.argmin(r)
        if r[i] < best0[0]:
            best0 = (r[i], k, lams[i])
print(f"grid: {len(lams)} lambda values in (0, 1/2], even k in [4, {KMAX}]")
print(f"  min m_k/(16 lam^2/pi^2), k=2 mod 4, k>=6 : {best2[0]:.6f} at k={best2[1]}, lam={best2[2]:.6g}")
print(f"  min m_k/(sqrt3/2-1/3),   k=0 mod 4      : {best0[0]:.6f} at k={best0[1]}, lam={best0[2]:.6g}")

# refine minimisers with mpmath
def mmp(lam, k):
    lam = mp.mpf(lam)
    return mp.sqrt(1 - lam ** 2) - mp.sin(k * mp.acos(lam)) / (k * lam)

for (val, k, lam0), tag, scale in [(best2, "k=2 mod 4", lambda l: 16 * l ** 2 / mp.pi ** 2),
                                    (best0, "k=0 mod 4", lambda l: mp.sqrt(3) / 2 - mp.mpf(1) / 3)]:
    f = lambda l: mmp(l, k) / scale(mp.mpf(l))
    lo, hi = max(1e-7, lam0 * 0.9), min(0.5, lam0 * 1.1 + 1e-9)
    xs = [lo + (hi - lo) * j / 400 for j in range(401)]
    vals = [f(x) for x in xs]
    j = int(np.argmin([float(v) for v in vals]))
    print(f"  refined ({tag}, k={k}): min ratio {mp.nstr(vals[j], 10)} at lam={mp.nstr(xs[j], 8)}")

# small lambda in mpmath: lam in [1e-8, 1e-3], k = 2 mod 4 up to 202 (for larger k and lam <= 1e-3, k beta <= pi
# and the analytic bound m_k >= (k^2-4) beta^2/(2 pi^2) gives ratio >= (k^2-4)/32 >> 1)
worst_small = (mp.inf, None, None)
for k in range(6, 203, 4):
    for j in range(61):
        lam = mp.mpf(10) ** (-8 + 5 * mp.mpf(j) / 60)
        r = mmp(lam, k) / (16 * lam ** 2 / mp.pi ** 2)
        if r < worst_small[0]:
            worst_small = (r, k, lam)
print(f"  mpmath, lam in [1e-8,1e-3], k=2 mod 4 in [6,202]: min ratio {mp.nstr(worst_small[0], 10)} at k={worst_small[1]},"
      f" lam={mp.nstr(worst_small[2], 4)}")
# small-lambda limit for k = 2 mod 4: m_k/lam^2 -> (k^2-4)/6 ; worst is k = 6: 16/3 vs 16/pi^2
print("  limit lam->0 of m_6/lam^2 = 16/3 =", 16 / 3, "; ratio to 16/pi^2:", (16 / 3) / (16 / np.pi ** 2))
print("  at lam = 1/2 (beta = pi/6): m_6 =", m(0.5, 6), " 16/pi^2 * 1/4 =", 4 / np.pi ** 2)

# identity with ANRSY's mu_k
err = 0.0
for k in range(2, 200, 2):
    for b in [1e-3, 0.1, 0.3, np.pi / 6]:
        a = np.pi / 2 - b
        mu = np.cos(a) - np.sin(k * a) / (k * np.sin(a))
        err = max(err, abs(np.cos(b) / np.sin(b) * mu - m(np.sin(b), k)))
print("  max |(cos b/sin b) mu_k(pi/2-b) - m_k(sin b)| over k<200, 4 betas:", f"{err:.2e}")
print("  m_2 at lam in {0.01,0.2,0.5}:", [float(m(l, 2)) for l in (0.01, 0.2, 0.5)])

# B1(c): (1/2) int_0^1 2 cos(k arccos(lam v))/sqrt(1-lam^2 v^2) dv == -sin(k arccos lam)/(k lam)
mx = 0
for k in (4, 6, 10, 30):
    for lam in (0.5, 0.2, 0.01):
        I = mp.quad(lambda v: mp.cos(k * mp.acos(lam * v)) / mp.sqrt(1 - lam ** 2 * v ** 2), [0, 1])
        mx = max(mx, abs(I + mp.sin(k * mp.acos(lam)) / (k * lam)))
print("  B1(c) integral formula, max error over k in {4,6,10,30}, lam in {0.5,0.2,0.01}:", mp.nstr(mx, 3))
