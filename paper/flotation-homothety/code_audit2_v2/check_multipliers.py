"""Paper audit 2 (v2): independent checks of Lemma 5.4 (multipliers) and of the lambda-range arithmetic.
m_k(lam) = sqrt(1-lam^2) - sin(k arccos lam)/(k lam), k even, k != 0.
Checks on a fine grid of lam in (0, 1/2] and |k| <= 4000:
  (i)  m_k = cos b + (-1)^{k/2} sin(kb)/(k sin b), b = arcsin lam, and m_k = cot b * mu_k(pi/2 - b);
  (ii) min over k = 0 mod 4 of m_k  vs  sqrt(3)/2 - 1/3;
  (iii) min over k = 2 mod 4, |k| >= 6 of m_k/lam^2  vs  16/pi^2;
  (iv) mpmath spot values near the worst cases.
"""
import numpy as np, mpmath as mp
lam = np.concatenate([np.linspace(1e-4, 0.5, 20001), np.geomspace(1e-6, 1e-4, 200)])
b = np.arcsin(lam)
ks = np.arange(2, 4002, 2)
worst0 = (np.inf, None, None); worst2 = (np.inf, None, None); maxdev = 0.0; maxdev_mu = 0.0
for k in ks:
    m = np.sqrt(1 - lam**2) - np.sin(k*np.arccos(lam))/(k*lam)
    m_alt = np.cos(b) + (-1)**(k//2)*np.sin(k*b)/(k*np.sin(b))
    al = np.pi/2 - b
    mu = np.cos(al) - np.sin(k*al)/(k*np.sin(al))
    maxdev = max(maxdev, np.max(np.abs(m - m_alt)))
    maxdev_mu = max(maxdev_mu, np.max(np.abs(m - mu/np.tan(b))))
    if k % 4 == 0:
        i = np.argmin(m)
        if m[i] < worst0[0]: worst0 = (m[i], k, lam[i])
    elif k >= 6:
        # cancellation-free form of Lemma 5.4(b): m_k = (b/sin b)[sinc(2b) - sinc(kb)]
        def sinc_m1(x):  # sinc(x) - 1, accurate for small x
            out = np.empty_like(x); sm = np.abs(x) < 1e-2; xs = x[sm]
            out[sm] = -xs**2/6 + xs**4/120 - xs**6/5040 + xs**8/362880
            out[~sm] = np.sin(x[~sm])/x[~sm] - 1; return out
        ms = (b/np.sin(b))*(sinc_m1(2*b) - sinc_m1(k*b))
        r = ms/lam**2; i = np.argmin(r)
        if r[i] < worst2[0]: worst2 = (r[i], k, lam[i])
print(f"(i)  max |m_k - (cos b + (-1)^(k/2) sin kb/(k sin b))| = {maxdev:.2e}")
print(f"     max |m_k - cot(b) mu_k(pi/2-b)|                  = {maxdev_mu:.2e}")
print(f"     m_2 at lam=0.3: {np.sqrt(1-.09) - np.sin(2*np.arccos(.3))/(2*.3):.2e}")
print(f"(ii) min_(k=0 mod 4, k<=4000, lam<=1/2) m_k = {worst0[0]:.6f} at k={worst0[1]}, lam={worst0[2]:.5f};"
      f" bound sqrt3/2-1/3 = {np.sqrt(3)/2-1/3:.6f}; OK={worst0[0] >= np.sqrt(3)/2-1/3}")
print(f"(iii) min_(k=2 mod 4, 6<=k<=4000, lam<=1/2) m_k/lam^2 = {worst2[0]:.6f} at k={worst2[1]}, lam={worst2[2]:.6f};"
      f" bound 16/pi^2 = {16/np.pi**2:.6f}; OK={worst2[0] >= 16/np.pi**2}")
# small-lam limit for k = 2 mod 4: m_k/lam^2 -> (k^2-4)/6 ; for k = 6: 32/6 = 5.333
mp.mp.dps = 40
def m_mp(k, l):
    l = mp.mpf(l); return mp.sqrt(1-l**2) - mp.sin(k*mp.acos(l))/(k*l)
print("(iv) mpmath: m_6/lam^2 at lam=1e-3:", mp.nstr(m_mp(6, '1e-3')/mp.mpf('1e-6'), 12), " limit (k^2-4)/6 =", 32/6)
for k, l in [(6, '0.5'), (10, '0.5'), (14, '0.5'), (4, '0.5'), (8, '0.5'), (12, '0.5'), (worst0[1], worst0[2]), (worst2[1], worst2[2])]:
    v = m_mp(k, l)
    print(f"     k={k:5d} lam={float(l):.6f}  m_k={mp.nstr(v, 12)}  m_k/lam^2={mp.nstr(v/mp.mpf(l)**2, 12)}")
# k = 2 mod 4 regime k*beta > pi: worst case m_k >= cos b - 1/(k sin b); check margin vs 16 lam^2/pi^2
print("(v) Prop 2.6(b) range: pi*(11/9)^2/25 =", np.pi*(11/9)**2/25, "< 0.188 < 0.2:", np.pi*(11/9)**2/25 < 0.188)
print("    23/50 = 1/2 - 1/25:", 23/50 == 0.5 - 1/25)
