"""Evidence only (constructor_I, section 4).  Periodic (period 1), symmetric multi-interval configurations
    nu = sum_i rho_i(t) dt (intervals J_i of a finite Cantor level K_N) + sum_j w_j delta_{p_j} (one atom per hole),
kernel k(t) = sign(t)|t|^-beta.  rho_i(t) = (1-u^2)^{beta/2} sum_k c_ik T_k(u), u = (t-m_i)/h_i (regular edges, so (H1)
holds and nu is reflectionless iff W = const on the intervals and at the atoms; by the symmetry t -> -t the constant is 0).
Unknowns: c_ik, w_j (linear, least squares on Chebyshev collocation points + atom equations + mass normalisation),
p_j (nonlinear, variable projection).  Usage (from targets/reflectionless-products):
    OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 code_I/multi.py beta g0 d eps_1 eps_2 ... eps_N
"""
import sys, time
import numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.special import roots_jacobi
from scipy.integrate import quad
from scipy.optimize import least_squares


def phi_reg(y, b, N=12):
    """sum_{n != 0} k(y+n) (symmetric summation) for |y| < 1; Euler-Maclaurin tail."""
    y = np.asarray(y, dtype=float)
    s = np.zeros_like(y)
    for n in range(1, N):
        s += (n + y) ** (-b) - (n - y) ** (-b)
    P, M = N + y, N - y
    s += -(P ** (1 - b) - M ** (1 - b)) / (1 - b) + 0.5 * (P ** (-b) - M ** (-b))
    s += (b / 12) * (P ** (-b - 1) - M ** (-b - 1))
    s -= (b * (b + 1) * (b + 2) / 720) * (P ** (-b - 3) - M ** (-b - 3))
    return s


def phi(y, b):
    """Periodic symmetric kernel Phi_1 (odd, 1-periodic)."""
    y = np.asarray(y, dtype=float)
    y = y - np.round(y)
    return np.sign(y) * np.abs(y) ** (-b) + phi_reg(y, b)


def self_table(b, dmax):
    """Chebyshev coefficients of Q_k(xi) = int_{-1}^1 k(xi-u)(1-u^2)^{b/2} T_k(u) du on (-1,1) (a polynomial of degree k+1)."""
    s = b / 2
    npts = dmax + 14
    xi = np.cos(np.pi * (np.arange(npts) + 0.5) / npts)
    Q = np.zeros((dmax + 1, dmax + 2))
    worst = 0.0
    for k in range(dmax + 1):
        ek = [0.0] * k + [1.0]
        vals = []
        for x in xi:
            a, _ = quad(lambda u: (1 - u) ** s * Ch.chebval(u, ek), -1, x, weight='alg', wvar=(s, -b), limit=400,
                        epsabs=1e-14, epsrel=1e-13)
            c, _ = quad(lambda u: (1 + u) ** s * Ch.chebval(u, ek), x, 1, weight='alg', wvar=(-b, s), limit=400,
                        epsabs=1e-14, epsrel=1e-13)
            vals.append(a - c)
        vals = np.array(vals)
        coef = Ch.chebfit(xi, vals, k + 1)
        worst = max(worst, np.max(np.abs(Ch.chebval(xi, coef) - vals)))
        Q[k, :k + 2] = coef
    return Q, worst


