"""Monte Carlo for the number N of nodal components of Kostlan's ensemble on S^3 (evidence only, not used in any proof).

Hopf coordinates on S^3: x = (sin(eta) cos(p1), sin(eta) sin(p1), cos(eta) cos(p2), cos(eta) sin(p2)), eta in [0, pi/2],
z = x1 + i x2 = sin(eta) e^{i p1}, w = x3 + i x4 = cos(eta) e^{i p2}. The Bombieri-Weyl (Kostlan) inner product is invariant
under unitary changes of variables, and (z, zbar, w, wbar)/sqrt(2) is a unitary frame, so the real Kostlan polynomial is
    f = sum_{a+b+c+d=n} 2^{-n/2} sqrt(n!/(a!b!c!d!)) zeta_{abcd} z^a zbar^b w^c wbar^d,
with zeta_{badc} = conj(zeta_{abcd}), E|zeta|^2 = 1 (complex standard; real N(0,1) when a=b, c=d). In Hopf coordinates
z^a zbar^b w^c wbar^d = sin^j(eta) cos^{n-j}(eta) e^{i(k1 p1 + k2 p2)}, j = a+b, k1 = a-b, k2 = c-d, so for each eta the
field is a 2D trigonometric polynomial, synthesised by an inverse real FFT. Frequencies are truncated at |k1|, |k2| <= K
(K = min(n, 8 sqrt(n) + 10); the largest discarded variance is printed). Nodal domains are counted as components of
{f > 0} (26-connectivity) and {f < 0} (6-connectivity), with p1, p2 periodic and the slices next to the degenerate circles
eta = 0 (p1 ~ p1 + pi) and eta = pi/2 (p2 ~ p2 + pi) identified across the circle. By K2, N = (number of domains) - 1.

Usage: python3 mc_kostlan_s3.py n M res seed        (grid: N_eta = ceil(res sqrt(n)/2), N_phi = 2 ceil(res sqrt(n)))
       python3 mc_kostlan_s3.py selftest n res
"""
import math
import sys
import time
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


