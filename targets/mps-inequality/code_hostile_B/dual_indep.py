"""Hostile audit B: independent implementation of the dual functions of constructor_B.md (Lemma 2.4, Thms B, C, D).

For a lattice run Gamma = alpha + G (G increasing integers), global ranks R (strictly increasing), unimodular u, eta, eps:
  f_j = sum_{n in G_j} (u_n/R(n)) z^{-n},  h_j = analytic completion of |f_j| (Im h_j(0) = 0),
  g_j = exp(-eta sum_{r>j} h_r),  v_j = (1+z)/(1+z+eps^2 2^-j) (or 1),  S = sum_j f_j g_j v_j,  T = e_{-alpha} S.
Checked (and compared with the bounds claimed in constructor_B.md):
  sup|S| on T                          vs E_eta = 1/(1-e^-eta)                         [Lemma 2.4(iii)]
  max_n R(n)|S^(-n) - u_n/R(n)|        vs 4(kappa eta + eps/sqrt2)                      [Lemma 2.4(iv), 2.5]
  upward leakage sum_mu |int_I e_mu T| vs (1/pi) int_0^1 |h(-r)| dr/(1-r) (Cor. R')   vs (1/pi) J-sum  vs L_up(eps)
  downward leakage                     vs 0.842 + 2 kappa (kappa eta + eps/sqrt 2)
Two independent evaluations of the upward pairings: Lemma R (radial integral of h = z^M S along [-1, 0], with g_j(-r)
computed from the power series of sum h_r) and direct pairing sum_k S^(k) sinc(mu + k).
Phases: 'alt' u_n = (-1)^n (makes z^M f_j coherent on the radius: the worst case for Cor. R'), 'one', 'rand'.
Usage: OMP_NUM_THREADS=2 nice -n 10 python3 dual_indep.py > dual_indep.txt
"""
import numpy as np
from scipy.integrate import quad

NG = 2 ** 19
TT = np.arange(NG) / NG
ZZ = np.exp(2j * np.pi * TT)
KAPPA = 1 / (1 - 2 ** -0.5)
rng = np.random.default_rng(2026)


def samples(freqs, coeffs):
    c = np.zeros(NG, complex)
    np.add.at(c, np.mod(freqs, NG), coeffs)
    return np.fft.ifft(c) * NG


def fcoef(s):
    return np.fft.fft(s) / NG


