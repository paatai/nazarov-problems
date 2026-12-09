"""Numerical sanity checks for the paper "Almost periodicity at the centre from
almost periodicity on the circle".

Run:  OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 checks.py > checks_out.txt

Sections (paper references in brackets):
  1. Convolution identity, squares versus moduli          [Cor. 2.2, Sec. 1.4]
  2. The squares identity for a limit-periodic sequence    [Cor. 2.2]
  3. Harmonic family: diagonal versus two-point limits     [Remark 4.3]
  4. Theorem B: the choice (6.2) of mu_l for Phi(t)=t/log(e+t), and the
     construction for Phi(t)=sqrt(t) on a grid             [proof of Thm. B]
  5. Exact integer check of the counting bound             [proof of Thm. B]
  6. The Nevanlinna example phi_l = exp(2lz/(1-z))         [Prop. 6.1]
  7. The functions psi_l of Remark 5.1                     [Remark 5.1]
All checks are illustrations; the paper's proofs do not depend on them.
"""

import math

import mpmath
import numpy as np

np.set_printoptions(precision=6)


def header(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def nu2(k):
    """2-adic valuation of a nonzero integer."""
    k = abs(int(k))
    v = 0
    while k % 2 == 0:
        k //= 2
        v += 1
    return v


# ---------------------------------------------------------------------------
header("1. Convolution identity M_k(a_k b_{h-k}) = sum_l c_l(a) c_l(b) e^{ihl}")
rng = np.random.default_rng(20261208)
lam = np.array([0.3, 1.1, 2.0, -0.7, math.sqrt(2.0), 2.9])
ca = rng.normal(size=6) + 1j * rng.normal(size=6)
cb = rng.normal(size=6) + 1j * rng.normal(size=6)
K = 200000
k = np.arange(-K, K + 1)


def trig(coef, h=0, sign=1):
    """Evaluate sum_j coef_j exp(i lam_j (h + sign*k)) on the window k in [-K, K]."""
    return (coef[None, :] * np.exp(1j * np.outer(h + sign * k, lam))).sum(axis=1)


a = trig(ca)
print(f"trigonometric polynomials with {len(lam)} frequencies, K = {K}")
print(" h   |M_K(a_k b_{h-k}) - sum c(a)c(b)e^{ihl}|   |M_K(a_k a_{h-k}) - sum c(a)^2 e^{ihl}|")
for h in [0, 1, 5, -3]:
    b_ref = trig(cb, h=h, sign=-1)
    a_ref = trig(ca, h=h, sign=-1)
    lhs_ab = np.mean(a * b_ref)
    lhs_aa = np.mean(a * a_ref)
    rhs_ab = np.sum(ca * cb * np.exp(1j * h * lam))
    rhs_aa = np.sum(ca ** 2 * np.exp(1j * h * lam))
    print(f"{h:3d}   {abs(lhs_ab - rhs_ab):.3e}                              {abs(lhs_aa - rhs_aa):.3e}")
print("squares versus moduli (h = 1): the conjugate-free product sees c^2, the")
print("correlation M_k(a_{k+h} conj(a_k)) sees |c|^2:")
h = 1
a_shift = trig(ca, h=h, sign=1)
corr = np.mean(a_shift * np.conj(a))
print(f"  M_K(a_(k+1) conj a_k)      = {corr:.6f}")
print(f"  sum |c|^2 e^(i l)          = {np.sum(abs(ca) ** 2 * np.exp(1j * lam)):.6f}")
print(f"  M_K(a_k a_(1-k))           = {np.mean(a * trig(ca, h=1, sign=-1)):.6f}")
print(f"  sum c^2 e^(i l)            = {np.sum(ca ** 2 * np.exp(1j * lam)):.6f}")

# ---------------------------------------------------------------------------
header("2. Squares identity for a limit-periodic sequence a_k = e^{ik t0} u_k")
# u_k = sum_l q^l 1[k = 2^{l-1} mod 2^l] for k != 0, u_0 = 0 (cf. Prop. 6.1).
# Truncating at l <= Lmax gives a 2^Lmax-periodic sequence U with sup|u - U| <= q^(Lmax+1)/(1-q).
q, Lmax, t0 = 0.3, 14, 0.7317
period = 2 ** Lmax
U = np.zeros(period)
for l in range(1, Lmax + 1):
    U[(np.arange(period) % 2 ** l) == 2 ** (l - 1)] += q ** l
cU = np.fft.fft(U) / period  # c at frequency 2 pi p / period equals cU[p]
freqs = 2 * np.pi * np.arange(period) / period


def u_seq(kk):
    out = np.zeros(kk.shape)
    nz = kk != 0
    absk = np.abs(kk[nz])
    v = np.log2(absk & -absk).astype(np.int64)  # lowest set bit gives the 2-adic valuation
    out[nz] = q ** (v + 1)
    return out


assert all(int(np.log2(x & -x)) == nu2(x) for x in [1, 2, 3, 12, 40, 96, 1024, 1023])


K2 = 2 ** 20
kk = np.arange(-K2, K2 + 1)
u = u_seq(kk)
aa = np.exp(1j * kk * t0) * u
tail = q ** (Lmax + 1) / (1 - q)
print(f"q = {q}, truncation level {Lmax} (sup-norm tail <= {tail:.2e}), window K = {K2}")
for h in [0, 1, 2, 7]:
    ref = np.exp(1j * (h - kk) * t0) * u_seq(h - kk)
    lhs = np.mean(aa * ref)
    rhs = np.sum(cU ** 2 * np.exp(1j * h * (freqs + t0)))
    print(f"h = {h}:  M_K(a_k a_(h-k)) = {lhs:.8f}   sum c^2 e^(ihl) = {rhs:.8f}   diff = {abs(lhs - rhs):.2e}")

# ---------------------------------------------------------------------------
header("3. Harmonic family g_k = z^k (k >= 0), conj(z)^|k| (k < 0)  [Remark 4.3]")
# Boundary sequences (zeta^k)_k; c_h(zeta) = zeta^h; diagonal Poisson integral of c_h at z
# is z^h for h >= 0, while the actual limit of G_{K,h}(z) is 0.
N = 4096
theta = 2 * np.pi * np.arange(N) / N
zeta = np.exp(1j * theta)
Kh = 400
ks = np.arange(-Kh, Kh + 1)
h = -1
c = np.mean(zeta[None, :] ** ks[:, None] * zeta[None, :] ** (h - ks[:, None]), axis=0)
coef = np.fft.fft(c) / N  # coef[j] = int c conj(zeta)^j dm
print(f"c_(-1)(zeta) = M_k(zeta^k zeta^(-1-k)): Fourier coefficient at -1 = {coef[-1]:.6f} (should be 1)")
z = 0.5 + 0.2j


def g(kv, zz):
    return zz ** kv if kv >= 0 else np.conj(zz) ** (-kv)


for Kz in [10, 100, 1000]:
    for h in [1, 2]:
        G = np.mean([g(kv, z) * g(h - kv, z) for kv in range(-Kz, Kz + 1)])
        print(f"K = {Kz:5d}, h = {h}:  G_(K,h)(z) = {G:.6f}   diagonal value z^h = {z ** h:.6f}")

# ---------------------------------------------------------------------------
header("4a. Theorem B: mu_l for Phi(t) = t/log(e+t)  (inequality (6.2))")
mpmath.mp.dps = 50
for s_label, beta in [("s = 0", mpmath.mpf(1)), ("s = log 2", 1 + mpmath.log(2))]:
    total = mpmath.mpf(0)
    print(s_label)
    for l in range(1, 13):
        mu = min(mpmath.mpf(4) ** (-l), 2 * beta * l / (mpmath.e ** (2 * beta * l * 2 ** l) - mpmath.e))
        t = 2 * beta * l / mu
        term = mu * t / mpmath.log(mpmath.e + t)
        total += term
        if l <= 4 or l == 12:
            print(f"  l = {l:2d}: mu_l = {mpmath.nstr(mu, 6)},  mu_l*Phi(2 beta l/mu_l) = {mpmath.nstr(term, 8)},"
                  f"  2^-l = {mpmath.nstr(mpmath.mpf(2) ** (-l), 8)}")
    print(f"  sum over l <= 12 = {mpmath.nstr(total, 10)}  (<= 1)")

header("4b. Theorem B construction for Phi(t) = sqrt(t), l <= 3, grid 2^20")
Ngrid = 2 ** 20
th = 2 * np.pi * np.arange(Ngrid) / Ngrid


def smooth_step(x):
    x = np.clip(x, 0.0, 1.0)
    f = np.where(x > 0, np.exp(-1.0 / np.maximum(x, 1e-300)), 0.0)
    g2 = np.where(x < 1, np.exp(-1.0 / np.maximum(1 - x, 1e-300)), 0.0)
    return f / (f + g2)


for s, s_label in [(0.0, "s = 0"), (math.log(2.0), "s = log 2")]:
    beta = 1 + s
    print(s_label)
    logsup = np.full(Ngrid, -np.inf)
    centre = []
    off_arc_err = 0.0
    bound = 0.0
    for l in range(1, 4):
        mu = 4.0 ** (-l) / (2 * beta * l)  # sqrt(2 beta l mu) = 2^-l
        a0, a1 = 2 * np.pi * 2.0 ** (-l), 2 * np.pi * (2.0 ** (-l) + mu)
        L = a1 - a0
        x = (th - a0) / L
        chi = np.where((x >= 0) & (x <= 1),
                       smooth_step(4 * x) * smooth_step(4 * (1 - x)), 0.0)
        cl = beta * l / chi.mean()
        hl = -l + cl * chi
        hh = np.fft.fft(hl) / Ngrid
        hh_an = hh.copy()
        hh_an[Ngrid // 2:] = 0.0
        hh_an[1:Ngrid // 2] *= 2.0
        F = np.fft.ifft(hh_an) * Ngrid  # boundary values of F_l
        off = (x < 0) | (x > 1)
        off_arc_err = max(off_arc_err, np.max(np.abs(np.exp(F[off].real) - np.exp(-l))))
        centre.append(np.exp(hh[0].real))
        logsup = np.maximum(logsup, F.real)
        bound += mu * math.sqrt(2 * beta * l / mu)
        print(f"  l = {l}: mu_l = {mu:.6f}, int chi_l dm / mu_l = {chi.mean() / mu:.4f},"
              f" phi_l(0) = {centre[-1]:.6f} (expected e^(ls) = {math.exp(l * s):.6f}),"
              f" max h_l = {hl.max():.1f} <= 2 beta l/mu_l = {2 * beta * l / mu:.1f}")
    integral = np.mean(np.sqrt(np.maximum(logsup, 0.0)))
    print(f"  max over l and off J_l of ||phi_l| - e^-l| = {off_arc_err:.2e}")
    print(f"  int Phi(log+ max_(l<=3) |phi_l|) dm = {integral:.6f} <= Phi(0) + sum mu_l Phi(2 beta l/mu_l)"
          f" = {bound:.6f}")

# ---------------------------------------------------------------------------
header("5. Counting bound  sum_{k=1}^K 2^(nu(k)+1) >= (log2 K - 3) K")
Kmax = 2 ** 18
kv = np.arange(1, Kmax + 1)
nu = np.zeros(Kmax, dtype=np.int64)
tmp = kv.copy()
while True:
    even = (tmp % 2 == 0)
    if not even.any():
        break
    nu[even] += 1
    tmp[even] //= 2
csum = np.cumsum(2 ** (nu + 1))
viol = np.sum(csum[1:] < (np.log2(kv[1:]) - 3) * kv[1:])
big = kv >= 16
ratio = csum[big] / (kv[big] * (np.log2(kv[big]) - 3))
print(f"K = 2..{Kmax}: violations = {viol}; min over K >= 16 of sum/((log2 K - 3)K) = {ratio.min():.4f}")
for KK in [16, 1024, 2 ** 18]:
    print(f"  K = {KK:6d}: sum = {csum[KK - 1]},  (log2 K - 3) K = {(math.log2(KK) - 3) * KK:.0f}")

# ---------------------------------------------------------------------------
header("6. Nevanlinna example phi_l(z) = exp(2 l z/(1-z))  [Prop. 6.1]")
Nn = 200000
tt = 2 * np.pi * (np.arange(Nn) + 0.5) / Nn
zz = np.exp(1j * tt)
for l in [1, 2, 3]:
    val = np.exp(2 * l * zz / (1 - zz))
    print(f"l = {l}: phi_l(0) = {np.exp(0):.1f}, max over zeta != 1 of ||phi_l(zeta)| - e^-l| ="
          f" {np.max(np.abs(np.abs(val) - math.exp(-l))):.2e}")
    for r in [0.9, 0.99, 0.999]:
        w = r * zz
        logabs = (2 * l * w / (1 - w)).real
        print(f"      r = {r}: int log+|phi_l(r zeta)| dm = {np.mean(np.maximum(logabs, 0)):.6f} (<= l),"
              f" int log|phi_l(r zeta)| dm = {np.mean(logabs):.6f} (= log|phi_l(0)| = 0)")
    print(f"      boundary: int log|phi_l^*| dm = {-l} < 0 = log|phi_l(0)|, so Jensen fails in N")

# ---------------------------------------------------------------------------
header("7. psi_l(z) = ((1 + conj(w_l) z)/2)^(l^4), w_l = e^(i/l)  [Remark 5.1]")
for l in [1, 2, 3, 4, 6, 8]:
    wl = np.exp(1j / l)
    Nl = l ** 4

    def psi(zv):
        return ((1 + np.conj(wl) * zv) / 2) ** Nl

    pts = {"zeta=1": 1.0, "zeta=e^(0.5i)": np.exp(0.5j), "zeta=e^(2i)": np.exp(2j), "zeta=w_l": wl}
    vals = ", ".join(f"|psi({kname})| = {abs(psi(v)):.3e}" for kname, v in pts.items())
    print(f"l = {l}: {vals}, psi(0) = 2^-{Nl}")
print("bound at zeta = 1: |psi_l(1)| = cos(1/(2l))^(l^4) <= exp(-l^2/8):")
for l in [2, 4, 8, 16]:
    print(f"  l = {l:2d}: {math.cos(1 / (2 * l)) ** (l ** 4):.3e} <= {math.exp(-l * l / 8):.3e}")