class KostlanS3:
    def __init__(self, n, res):
        self.n = n
        K = min(n, int(math.ceil(8 * math.sqrt(n))) + 10)
        self.K = K
        self.Neta = int(math.ceil(res * math.sqrt(n) / 2))
        Nphi = 2 * int(math.ceil(res * math.sqrt(n)))
        Nphi = max(Nphi, 2 * K + 2)
        self.Nphi = Nphi + (Nphi % 2)
        self.eta = (np.arange(self.Neta) + 0.5) * (math.pi / 2) / self.Neta
        # coefficient table on (j, k1 in [-K, K], k2 in [0, K])
        J, K1, K2 = np.meshgrid(np.arange(n + 1), np.arange(-K, K + 1), np.arange(0, K + 1), indexing='ij')
        a2, b2, c2, d2 = J + K1, J - K1, (n - J) + K2, (n - J) - K2
        valid = (a2 >= 0) & (b2 >= 0) & (c2 >= 0) & (d2 >= 0) & (a2 % 2 == 0) & (c2 % 2 == 0)
        lg = np.vectorize(math.lgamma)
        a, b, c, d = a2 // 2, b2 // 2, c2 // 2, d2 // 2
        logcoef = np.full(J.shape, -np.inf)
        idx = np.nonzero(valid)
        logcoef[idx] = 0.5 * (math.lgamma(n + 1) - lg(a[idx] + 1) - lg(b[idx] + 1) - lg(c[idx] + 1) - lg(d[idx] + 1)) \
            - 0.5 * n * math.log(2)
        self.coef = np.where(valid, np.exp(logcoef), 0.0)
        self.valid = valid
        self.k1 = np.arange(-K, K + 1)
        # P[i, j] = sin^j cos^{n-j}
        s, c_ = np.sin(self.eta), np.cos(self.eta)
        jj = np.arange(n + 1)
        self.P = np.exp(np.outer(np.log(s), jj) + np.outer(np.log(c_), n - jj))
        # variance captured at each eta (k2 >= 0 stored once; k2 > 0 terms count twice, mirrored)
        w2 = np.where(np.arange(K + 1) == 0, 1.0, 2.0)
        cap = (self.P ** 2) @ ((self.coef ** 2) * w2[None, None, :]).sum(axis=(1, 2))
        self.tail = float(np.max(np.abs(1 - cap)))

    def sample_coeffs(self, rng):
        n, K = self.n, self.K
        shp = self.coef.shape
        z = (rng.standard_normal(shp) + 1j * rng.standard_normal(shp)) / math.sqrt(2)
        # k2 = 0 column: Hermitian in k1 (index K is k1 = 0)
        col = z[:, :, 0]
        col[:, :K] = np.conj(col[:, K + 1:][:, ::-1])
        col[:, K] = rng.standard_normal(n + 1)
        z[:, :, 0] = col
        return self.coef * z

    def sample(self, rng):
        n, K, N = self.n, self.K, self.Nphi
        C = self.sample_coeffs(rng)                         # (n+1, 2K+1, K+1)
        A = (self.P @ C.reshape(n + 1, -1)).reshape(self.Neta, 2 * K + 1, K + 1)
        X = np.zeros((self.Neta, N, N // 2 + 1), dtype=complex)
        X[:, self.k1 % N, :K + 1] = A
        return np.fft.irfft2(X * (N * N), s=(N, N), axes=(1, 2))


S26 = np.ones((3, 3, 3), dtype=int)
S6 = ndimage.generate_binary_structure(3, 1)


def count_domains(f):
    Ne, N, _ = f.shape
    pos = f > 0
    lp, npos = ndimage.label(pos, structure=S26)
    ln, nneg = ndimage.label(~pos, structure=S6)
    lab = np.where(pos, lp - 1, ln - 1 + npos)
    A, B = [], []

    def link(s1, s2, pos_only):
        u, v = lab[s1], lab[s2]
        same = pos[s1] == pos[s2]
        if pos_only:
            same &= pos[s1]
        A.append(u[same]); B.append(v[same])

    I = np.arange(Ne)[:, None]
    Jr = np.arange(N)[None, :]
    # p1 periodic: (i, N-1, k) ~ (i+di, 0, k+dk)
    for di in (-1, 0, 1):
        for dk in (-1, 0, 1):
            pos_only = not (di == 0 and dk == 0)
            i1 = np.arange(max(0, -di), min(Ne, Ne - di))
            ii, kk = np.meshgrid(i1, np.arange(N), indexing='ij')
            link((ii, np.full_like(ii, N - 1), kk), (ii + di, np.zeros_like(ii), (kk + dk) % N), pos_only)
            # p2 periodic: (i, j, N-1) ~ (i+di, j+dk, 0)  (j periodic)
            link((ii, kk, np.full_like(ii, N - 1)), (ii + di, (kk + dk) % N, np.zeros_like(ii)), pos_only)
    # degenerate circles
    jj, kk = np.meshgrid(np.arange(N), np.arange(N), indexing='ij')
    for dj in (-1, 0, 1):
        for dk in (-1, 0, 1):
            pos_only = not (dj == 0 and dk == 0)
            z0 = np.zeros_like(jj)
            link((z0, jj, kk), (z0, (jj + N // 2 + dj) % N, (kk + dk) % N), pos_only)
            zl = np.full_like(jj, Ne - 1)
            link((zl, jj, kk), (zl, (jj + dj) % N, (kk + N // 2 + dk) % N), pos_only)
    A = np.concatenate([x.ravel() for x in A]); B = np.concatenate([x.ravel() for x in B])
    nn = npos + nneg
    G = coo_matrix((np.ones(len(A)), (A, B)), shape=(nn, nn))
    ncomp, _ = connected_components(G, directed=False)
    return ncomp


def point(eta, p1, p2):
    return np.array([math.sin(eta) * math.cos(p1), math.sin(eta) * math.sin(p1), math.cos(eta) * math.cos(p2),
                     math.cos(eta) * math.sin(p2)])


def selftest(n, res):
    m = KostlanS3(n, res)
    print("n=%d K=%d Neta=%d Nphi=%d max discarded variance=%.2e" % (n, m.K, m.Neta, m.Nphi, m.tail))
    # deterministic kernel check from the coefficient table
    worst = 0.0
    for (ia, ib, dp1, dp2) in ((2, 5, 0.1, 0.3), (m.Neta // 3, m.Neta // 2, 1.0, -0.4), (0, m.Neta - 1, 2.0, 0.7),
                               (m.Neta // 2, m.Neta // 2, 0.05, 0.02)):
        ker = 0.0
        w = (m.coef ** 2) * (m.P[ia][:, None, None] * m.P[ib][:, None, None])
        ph = np.cos(m.k1[None, :, None] * dp1 + np.arange(m.K + 1)[None, None, :] * dp2)
        k2w = np.where(np.arange(m.K + 1) == 0, 1.0, 2.0)[None, None, :]
        ker = float(np.sum(w * ph * k2w))
        uv = point(m.eta[ia], 0.0, 0.0) @ point(m.eta[ib], dp1, dp2)
        worst = max(worst, abs(ker - uv ** n))
    print("deterministic kernel check: max |synthesis kernel - (x.y)^n| = %.2e" % worst)
    # FFT synthesis versus direct evaluation of the same sample at a few grid points
    rng = np.random.default_rng(5)
    C = m.sample_coeffs(rng)
    N = m.Nphi
    X = np.zeros((m.Neta, N, N // 2 + 1), dtype=complex)
    A = (m.P @ C.reshape(m.n + 1, -1)).reshape(m.Neta, 2 * m.K + 1, m.K + 1)
    X[:, m.k1 % N, :m.K + 1] = A
    F = np.fft.irfft2(X * (N * N), s=(N, N), axes=(1, 2))
    err = 0.0
    k2 = np.arange(m.K + 1)
    for (i, j, k) in ((0, 0, 0), (m.Neta // 2, 7, N - 3), (m.Neta - 1, N // 2, 11), (3, N - 1, N // 3)):
        p1, p2 = 2 * math.pi * j / N, 2 * math.pi * k / N
        terms = C * m.P[i][:, None, None] * np.exp(1j * (m.k1[None, :, None] * p1 + k2[None, None, :] * p2))
        direct = np.sum(terms[:, :, 0]).real + 2 * np.sum(terms[:, :, 1:]).real
        err = max(err, abs(direct - F[i, j, k]))
    print("FFT synthesis vs direct evaluation: max error %.2e" % err)
    rng = np.random.default_rng(2)
    F = np.array([m.sample(rng) for _ in range(2000)])
    i0 = m.Neta // 3
    print("empirical Var f at grid points (should be ~1): %.3f %.3f %.3f" % (
        F[:, i0, 0, 0].var(), F[:, 0, 5, 9].var(), F[:, m.Neta - 1, N // 3, N // 2].var()))
    for (di, dj, dk) in ((1, 0, 0), (0, 3, 0), (0, 0, 4), (2, 5, 7)):
        x = point(m.eta[i0], 0.0, 0.0)
        y = point(m.eta[i0 + di], 2 * math.pi * dj / N, 2 * math.pi * dk / N)
        print("  offset (%d,%d,%d): empirical cov %.3f, (x.y)^n = %.3f" % (
            di, dj, dk, np.mean(F[:, i0, 0, 0] * F[:, i0 + di, dj, dk]), (x @ y) ** n))


def main():
    if sys.argv[1] == "selftest":
        selftest(int(sys.argv[2]), float(sys.argv[3]))
        return
    n, M, res, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    model = KostlanS3(n, res)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    Ns = []
    for _ in range(M):
        Ns.append(count_domains(model.sample(rng)) - 1)
    Ns = np.array(Ns, dtype=float)
    mean, var = Ns.mean(), Ns.var(ddof=1)
    mu4 = np.mean((Ns - mean) ** 4)
    se_var = math.sqrt(max(mu4 - var ** 2, 0) / M)
    s = n ** 1.5
    print("n=%d M=%d res=%.0f Neta=%d Nphi=%d K=%d tail=%.1e seed=%d: E N=%.3f (E N/n^1.5=%.4f), Var N=%.3f +- %.3f, "
          "Var N/n^1.5=%.4f +- %.4f, time %.0fs"
          % (n, M, res, model.Neta, model.Nphi, model.K, model.tail, seed, mean, mean / s, var, se_var, var / s,
             se_var / s, time.time() - t0))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
