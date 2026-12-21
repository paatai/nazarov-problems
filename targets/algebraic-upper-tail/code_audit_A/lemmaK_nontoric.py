"""Independent check (hostile audit A) of Lemma K_X and of the m=1 constant, on CP^1 with a metric that is
neither toric nor real analytic.

X = CP^1, L = O(1), real structure z -> conj(z) (RX = RP^1).  In the affine chart, |E|_h^2 = exp(-psi) with
    psi(z) = log(1+|z|^2) + eps*chi(z),
    chi(z) = B(|z-z1|^2/r1^2) + B(|z-conj(z1)|^2/r1^2) + B(|z-x2|^2/r2^2),   B(t) = exp(-1/(1-t)) (t<1), 0 (t>=1).
chi is C^infinity with compact support, real (chi(conj z) = chi(z)), not S^1-invariant and not real analytic, so the
monomials are NOT orthogonal; the Gram matrix of the Fubini-Study orthonormal monomials s_k is computed by quadrature
(Gauss-Legendre in cos(theta), FFT in the angle).  dv = omega = (1/pi) psi_{z zbar} dx dy, g = pi*g_omega = psi_{z zbar}|dz|^2.

Chart field at a real centre v (constructor_A.md (3.2)): P_v(w) = d^{-1/2} F(v+w/sqrt d) exp(-d H_v(v+w/sqrt d)/2),
H_v(z) = psi(v) + psi_x(v) (z - v)  (the real-coefficient affine holomorphic function with Re H_v = first-order Taylor
polynomial of psi at v).

Checks:
 (0) eps = 0: the Gram matrix is the identity (quadrature sanity).
 (1) E|P_v(0)|^2 -> 1 (normalisation of [KoL]).
 (2) diagonal at complex points: max_{|w|=rho} E|P_v(w)|^2 bounded in d; NEGATIVE CONTROL: with the unnormalised
     weight exp(-d psi(v)/2) the same maximum grows like exp(c sqrt(d) rho).
 (3) pseudo-covariance identity E P_v(w) P_v'(w') = E P_v(w) conj(P_v'(conj w')) (real structure), and the decay of
     G = max over |w|=|w'|=2 of max(|E P_v(w) conj P_v'(w')|, |E P_v(w) P_v'(w')|) in sqrt(d) * d_RX(v,v').
 (4) m=1 constant: Kac-Rice mean E N_d = (1/pi) int_R sqrt(d_x d_y log K(x,y)|_{y=x}) dx against (1/pi) length_g(RX) sqrt(d);
     NEGATIVE CONTROL: the same with length_{g_omega} = length_g / sqrt(pi) (ratio sqrt(pi)).
Run: OMP_NUM_THREADS=2 nice -n 10 python3 -B lemmaK_nontoric.py > lemmaK_nontoric_output.txt
"""
import numpy as np
from math import lgamma

EPS = 0.02
Z1, R1 = 0.4 + 0.5j, 0.6
X2, R2 = 1.3, 0.5
BUMPS = [(Z1, R1), (np.conj(Z1), R1), (X2 + 0j, R2)]


def B(t):
    out = np.zeros_like(t)
    m = t < 1
    out[m] = np.exp(-1.0 / (1.0 - t[m]))
    return out


def dB(t):
    out = np.zeros_like(t)
    m = t < 1
    out[m] = -np.exp(-1.0 / (1.0 - t[m])) / (1.0 - t[m]) ** 2
    return out


def d2B(t):
    out = np.zeros_like(t)
    m = t < 1
    u = 1.0 - t[m]
    out[m] = np.exp(-1.0 / u) * (1.0 / u ** 4 - 2.0 / u ** 3)
    return out


def chi(z):
    return sum(B(np.abs(z - c) ** 2 / r ** 2) for c, r in BUMPS)


def chi_zzbar(z):
    s = 0.0
    for c, r in BUMPS:
        q = np.abs(z - c) ** 2 / r ** 2
        s = s + (q * d2B(q) + dB(q)) / r ** 2
    return s


def chi_x_real(x):
    s = 0.0
    for c, r in BUMPS:
        q = np.abs(x - c) ** 2 / r ** 2
        s = s + dB(q) * 2.0 * (x - c.real) / r ** 2
    return s


def psi(z, eps):
    return np.log1p(np.abs(z) ** 2) + eps * chi(z)


def psi_zzbar(z, eps):
    return 1.0 / (1.0 + np.abs(z) ** 2) ** 2 + eps * chi_zzbar(z)


def psi_x_real(x, eps):
    return 2 * x / (1 + x * x) + eps * chi_x_real(x)


