"""Monte Carlo for the number N of nodal components of Kostlan's ensemble on S^2 (evidence only, not used in any proof).

Kostlan's degree-n polynomial restricted to S^2 has covariance (u.v)^n = sum_l c_l P_l(u.v) (l = n mod 2), with
    c_l = (2l+1) n! / ( 2^{(n-l)/2} ((n-l)/2)! (n+l+1)!! ),
so f = sum_l sqrt(c_l) h_l with independent random spherical harmonics h_l of covariance P_l(u.v).
We truncate at l <= L = min(n, 8 sqrt(n) + 10) (the discarded variance sum_{l>L} c_l is printed), synthesise f on the
grid theta_i = (i+1/2) pi/Nlat, phi_j = 2 pi j/Nlon (Nlon = 2 Nlat), and count nodal domains as connected components of
{f > 0} (8-connectivity) and {f < 0} (4-connectivity), with the seam phi = 0 ~ 2 pi and the rows next to the poles
identified across the pole (j ~ j + Nlon/2). By K2, N = (number of nodal domains) - 1.

Usage: python3 mc_kostlan_s2.py n M res seed [batch]      (Nlat = ceil(res sqrt(n)))
       python3 mc_kostlan_s2.py selftest n
"""
import math
import sys
import time
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def kostlan_weights(n):
    ls = np.arange(n % 2, n + 1, 2)
    logc = []
    for l in ls:
        a = (n - l) // 2
        k = (n + l) // 2          # (n+l+1)!! = (2k+1)! / (2^k k!)
        lc = (math.log(2 * l + 1) + math.lgamma(n + 1) - a * math.log(2) - math.lgamma(a + 1)
              - (math.lgamma(2 * k + 2) - k * math.log(2) - math.lgamma(k + 1)))
        logc.append(lc)
    c = np.exp(np.array(logc))
    return ls, c


def legendre_tables(L, x, ls_allowed):
    """fully normalised associated Legendre functions (int_{-1}^1 Pbar^2 dx = 1), tables T[k] of shape (#l, len(x))
    for l in ls_allowed with l >= k."""
    s = np.sqrt(np.maximum(0.0, 1 - x * x))
    allowed = set(int(l) for l in ls_allowed)
    T, Ls = [], []
    pkk = np.full_like(x, 1 / math.sqrt(2.0))
    for k in range(L + 1):
        if k > 0:
            pkk = pkk * math.sqrt((2 * k + 1) / (2.0 * k)) * s
        rows, lrow = [], []
        p_prev2 = None
        p_prev = pkk
        if k in allowed:
            rows.append(p_prev.copy()); lrow.append(k)
        if k + 1 <= L:
            p_cur = math.sqrt(2 * k + 3) * x * pkk
            if k + 1 in allowed:
                rows.append(p_cur.copy()); lrow.append(k + 1)
            p_prev2, p_prev = p_prev, p_cur
            for l in range(k + 2, L + 1):
                a = math.sqrt((4.0 * l * l - 1) / (l * l - k * k))
                b = math.sqrt(((l - 1.0) ** 2 - k * k) / (4.0 * (l - 1) ** 2 - 1))
                p_cur = a * (x * p_prev - b * p_prev2)
                if l in allowed:
                    rows.append(p_cur.copy()); lrow.append(l)
                p_prev2, p_prev = p_prev, p_cur
        T.append(np.array(rows) if rows else np.zeros((0, len(x))))
        Ls.append(np.array(lrow, dtype=int))
    return T, Ls