class Config:
    def __init__(self, b, g0, eps, d, nq=200):
        self.b, self.d = b, d
        a0 = (1 - g0) / 2
        ivs = [(-a0, a0)]
        holes = [(a0, 1 - a0, 0)]
        for n, e in enumerate(eps, start=1):
            new = []
            for (al, be) in ivs:
                L, mid = be - al, (al + be) / 2
                new += [(al, mid - e * L / 2), (mid + e * L / 2, be)]
                holes.append((mid - e * L / 2, mid + e * L / 2, n))
            ivs = new
        self.ivs, self.holes = ivs, holes
        self.m = len(ivs)
        self.mid = np.array([(a + c) / 2 for a, c in ivs])
        self.h = np.array([(c - a) / 2 for a, c in ivs])
        self.hmid = np.array([(a + c) / 2 for a, c, _ in holes])
        self.hlen = np.array([c - a for a, c, _ in holes])
        self.hlev = np.array([l for _, _, l in holes])
        # free atoms: level >= 2 with positive midpoint; partner = mirror hole
        self.free = [j for j in range(len(holes)) if self.hlev[j] >= 2 and self.hmid[j] > 0]
        self.partner = {j: int(np.argmin(np.abs(self.hmid + self.hmid[j]))) for j in self.free}
        self.u, self.om = roots_jacobi(nq, b / 2, b / 2)
        self.T = Ch.chebvander(self.u, d)                       # (nq, d+1)
        self.Mk = self.om @ self.T                              # int (1-u^2)^s T_k
        self.Q, self.qerr = self_table(b, d)
        nc = 2 * (d + 1)
        self.xc = np.cos(np.pi * (np.arange(nc) + 0.5) / nc)    # collocation nodes in (-1,1)
        self.xv = np.linspace(-0.995, 0.995, 41)                # validation nodes
        self.Ac, self.tc = self.density_rows_self(self.xc)
        self.Av, self.tv = self.density_rows_self(self.xv)

    def density_rows(self, x):
        """Field of the basis densities at targets x lying outside all intervals (mod 1)."""
        b, out = self.b, []
        for i in range(self.m):
            t = self.mid[i] + self.h[i] * self.u
            K = phi(x[:, None] - t[None, :], b)
            out.append(K @ (self.h[i] * self.om[:, None] * self.T))
        return np.hstack(out)

    def density_rows_self(self, xs):
        """Rows for targets m_l + h_l xs in every interval l; returns (matrix, targets)."""
        b, rows, tg = self.b, [], []
        for l in range(self.m):
            x = self.mid[l] + self.h[l] * xs
            blocks = []
            for i in range(self.m):
                t = self.mid[i] + self.h[i] * self.u
                if i == l:
                    y = x[:, None] - t[None, :]
                    reg = phi_reg(y, b) @ (self.h[i] * self.om[:, None] * self.T)
                    sing = self.h[i] ** (1 - b) * np.array([Ch.chebval(xs, self.Q[k]) for k in range(self.d + 1)]).T
                    blocks.append(reg + sing)
                else:
                    K = phi(x[:, None] - t[None, :], b)
                    blocks.append(K @ (self.h[i] * self.om[:, None] * self.T))
            rows.append(np.hstack(blocks))
            tg.append(x)
        return np.vstack(rows), np.concatenate(tg)

    def positions(self, pf):
        p = self.hmid.copy()
        for j, v in zip(self.free, pf):
            p[j] = v
            p[self.partner[j]] = -v
        return p

    def system(self, p, wa=3.0):
        b = self.b
        Ap = self.density_rows(p)                               # atom targets
        Bc = phi(self.tc[:, None] - p[None, :], b)              # atoms -> collocation
        D = p[:, None] - p[None, :]
        np.fill_diagonal(D, 0.5)
        Bp = phi(D, b)
        np.fill_diagonal(Bp, 0.0)
        norm = np.concatenate([np.concatenate([self.h[i] * self.Mk for i in range(self.m)]), np.ones(len(p))])
        A = np.vstack([np.hstack([self.Ac, Bc]), wa * np.hstack([Ap, Bp]), 10.0 * norm[None, :]])
        rhs = np.zeros(A.shape[0])
        rhs[-1] = 10.0
        return A, rhs

    def solve_linear(self, p):
        A, rhs = self.system(p)
        z, *_ = np.linalg.lstsq(A, rhs, rcond=None)
        return z, A @ z - rhs

    def fit(self, verbose=True):
        lo = np.array([self.hmid[j] - 0.35 * self.hlen[j] for j in self.free])
        hi = np.array([self.hmid[j] + 0.35 * self.hlen[j] for j in self.free])
        p0 = np.array([self.hmid[j] for j in self.free])
        if len(p0):
            sol = least_squares(lambda pf: self.solve_linear(self.positions(pf))[1], p0, bounds=(lo, hi),
                                x_scale=self.hlen[self.free], xtol=1e-12, ftol=1e-14, gtol=1e-14, max_nfev=200)
            pf = sol.x
        else:
            pf = p0
        p = self.positions(pf)
        z, r = self.solve_linear(p)
        return self.report(p, z, verbose)

    def report(self, p, z, verbose=True):
        b, m, d = self.b, self.m, self.d
        c = z[:m * (d + 1)].reshape(m, d + 1)
        w = z[m * (d + 1):]
        Bv = phi(self.tv[:, None] - p[None, :], b)
        Wv = self.Av @ z[:m * (d + 1)] + Bv @ w
        scale = np.max(np.abs(Bv @ w))
        Ap = self.density_rows(p)
        D = p[:, None] - p[None, :]
        np.fill_diagonal(D, 0.5)
        Bp = phi(D, b)
        np.fill_diagonal(Bp, 0.0)
        Wp = Ap @ z[:m * (d + 1)] + Bp @ w
        ug = np.linspace(-1, 1, 801)
        P = Ch.chebval(ug, c.T)                                 # (m, 801): rho/(1-u^2)^s
        rho = (1 - ug ** 2) ** (b / 2) * P
        cmass = float(np.sum(self.h * (c @ self.Mk)))
        Leb = float(np.sum(2 * self.h))
        out = dict(res_int=np.max(np.abs(Wv)) / scale, res_atoms=np.max(np.abs(Wp)) / scale, minP=P.min(),
                   minw=w.min(), cmass=cmass, amass=float(w.sum()), Leb=Leb, rhomax=rho.max() / (cmass / Leb),
                   ratio={})
        for lev in sorted(set(self.hlev)):
            js = np.where(self.hlev == lev)[0]
            out['ratio'][int(lev)] = (float(np.mean(w[js] / ((cmass / Leb) * self.hlen[js]))),
                                      float(np.max(np.abs(p[js] - self.hmid[js]) / self.hlen[js])))
        out['w0'] = float(w[self.hlev == 0][0])
        out['w1'] = float(w[self.hlev == 1][0]) if np.any(self.hlev == 1) else float('nan')
        js2 = [j for j in range(len(p)) if self.hlev[j] == 2 and self.hmid[j] > 0]
        out['p2'] = float((p[js2[0]] - self.hmid[js2[0]]) / self.hlen[js2[0]]) if js2 else float('nan')
        if verbose:
            print(f"  self-table fit err {self.qerr:.1e}; m={m} intervals, d={d}")
            print(f"  rel. residual: intervals {out['res_int']:.2e}, atoms {out['res_atoms']:.2e}")
            print(f"  min (rho/(1-u^2)^s) = {out['minP']:.4e}, min atom weight = {out['minw']:.4e}")
            print(f"  continuous mass {cmass:.6f}, atomic mass {out['amass']:.6f}, |K_N| = {Leb:.6f}, "
                  f"max rho / mean rho = {out['rhomax']:.4f}")
            for lev, (rt, off) in out['ratio'].items():
                print(f"    level {lev}: mean w_H/(rho_mean |H|) = {rt:.4f}, max |p_H - mid H|/|H| = {off:.2e}")
        return out


if __name__ == "__main__":
    b, g0, d = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    eps = [float(s) for s in sys.argv[4:]]
    summary = []
    for N in range(0, len(eps) + 1):
        t0 = time.time()
        cfg = Config(b, g0, eps[:N], d)
        print(f"beta={b} g0={g0} eps={eps[:N]} (level N={N})", flush=True)
        o = cfg.fit()
        summary.append((N, o))
        print(f"  [{time.time() - t0:.0f}s]", flush=True)
    print("summary: N | |K_N| | cont. mass | atomic mass | w(level 0) | w(level 1) | offset level-2 atom/|H| | "
          "max rel. residual | min density factor | min weight")
    for N, o in summary:
        print(f"  {N} | {o['Leb']:.5f} | {o['cmass']:.5f} | {o['amass']:.5f} | {o['w0']:.5f} | {o['w1']:.5f} | "
              f"{o['p2']:+.2e} | {max(o['res_int'], o['res_atoms']):.1e} | {o['minP']:.3f} | {o['minw']:.2e}")
