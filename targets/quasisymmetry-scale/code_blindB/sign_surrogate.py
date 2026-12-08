"""Surrogate test of the sign mechanism of Theorem W (evidence only; far from the proof's parameter regime).

u = T_n[f_N],  f(t) = i t^k S~_k(rho t/eps),  S~_k(zeta) = prod_{m<k} Phi(e^{i m pi/k} zeta),  Phi(w) = erf(-i K sinh(w/2)).
On the disc |zeta| <= rho < 3pi/2 the entire function Phi already satisfies |Phi - sgn Im w| <= 2 beta_K / cosh(Re w/2)
on pi/2 <= |Im w| (the Cauchy-transform correction of Lemma J is not needed there).
T_n[p](z) = 2 Re sum_j p_j z^j F_{n,j}(xi)  (p_0 = 0), F_{n,j} = 2F1(-n, n+1; 1+j; xi), xi = sin^2(theta/2), z = tan(theta/2) e^{i phi}.
Reports, on a polar grid of B(n, c/n): max of u*rho/eps over grid points off the closed strips, the background there,
the area fraction of {u > 0}, and the area fraction of the strips.
Usage: python3 sign_surrogate.py k n K rho c1 [c2 ...]
"""
import sys
import time
import numpy as np
import mpmath as mp

k = int(sys.argv[1]); n = int(sys.argv[2]); K = mp.mpf(sys.argv[3]); rho = mp.mpf(sys.argv[4])
cs = [float(a) for a in sys.argv[5:]]
mp.mp.dps = 60
t0 = time.time()

# --- Taylor coefficients of S~_k by a DFT on the circle |zeta| = Rc ---
Rc = mp.mpf(3) if rho < 3 else rho + mp.mpf("0.5")
M = 2048
def Sk(zeta):
    val = mp.mpc(1)
    for m in range(k):
        w = mp.expjpi(mp.mpf(m) / k) * zeta
        val *= mp.erf(-1j * K * mp.sinh(w / 2))
    return val
samples = [Sk(Rc * mp.expjpi(mp.mpf(2 * m) / M)) for m in range(M)]
maxcirc = max(abs(s) for s in samples)
Nmax = min(n - k, 1500)
# sigma_j = (1/M) sum_m S(Rc w^m) w^{-jm} Rc^{-j}; computed by Horner-free direct sums with complex doubles of mp
# use mp for accuracy; vectorize over m via repeated multiplication
sig = []
rot = [mp.expjpi(-mp.mpf(2 * m) / M) for m in range(M)]
cur = list(samples)
for j in range(Nmax + 1):
    sig.append(mp.fsum(cur) / M / Rc**j)
    cur = [c_ * r_ for c_, r_ in zip(cur, rot)]
absrho = [abs(s) * rho**j for j, s in enumerate(sig)]
peak = max(absrho)
# truncation degree: last j with |sigma_j| rho^j > 1e-30 * peak, plus margin
N = max(j for j, a in enumerate(absrho) if a > mp.mpf(10) ** (-30) * peak) + 10
N = min(N, Nmax)
print(f"k={k} n={n} K={K} rho={rho}: max|S~| on |zeta|={Rc}: {mp.nstr(maxcirc,3)};  max_j |sigma_j| rho^j = {mp.nstr(peak,3)};"
      f"  truncation N={N} (poly degree N+k={N+k} <= n), tail ratio at N: {mp.nstr(absrho[N]/peak,3)};  {time.time()-t0:.1f}s", flush=True)
beta = float(mp.exp(-K**2 / 2) / (mp.sqrt(2 * mp.pi) * K))

def Fnj_list(xi, jmax):
    """F_{n,j}(xi) for j = 0..jmax (mp)."""
    out = []
    for j in range(jmax + 1):
        term = mp.mpf(1); s = mp.mpf(1); m = 0
        while True:
            term *= (m - n) * (m + n + 1) * xi / ((m + 1) * (m + 1 + j))
            s += term; m += 1
            if abs(term) < mp.mpf(10) ** (-45) or m >= n:
                break
        out.append(s)
    return out

NR, NPHI = 36, 720
phis = 2 * np.pi * np.arange(NPHI) / NPHI
for c in cs:
    t1 = time.time()
    r = mp.mpf(c) / n
    eps = mp.tan(r / 2)
    maxU_off = -np.inf; argmax = None; area_pos = 0.0; area_strip = 0.0; area_tot = 0.0; worst_rel = 0.0
    for i in range(NR):
        th = (i + mp.mpf("0.5")) / NR * r
        zabs = mp.tan(th / 2); xi = mp.sin(th / 2) ** 2
        F = Fnj_list(xi, N + k)
        # b_j: coefficient of e^{i (j+k) phi} in sum p z^.. F ;  p_{j+k} = i sigma_j (rho/eps)^j
        b = [1j * sig[j] * (rho / eps) ** j * zabs ** (j + k) * F[j + k] for j in range(N + 1)]
        # fold into NPHI bins by frequency (j+k) mod NPHI, in mp, then split hi/lo and FFT
        bins = [mp.mpc(0)] * NPHI
        for j, bj in enumerate(b):
            bins[(j + k) % NPHI] += bj
        hi = np.array([complex(x) for x in bins]); lo = np.array([complex(x - complex(x)) for x in bins])
        S_phi = (np.fft.ifft(hi) + np.fft.ifft(lo)) * NPHI   # sum_q bins_q e^{2 pi i q l / NPHI}
        u = 2 * S_phi.real
        U = u * float(rho / eps)
        zeta = float(rho * zabs / eps) * np.exp(1j * phis)
        dists = np.array([np.abs((np.exp(1j * m * np.pi / k) * zeta).imag) for m in range(k)])
        off = np.all(dists > np.pi / 2, axis=0)
        bg = -2 * float(F[k]) * float(zabs) ** k * np.abs(np.sin(k * phis)) * float(rho / eps)  # background * rho/eps
        wgt = float(mp.sin(th))
        area_tot += wgt * NPHI; area_pos += wgt * np.sum(u > 0); area_strip += wgt * np.sum(~off)
        if np.any(off):
            j_ = np.argmax(np.where(off, U, -np.inf))
            if U[j_] > maxU_off:
                maxU_off = U[j_]; argmax = (float(n * th), float(phis[j_]), float(bg[j_]))
            worst_rel = max(worst_rel, np.max(np.abs(U[off] - bg[off]) / np.abs(bg[off])))
    print(f"  c={c:5.2f}: max over off-strip grid pts of u*rho/eps = {maxU_off:+.4e} at (n*theta, phi)=({argmax[0]:.3f},{argmax[1]:.3f}) "
          f"[background there {argmax[2]:+.4e}];  max |u-bg|/|bg| off strip = {worst_rel:.2e};  "
          f"fraction(u>0) = {area_pos/area_tot:.4f};  fraction(strips) = {area_strip/area_tot:.4f};  {time.time()-t1:.1f}s", flush=True)