class KostlanS2:
    def __init__(self, n, res):
        self.n = n
        ls, c = kostlan_weights(n)
        L = min(n, int(math.ceil(8 * math.sqrt(n))) + 10)
        keep = ls <= L
        self.tail = float(c[~keep].sum())
        self.total = float(c.sum())
        self.ls, self.c, self.L = ls[keep], c[keep], L
        self.Nlat = int(math.ceil(res * math.sqrt(n)))
        self.Nlon = 2 * self.Nlat
        assert self.Nlon // 2 > L
        self.theta = (np.arange(self.Nlat) + 0.5) * math.pi / self.Nlat
        x = np.cos(self.theta)
        self.T, self.Ls = legendre_tables(L, x, self.ls)
        wl = dict(zip(self.ls.tolist(), np.sqrt(4 * math.pi * self.c / (2 * self.ls + 1)).tolist()))
        self.W = [np.array([wl[int(l)] for l in Lk]) for Lk in self.Ls]

    def sample(self, rng, batch):
        Nlat, Nlon = self.Nlat, self.Nlon
        X = np.zeros((batch, Nlat, Nlon // 2 + 1), dtype=complex)
        for k in range(self.L + 1):
            if len(self.Ls[k]) == 0:
                continue
            Tk = self.T[k]
            wk = self.W[k]
            gc = rng.standard_normal((batch, len(wk))) * wk
            if k == 0:
                A = gc @ Tk / math.sqrt(2 * math.pi)
                X[:, :, 0] = Nlon * A
            else:
                gs = rng.standard_normal((batch, len(wk))) * wk
                A = gc @ Tk / math.sqrt(math.pi)
                B = gs @ Tk / math.sqrt(math.pi)
                X[:, :, k] = (Nlon / 2.0) * (A - 1j * B)
        return np.fft.irfft(X, n=Nlon, axis=2)


S8 = np.ones((3, 3), dtype=int)
S4 = ndimage.generate_binary_structure(2, 1)


def count_domains(f):
    Nlat, Nlon = f.shape
    pos = f > 0
    lp, npos = ndimage.label(pos, structure=S8)
    ln, nneg = ndimage.label(~pos, structure=S4)
    lab = np.where(pos, lp - 1, ln - 1 + npos)      # node ids 0..npos+nneg-1
    a, b = [], []

    def link(i1, j1, i2, j2, eight_only=False):
        u, v = lab[i1, j1], lab[i2, j2]
        same = pos[i1, j1] == pos[i2, j2]
        if eight_only:
            same &= pos[i1, j1]
        a.append(u[same]); b.append(v[same])

    rows = np.arange(Nlat)
    # seam: (i, Nlon-1) ~ (i, 0); diagonal seam neighbours for the 8-connected positive set
    link(rows, np.full(Nlat, Nlon - 1), rows, np.zeros(Nlat, dtype=int))
    link(rows[:-1], np.full(Nlat - 1, Nlon - 1), rows[1:], np.zeros(Nlat - 1, dtype=int), eight_only=True)
    link(rows[1:], np.full(Nlat - 1, Nlon - 1), rows[:-1], np.zeros(Nlat - 1, dtype=int), eight_only=True)
    # poles: (0, j) ~ (0, j + Nlon/2); also +-1 for the positive set
    cols = np.arange(Nlon)
    for i in (0, Nlat - 1):
        r = np.full(Nlon, i)
        link(r, cols, r, (cols + Nlon // 2) % Nlon)
        link(r, cols, r, (cols + Nlon // 2 + 1) % Nlon, eight_only=True)
    a = np.concatenate(a); b = np.concatenate(b)
    nn = npos + nneg
    G = coo_matrix((np.ones(len(a)), (a, b)), shape=(nn, nn))
    ncomp, _ = connected_components(G, directed=False)
    return ncomp


def selftest(n):
    model = KostlanS2(n, 20)
    # deterministic check: the synthesis kernel sum_{l,k} (basis at a)(basis at b) must equal (u.v)^n up to the tail
    worst = 0.0
    for ia, ib, dphi in ((3, 5, 0.0), (model.Nlat // 3, model.Nlat // 3 + 2, 0.05), (10, model.Nlat - 7, 1.0),
                         (model.Nlat // 2, model.Nlat // 2, 0.2)):
        ker = 0.0
        for k in range(model.L + 1):
            if len(model.Ls[k]) == 0:
                continue
            nk2 = 1 / (2 * math.pi) if k == 0 else 1 / math.pi
            ker += np.sum(model.W[k] ** 2 * model.T[k][:, ia] * model.T[k][:, ib]) * nk2 * math.cos(k * dphi)
        ta, tb = model.theta[ia], model.theta[ib]
        uv = math.sin(ta) * math.sin(tb) * math.cos(dphi) + math.cos(ta) * math.cos(tb)
        worst = max(worst, abs(ker - uv ** n))
    print("deterministic kernel check: max |synthesis kernel - (u.v)^n| = %.2e" % worst)
    rng = np.random.default_rng(1)
    vals = []
    for _ in range(50):
        F = model.sample(rng, 20)
        vals.append(F)
    F = np.concatenate(vals)
    i0 = model.Nlat // 3
    print("n=%d L=%d Nlat=%d tail=%.3e total=%.15f" % (n, model.L, model.Nlat, model.tail, model.total))
    print("empirical Var f at a grid point (should be ~1):", F[:, i0, 0].var(), F[:, model.Nlat // 2, 7].var())
    for dj in (1, 3, 6, 10):
        th = 2 * math.pi * dj / model.Nlon * math.sin(model.theta[i0])
        # chord angle between (theta, 0) and (theta, dphi)
        u = np.array([math.sin(model.theta[i0]), 0, math.cos(model.theta[i0])])
        v = np.array([math.sin(model.theta[i0]) * math.cos(2 * math.pi * dj / model.Nlon),
                      math.sin(model.theta[i0]) * math.sin(2 * math.pi * dj / model.Nlon), math.cos(model.theta[i0])])
        print("  dphi index %2d: empirical cov %.4f, (u.v)^n = %.4f" % (dj, np.mean(F[:, i0, 0] * F[:, i0, dj]), (u @ v) ** n))


def main():
    if sys.argv[1] == "selftest":
        selftest(int(sys.argv[2]))
        return
    n, M, res, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    batch = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    model = KostlanS2(n, res)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    Ns = []
    while len(Ns) < M:
        F = model.sample(rng, min(batch, M - len(Ns)))
        for f in F:
            Ns.append(count_domains(f) - 1)
    Ns = np.array(Ns, dtype=float)
    mean, var = Ns.mean(), Ns.var(ddof=1)
    mu4 = np.mean((Ns - mean) ** 4)
    se_var = math.sqrt(max(mu4 - var ** 2, 0) / M)
    print("n=%d M=%d res=%.0f Nlat=%d L=%d tail=%.1e seed=%d: E N=%.3f (E N/n=%.4f), Var N=%.3f +- %.3f, Var N/n=%.4f +- %.4f, time %.0fs"
          % (n, M, res, model.Nlat, model.L, model.tail, seed, mean, mean / n, var, se_var, var / n, se_var / n,
             time.time() - t0))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