def log_snorm(d):
    k = np.arange(d + 1)
    return 0.5 * (np.log(d + 1) + lgamma(d + 1) - np.array([lgamma(i + 1) + lgamma(d - i + 1) for i in k]))


def gram(d, eps, nt=1600, nphi=2048):
    t, W = np.polynomial.legendre.leggauss(nt)
    phi = 2 * np.pi * np.arange(nphi) / nphi
    rad = np.sqrt((1 - t) / (1 + t))
    z = rad[:, None] * np.exp(1j * phi[None, :])
    w = np.exp(-d * eps * chi(z)) * psi_zzbar(z, eps) * (1 + np.abs(z) ** 2) ** 2
    wh = np.fft.fft(w, axis=1) / nphi
    k = np.arange(d + 1)
    la = log_snorm(d)[:, None] + k[:, None] * 0.5 * np.log((1 - t) / 2)[None, :] \
        + (d - k)[:, None] * 0.5 * np.log((1 + t) / 2)[None, :]
    a = np.exp(la)
    G = np.zeros((d + 1, d + 1))
    imag_max = np.max(np.abs(wh[:, :d + 1].imag))
    for mm in range(d + 1):
        v = 0.5 * np.sum(W[None, :] * a[:d + 1 - mm] * a[mm:] * wh[:, mm].real[None, :], axis=1)
        idx = np.arange(d + 1 - mm)
        G[idx, idx + mm] = v
        G[idx + mm, idx] = v
    return G, imag_max


class Kernel:
    def __init__(self, d, eps):
        self.d, self.eps = d, eps
        self.G, self.imag = gram(d, eps)
        self.L = np.linalg.cholesky(self.G)
        self.ls = log_snorm(d)
        self.k = np.arange(d + 1)

    def logvec(self, z):
        z = np.where(z == 0, 1e-300, z).astype(complex)
        lg = self.ls[None, :] + self.k[None, :] * np.log(z)[:, None]
        M = lg.real.max(axis=1)
        return np.exp(lg - M[:, None]), M

    def solve(self, V):
        y = np.linalg.solve(self.L, V.T)
        return np.linalg.solve(self.L.T, y)

    def log_cross(self, z, zp, conj=True):
        """log of E F(z) conj F(zp) (conj=True) or E F(z) F(zp) (conj=False), elementwise for arrays z, zp."""
        A, MA = self.logvec(z)
        Bv, MB = self.logvec(zp)
        Bv = np.conj(Bv) if conj else Bv
        S = np.sum(A * self.solve(Bv).T, axis=1)
        return MA + MB + np.log(S.astype(complex))

    def log_chart(self, v, w, vp, wp, conj=True, normalised=True):
        d, eps = self.d, self.eps
        z, zp = v + w / np.sqrt(d), vp + wp / np.sqrt(d)
        lk = self.log_cross(z, zp, conj)
        if normalised:
            H = psi(np.array([v + 0j]), eps)[0].real + psi_x_real(np.array([v]), eps)[0] * (z - v)
            Hp = psi(np.array([vp + 0j]), eps)[0].real + psi_x_real(np.array([vp]), eps)[0] * (zp - vp)
            Hp = np.conj(Hp) if conj else Hp
            wt = -0.5 * d * (H + Hp)
        else:
            wt = -0.5 * d * (psi(np.array([v + 0j]), eps)[0].real + psi(np.array([vp + 0j]), eps)[0].real)
        return lk + wt - np.log(d)

    def kac_rice_mean(self, n=20000):
        al = -np.pi / 2 + (np.arange(n) + 0.5) * np.pi / n
        x = np.tan(al)
        V, _ = self.logvec(x + 0j)
        V = V.real
        D = V * self.k[None, :] / x[:, None]
        SV, SD = self.solve(V).T, self.solve(D).T
        K, Kx, Kxy = np.sum(V * SV, 1), np.sum(D * SV, 1), np.sum(D * SD, 1)
        dens = np.sqrt(np.maximum(Kxy / K - (Kx / K) ** 2, 0)) / np.pi
        return float(np.sum(dens / np.cos(al) ** 2) * np.pi / n)


def length_g(eps, n=200000):
    al = -np.pi / 2 + (np.arange(n) + 0.5) * np.pi / n
    x = np.tan(al)
    return float(np.sum(np.sqrt(psi_zzbar(x + 0j, eps)) / np.cos(al) ** 2) * np.pi / n)


def dist_R(v, vp, eps, n=20001):
    x = np.linspace(v, vp, n)
    y = np.sqrt(psi_zzbar(x + 0j, eps))
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