def completion_coeffs(real_samples):
    c = fcoef(real_samples)
    d = np.zeros(NG // 2, complex)
    d[0] = c[0].real
    d[1:] = 2 * c[1:NG // 2]
    return d


def series_samples(d):
    c = np.zeros(NG, complex)
    c[:NG // 2] = d
    return np.fft.ifft(c) * NG


class Dual:
    def __init__(self, G, R, u, eta, eps):
        self.G = np.asarray(G, dtype=np.int64)
        self.R = np.asarray(R, dtype=float)
        self.u = np.asarray(u, dtype=complex)
        self.eta, self.eps = eta, eps
        self.M = int(self.G.max())
        blk = np.floor(np.log2(self.R)).astype(int)
        self.blk = blk
        self.js = sorted(set(blk))
        S = np.zeros(NG, complex)
        acc = np.zeros(NG // 2, complex)
        self.Gser = {}
        for j in reversed(self.js):
            sel = blk == j
            fj = samples(-self.G[sel], self.u[sel] / self.R[sel])
            self.Gser[j] = acc.copy()
            g = np.exp(-eta * series_samples(acc))
            v = 1.0 if eps is None else (1 + ZZ) / (1 + ZZ + eps ** 2 * 2.0 ** (-j))
            S += fj * g * v
            acc = acc + completion_coeffs(np.abs(fj))
        self.S = S
        self.Sc = fcoef(S)

    def delta(self, j):
        return 0.0 if self.eps is None else self.eps ** 2 * 2.0 ** (-j)

    def own_error(self):
        c = self.Sc[np.mod(-self.G, NG)]
        return np.max(self.R * np.abs(c - self.u / self.R))

    def h_radial(self, r):
        """h(-r) = sum_j (z^M f_j)(-r) g_j(-r) v_j(-r), h = z^M S."""
        k = np.arange(NG // 2)
        alt = (-1.0) ** k
        out = np.zeros(len(r), complex)
        for i, rr in enumerate(r):
            pw = alt * np.exp(k * np.log(rr)) if rr > 0 else (k == 0).astype(float)
            val = 0
            for j in self.js:
                sel = self.blk == j
                p = np.sum(self.u[sel] / self.R[sel] * (-rr) ** (self.M - self.G[sel]))
                gval = np.exp(-self.eta * np.dot(self.Gser[j], pw))
                vval = 1.0 if self.eps is None else (1 - rr) / (1 - rr + self.delta(j))
                val += p * gval * vval
            out[i] = val
        return out

    def pair(self, mus, alpha=0.0):
        """int_I e_mu e_{-alpha} S = sum_k S^(k) sinc(mu - alpha + k), k in [-NG/2, NG/2)."""
        k = np.arange(-NG // 2, NG // 2)
        c = self.Sc[np.mod(k, NG)]
        keep = np.abs(c) > 1e-15
        k, c = k[keep], c[keep]
        return np.array([np.sum(c * np.sinc(m - alpha + k)) for m in mus])

    def pair_lattice(self, theta, m1, L):
        """X_m = int_I e_{theta+M+m} S for m = m1..m1+L-1, by FFT correlation (S^(k) = 0 for k < -M)."""
        K = NG // 2 + self.M
        kk = np.arange(-self.M, NG // 2)
        c = self.Sc[np.mod(kk, NG)]
        # X_m = sum_{k'=0}^{K-1} c'_{k'} sinc(theta + m + k'),  c'_{k'} = c_{k'-M}
        n = int(2 ** np.ceil(np.log2(K + m1 + L + 1)))
        a = np.zeros(n, complex); a[:K] = c[::-1]
        b = np.zeros(n); b[:K + m1 + L - 1] = np.sinc(theta + np.arange(K + m1 + L - 1))
        conv = np.fft.ifft(np.fft.fft(a) * np.fft.fft(b))
        # conv[K-1+m] = sum_{k'} c'_{k'} sinc(theta + m + k')
        return conv[K - 1 + np.arange(m1, m1 + L)]


def radial_grid(tau=1e-7, npan=60, order=24):
    """Gauss-Legendre nodes on [0, 1-tau], panels graded geometrically toward r = 1."""
    x, w = np.polynomial.legendre.leggauss(order)
    edges = np.r_[0.0, 1 - np.geomspace(0.5, tau, npan)]
    edges = np.r_[0.0, 0.25, edges[1:]]
    rs, ws = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        rs.append(0.5 * (b - a) * x + 0.5 * (a + b)); ws.append(0.5 * (b - a) * w)
    return np.concatenate(rs), np.concatenate(ws)


def Jint(K, d):
    return quad(lambda x: (1 - x) ** K / (x + d), 0, 1, limit=400, points=sorted({min(1.0, d), min(1.0, 1 / (K + 1))}))[0]


def Jsum_bound(D):
    """(1/pi) sum_n J(M-n, delta_{j(n)})/R(n): the bound of Thm B(c)/D before the elementary estimates."""
    tot = 0.0
    for n, R, j in zip(D.G, D.R, D.blk):
        tot += Jint(int(D.M - n), D.delta(j)) / R
    return tot / np.pi


def phases(kind, G):
    if kind == "alt":
        return (-1.0) ** G + 0j
    if kind == "one":
        return np.ones(len(G), complex)
    return np.exp(2j * np.pi * rng.random(len(G)))


def Lup(eps):
    return (1 / eps ** 2 + 2 * np.log(1 / eps) + 2.47) / np.pi


def main():
    rs, ws = radial_grid()
    print(f"NG = {NG}; radial quadrature: {len(rs)} nodes on [0, 1-1e-7]")
    for eta, eps in ((0.0171, 0.122), (0.03, 0.25)):
        E = 1 / (1 - np.exp(-eta))
        beta = KAPPA * eta + eps / np.sqrt(2)
        print(f"\n=== eta={eta}, eps={eps}: E_eta={E:.2f}, 4beta={4*beta:.3f}, L_up={Lup(eps):.3f}, "
              f"down bound={0.842 + 2*KAPPA*beta:.3f}")
        # ---------------- Theorem B: bottom run, lattice / real points above ----------------
        for a in (64, 512):
            for kind in ("alt", "one", "rand"):
                G = np.arange(1, a + 1)
                D = Dual(G, np.arange(1, a + 1), phases(kind, G), eta, eps)
                hr = D.h_radial(rs)
                cor = np.sum(ws * np.abs(hr) / (1 - rs)) / np.pi
                # Lemma R vs direct pairing at a few s
                errs = []
                for s in (1.5, 2.25, 10.5, 77.3, 400.5):
                    lr = np.sin(np.pi * s) / np.pi * np.sum(ws * rs ** (s - 1) * hr)
                    dp = D.pair([D.M + s])[0]
                    errs.append(abs(lr - dp))
                row = [f"Thm B a={a:4d} u={kind:4s}: sup={np.abs(D.S).max():.3f} own={D.own_error():.4f} "
                       f"(1/pi)int|h(-r)|/(1-r)={cor:.4f} Jsum={Jsum_bound(D):.4f} |LemmaR-direct|<={max(errs):.1e}"]
                for theta in (0.5, 0.05):
                    X = D.pair_lattice(theta, 1, 2 ** 15)
                    row.append(f"leak(theta={theta}, 2^15 pts)={np.sum(np.abs(X)):.4f}")
                mus = D.M + 1 + np.cumsum(np.r_[0.0, 1 + rng.exponential(0.02, 299)])
                row.append(f"leak(300 reals, gaps 1+Exp(.02))={np.sum(np.abs(D.pair(mus))):.4f}")
                print("  " + " | ".join(row), flush=True)
        # ---------------- Theorem D: middle run with offset l, real points on both sides ----------------
        alpha = 0.37
        for a, l in ((64, 100), (64, 3000), (512, 1000)):
            for kind in ("alt", "rand"):
                G = np.arange(1, a + 1)
                D = Dual(G, l + np.arange(1, a + 1), phases(kind, G), eta, eps)
                below = alpha + G.min() - 1 - np.cumsum(np.r_[0.0, 1 + rng.exponential(0.01, l - 1)])  # gaps ~1
                above = alpha + D.M + 1 + np.cumsum(np.r_[0.0, 1 + rng.exponential(0.01, 999)])
                down = np.sum(np.abs(D.pair(below, alpha)))
                up = np.sum(np.abs(D.pair(above, alpha)))
                hr = D.h_radial(rs)
                cor = np.sum(ws * np.abs(hr) / (1 - rs)) / np.pi
                print(f"  Thm D a={a:4d} l={l:5d} u={kind:4s}: sup={np.abs(D.S).max():.3f} own={D.own_error():.4f} "
                      f"up(1000 reals)={up:.4f} [Cor R' {cor:.4f}, Jsum {Jsum_bound(D):.4f}] down({l} reals)={down:.4f}",
                      flush=True)
        # ---------------- Theorem C: top run, points packed below ----------------
        theta = 0.37
        for a, b in ((1, 512), (50, 512), (2000, 256)):
            for kind in ("alt", "one", "rand"):
                G = np.arange(0, b)
                D = Dual(G, a + np.arange(1, b + 1), phases(kind, G), eta, None)
                # same coset as theta + B, so the T0 part vanishes: tests the D part only (off-coset: dual_indep_C.py)
                lam1 = theta - np.arange(1, a + 1) - rng.random(a) * 0.0
                X = D.pair(lam1, theta)
                # T0 part alone
                T0 = np.array([np.sum(D.u / D.R * np.sinc(l_ - theta - G)) for l_ in lam1])
                print(f"  Thm C a={a:5d} b={b:4d} u={kind:4s}: sup={np.abs(D.S).max():.3f} own={D.own_error():.4f} "
                      f"(bound {4*KAPPA*eta:.3f}) down={np.sum(np.abs(X)):.4f} (T0 part {np.sum(np.abs(T0)):.4f}; "
                      f"bound {0.8420 + 2*KAPPA**2*eta:.3f})", flush=True)


if __name__ == "__main__":
    main()