def main():
    ds = [40, 80, 160, 320]
    gx, gy = np.meshgrid(np.linspace(-3, 3, 601), np.linspace(-3, 3, 601))
    zz = gx + 1j * gy
    curv = psi_zzbar(zz, EPS) * (1 + np.abs(zz) ** 2) ** 2
    print(f"# CP^1, O(1), psi = log(1+|z|^2) + eps*chi, eps = {EPS}; chi: three C^infty bumps (centres {Z1}, {np.conj(Z1)}, {X2})")
    print(f"# curvature ratio psi_zzbar/psi_zzbar^FS on |Re|,|Im|<=3: min {curv.min():.3f}, max {curv.max():.3f} (positive: admissible metric)")
    print(f"# max eps*chi on R: {EPS * chi(np.linspace(-3, 3, 6001) + 0j).max():.4f}")
    G0, _ = gram(80, 0.0)
    print(f"(0) eps=0, d=80: max |Gram - I| = {np.max(np.abs(G0 - np.eye(81))):.2e}")
    ell = length_g(EPS)
    print(f"length_g(RX) = {ell:.6f}  (Fubini-Study: pi = {np.pi:.6f}; ratio {ell / np.pi:.4f})")
    ang = np.exp(2j * np.pi * np.arange(48) / 48)
    centres = [0.0, 0.4, 1.3]
    pairs = [(0.2, 0.6), (0.2, 1.0), (0.4, 1.6), (-0.5, 1.3)]
    res = {}
    for d in ds:
        res[d] = Kernel(d, EPS)
        print(f"   d={d}: Gram built (max |imag FFT| {res[d].imag:.1e}, cond {np.linalg.cond(res[d].G):.2e})")
    print("\n(1)+(2) diagonal: E|P_v(0)|^2 and max_{|w|=rho} E|P_v(w)|^2, normalised / unnormalised (negative control)")
    for v in centres:
        print(f"  v = {v}")
        for d in ds:
            Kd = res[d]
            e0 = np.exp(Kd.log_chart(v, np.array([0j]), v, np.array([0j])).real)[0]
            row = []
            for rho in [1.0, 2.0, 3.0]:
                w = rho * ang
                nm = np.exp(Kd.log_chart(v, w, v, w).real.max())
                un = np.exp(Kd.log_chart(v, w, v, w, normalised=False).real.max())
                row.append(f"rho={rho:.0f}: {nm:8.3f} / {un:9.2e}")
            print(f"    d={d:4d}  E|P_v(0)|^2={e0:.4f}   " + "   ".join(row))
    print("\n(3) off-diagonal, rho=2 torus: identity check (exact because the Gram matrix is real, i.e. h is c_X-invariant)")
    print("    and decay; c_eff = -log(G)/(sqrt(d) d_RX), c_inc = -(log G(d) - log G(d_prev))/((sqrt d - sqrt d_prev) d_RX)")
    W, Wp = np.meshgrid(2.0 * ang, 2.0 * ang)
    W, Wp = W.ravel(), Wp.ravel()
    for v, vp in pairs:
        dist = dist_R(v, vp, EPS)
        line, gprev = [], None
        for d in ds:
            Kd = res[d]
            lc = Kd.log_chart(v, W, vp, Wp, conj=True)
            lp = Kd.log_chart(v, W, vp, Wp, conj=False)
            lpc = Kd.log_chart(v, W, vp, np.conj(Wp), conj=True)
            ident = np.max(np.abs(np.exp(lp - lpc) - 1))
            g = max(lc.real.max(), lp.real.max())
            inc = "" if gprev is None else f", c_inc={-(g - gprev[1]) / ((np.sqrt(d) - np.sqrt(gprev[0])) * dist):4.2f}"
            gprev = (d, g)
            line.append(f"d={d}: G={np.exp(g):.2e}, c_eff={-g / (np.sqrt(d) * dist):5.2f}{inc}, id.err={ident:.0e}")
        print(f"  v={v}, v'={vp}, d_RX={dist:.3f}:  " + "; ".join(line))
    print("\n(4) Kac-Rice mean vs (1/pi) length_g sqrt(d)  [negative control: length_{g_omega} = length_g/sqrt(pi)]")
    for d in ds:
        m = res[d].kac_rice_mean()
        pred = ell * np.sqrt(d) / np.pi
        print(f"  d={d:4d}: E N_d = {m:.5f}, (1/pi) l_g sqrt(d) = {pred:.5f}, ratio = {m / pred:.5f}, "
              f"d*(ratio-1) = {d * (m / pred - 1):+.3f};  with g_omega: ratio = {m / (pred / np.sqrt(np.pi)):.4f}")
    KF = Kernel(160, 0.0)
    print(f"  Fubini-Study check, d=160: E N_d = {KF.kac_rice_mean():.6f} (Kostlan: sqrt(160) = {np.sqrt(160):.6f})")


if __name__ == "__main__":
    main()
