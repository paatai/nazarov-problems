"""Curated by Paata Ivanisvili

Audit A2, end-to-end test of Theorems 1 and 2 (evidence only). Own construction of bodies of revolution in R^d, d = 3, 5, 6.
g' = background + sum c_j B_j. Background: derivative of the global solution (global_solution.py), cut off smoothly near 0 (so that g is constant near 0) and
above the range; B_j: Chebyshev polynomials times a smooth cut-off, supported in [S_0 - 0.2, S_1 + 0.1], as in the proof of Lemma 4.
w(y) = -(d-1) int_0^y s g'(s) ds; p(+-y) = (1 +- eps w)^(1/(d-1)).
 1. second-order equation (1-S^2) Var g(St) = 1 on [S_0, S_1]: Newton for c;
 2. exact equation M_K = kappa - gamma eps^2 at collocation points: Newton with the exact Jacobian (envelope theorem, difference quotients);
 3. checks that do not use the formulas of the report: P_K(u) as the volume of the projection computed from its own support function; M_K(u) as the maximum
    of the section volume over all translates (whole range of t); principal radii; directions that are not collocation points; directions outside the range;
 4. uniformity in eps (Lemma 4): Jacobian and its smallest singular value for several eps.
"""
import sys
import numpy as np
from scipy.special import roots_jacobi, gamma as Gam
from scipy.optimize import brentq

NG = 16                                                             # Gauss points per panel; panels on [0,1], finer near 0 (cut-off of g)
gx, gw = np.polynomial.legendre.leggauss(NG)
edges = np.concatenate([np.arange(0, 16) / 256, np.arange(4, 65) / 64]); NP = len(edges) - 1; hw = np.diff(edges) / 2; mid = (edges[:-1] + edges[1:]) / 2
Yg = mid[:, None] + hw[:, None] * gx[None, :]                        # nodes (panel, i)
V = np.polynomial.legendre.legvander(gx, NG - 1); Vi = np.linalg.inv(V)
# integration matrix on a panel: values -> values of the antiderivative at the nodes; and total integral
P1 = np.array([[np.polynomial.legendre.legval(x, np.polynomial.legendre.legint(np.eye(NG)[k])) - np.polynomial.legendre.legval(-1, np.polynomial.legendre.legint(np.eye(NG)[k])) for k in range(NG)] for x in gx]) @ Vi


def cumint(f):
    """antiderivative from 0 at the nodes, for values f at the nodes (panel, i, ...)"""
    H = hw.reshape((-1,) + (1,) * (f.ndim - 1)); inner = H * np.einsum("ij,pj...->pi...", P1, f); tot = H[:, 0] * np.einsum("j,pj...->p...", gw, f)
    return inner + (np.cumsum(tot, 0) - tot)[:, None]


def ev(F, y):
    """evaluate a function given at the nodes at points y in [0,1]"""
    y = np.asarray(y); k = np.clip(np.searchsorted(edges, y, side="right") - 1, 0, NP - 1); s = (y - mid[k]) / hw[k]
    B = np.polynomial.legendre.legvander(s, NG - 1) @ Vi
    return np.einsum("...j,...j->...", B, F[k])


CACHE = {}


def jac(n, a, b_):
    if (n, a, b_) not in CACHE: CACHE[(n, a, b_)] = roots_jacobi(n, a, b_)
    return CACHE[(n, a, b_)]


def comp(lo, hi, al_lo, al_hi):
    """nodes and weights for int_lo^hi (y-lo)^al_lo (hi-y)^al_hi F(y) dy, F smooth: panels of the grid, Gauss-Jacobi on the two end panels"""
    E = np.concatenate([-edges[:0:-1], edges]); k = E[(E > lo + 1 / 256) & (E < hi - 1 / 256)]
    if len(k) == 0: x, w = jac(40, al_hi, al_lo); return (lo + hi) / 2 + (hi - lo) / 2 * x, ((hi - lo) / 2) ** (al_lo + al_hi + 1) * w
    a, b_ = k[0], k[-1]
    x, w = jac(24, 0.0, al_lo); y1 = lo + (a - lo) * (1 + x) / 2; w1 = ((a - lo) / 2) ** (al_lo + 1) * w * (hi - y1) ** al_hi
    x, w = jac(24, al_hi, 0.0); y3 = hi - (hi - b_) * (1 - x) / 2; w3 = ((hi - b_) / 2) ** (al_hi + 1) * w * (y3 - lo) ** al_lo
    h = np.diff(k)[:, None]; y2 = ((k[:-1] + k[1:]) / 2)[:, None] + h / 2 * gx[None]; w2 = h / 2 * gw[None] * (y2 - lo) ** al_lo * (hi - y2) ** al_hi
    return np.concatenate([y1, y2.ravel(), y3]), np.concatenate([w1, w2.ravel(), w3])


step = lambda t: np.where(t <= 0, 0.0, np.where(t >= 1, 1.0, np.exp(-1 / np.clip(t, 1e-300, None)) / (np.exp(-1 / np.clip(t, 1e-300, None)) + np.exp(-1 / np.clip(1 - t, 1e-300, None)))))


class Problem:
    def __init__(self, d, S0, S1, ya, yb, nb=22, nc=16):
        from global_solution import solve
        self.d, self.m = d, (d - 2) / 2
        self.kap2 = np.pi ** ((d - 2) / 2) / Gam(d / 2); self.kap1 = np.pi ** ((d - 1) / 2) / Gam((d + 1) / 2)      # kappa_{d-2}, kappa_{d-1}
        self.gam = 0.5 * (d - 1) * self.kap1                                                                       # |S^{d-2}| / 2
        self.S0, self.S1 = S0, S1
        s = solve(d, 0.95); dh = np.polynomial.chebyshev.chebder(s["c"]); Yc = np.minimum(Yg, 0.945); X = s["X"]
        bg = (s["A"] / Yc + 2 * Yc * (2 / X) * np.polynomial.chebyshev.chebval(2 * Yc ** 2 / X - 1, dh)) * step((Yg - ya) / (yb - ya)) * step((0.94 - Yg) / (0.94 - S1 - 0.03))
        lo, hi = S0 - 0.2, S1 + 0.1; z = np.clip(2 * (Yg - lo) / (hi - lo) - 1, -1, 1); cut = step((Yg - lo) / 0.17) * step((hi - Yg) / 0.09)
        self.Bs = np.concatenate([bg[..., None], np.polynomial.chebyshev.chebvander(z, nb - 1) * cut[..., None]], -1)
        self.gB = cumint(self.Bs); self.wB = -(d - 1) * cumint(Yg[..., None] * self.Bs)
        self.Sc = (S0 + S1) / 2 - (S1 - S0) / 2 * np.cos(np.pi * np.arange(nc) / (nc - 1))

    def mean_rule(self, S):
        """z = S t, weights of the density rho_d(t)"""
        z, w = comp(0.0, S, 0.0, (self.d - 4) / 2); w = w * (S + z) ** ((self.d - 4) / 2); return z, w / w.sum()

    def var_forms(self):
        self.A2, self.mn = [], []
        for S in self.Sc:
            z, w = self.mean_rule(S); g = np.stack([ev(self.gB[..., j], z) for j in range(self.gB.shape[-1])], -1); mean = w @ g
            self.A2.append((1 - S * S) * (np.einsum("t,tj,tk->jk", w, g, g) - np.outer(mean, mean)))
        self.A2 = np.array(self.A2)

    def second_order(self):
        c = np.zeros(self.Bs.shape[-1]); c[0] = 1.0; self.start = np.abs(np.einsum("j,sjk,k->s", c, self.A2, c) - 1).max()
        for _ in range(30):
            r = np.einsum("j,sjk,k->s", c, self.A2, c) - 1; J = 2 * np.einsum("sjk,k->sj", self.A2, c)[:, 1:]; c[1:] -= np.linalg.lstsq(J, r, rcond=1e-12)[0]
            if np.abs(r).max() < 1e-13: break
        self.J = 2 * np.einsum("sjk,k->sj", self.A2, c)[:, 1:]; return c, np.abs(np.einsum("j,sjk,k->s", c, self.A2, c) - 1).max()


class Body:
    """p, q, X, H as functions on [0,1] for the two signs"""
    def __init__(self, pb, eps, c):
        d = pb.d; self.d, self.m, self.pb = d, pb.m, pb; w = pb.wB @ c; dw = -(d - 1) * Yg * (pb.Bs @ c)
        self.F = {}
        for sg in (1, -1):
            b = 1 + sg * eps * w; p = b ** (1 / (d - 1)); dp = sg * eps * dw / ((d - 1) * p ** (d - 2)); I = cumint((p - 1) / Yg ** 2)
            H = 1 - sg * Yg * (sg * I)                                 # H(sg y) = 1 - sg y int_0^{sg y} (p-1)/t^2 = 1 - y I(y)
            y = sg * Yg; dH = (H - p) / y; q = p - (1 - Yg ** 2) * (sg * dp) / y; X = y * H + (1 - Yg ** 2) * dH
            self.F[sg] = dict(p=p, q=q, X=X, H=H, dH=dH, ddH=-(sg * dp) / y)

    def get(self, name, y):
        y = np.asarray(y, float); out = np.empty_like(y); P = y >= 0
        out[P] = ev(self.F[1][name], y[P]); out[~P] = ev(self.F[-1][name], -y[~P]); return out

    def section(self, x, tau, der=False):
        """volume of K cap (u^perp + s tau u), x = 1 - s^2: integration over the parallels that meet the plane; der: derivative in tau up to a negative factor"""
        N = lambda y: x * (1 - y * y) * self.get("p", y) ** 2 - (1 - x) * (tau - self.get("X", y)) ** 2
        yy = np.linspace(-1, 1, 401); v = N(yy)
        if v.max() <= 0: return 0.0
        i = int(v.argmax()); f1 = lambda c: float(N(np.array([c]))[0])
        root = lambda a, b: b if f1(b) >= 0 else brentq(f1, a, b, xtol=1e-15, rtol=1e-15)        # N(a) > 0 >= N(b)
        lo = np.nonzero(v[:i] <= 0)[0]; hi = np.nonzero(v[i:] <= 0)[0]; ym = root(yy[i], yy[lo[-1]] if len(lo) else -1.0); yp = root(yy[i], yy[i + hi[0]] if len(hi) else 1.0)
        al = self.m - 1 if der else self.m; y, w = comp(ym, yp, al, al); Q = N(y) / ((yp - y) * (y - ym))
        val = w @ (Q ** al * self.get("q", y) * ((tau - self.get("X", y)) if der else 1.0))
        return val if der else self.pb.kap2 * x ** ((1 - self.d) / 2) * val

    def M(self, x):
        """maximal section: zero of the derivative; second-order exact"""
        t0, t1 = -0.01, 0.01; f0, f1 = self.section(x, t0, True), self.section(x, t1, True)
        for _ in range(30):
            t2 = t1 - f1 * (t1 - t0) / (f1 - f0); t0, f0, t1, f1 = t1, f1, t2, self.section(x, t2, True)
            if abs(t1 - t0) < 1e-13: break
        self.tau = t1; return self.section(x, t1)

    def P(self, x):
        """volume of K | u^perp from its support function h(v) = H(sqrt(x) y') on the unit sphere of u^perp = R^(d-1), a body of revolution"""
        k = self.d - 1; r = np.sqrt(x); y, wt = comp(-r, r, (k - 3) / 2, (k - 3) / 2); wt = wt * r ** (2 - k); t = y / r
        H, dH, ddH = self.get("H", y), self.get("dH", y), self.get("ddH", y); p = H - y * dH; q = p + (1 - t * t) * x * ddH
        sph = 2 * np.pi ** ((k - 1) / 2) / Gam((k - 1) / 2)          # |S^{k-2}|
        return sph / k * (wt @ (H * p ** (k - 2) * q))


def run(d, S0, S1, ya, yb, eps_list, eps_scan=0.01, **kw):
    pb = Problem(d, S0, S1, ya, yb, **kw); pb.var_forms(); c, r2 = pb.second_order()
    W = np.array([ev(pb.gB @ c, np.array([S]))[0] - pb.mean_rule(S)[1] @ ev(pb.gB @ c, pb.mean_rule(S)[0]) for S in pb.Sc])
    print(f"d={d}, range {S0} <= S <= {S1}, g_0 constant for z <= {ya}: residual of (1.1) {pb.start:.1e} for the background, {r2:.1e} for g_0, W_0 in [{W.min():.3f}, {W.max():.3f}], max |w_0| = {np.abs(pb.wB @ c).max():.2f}")
    c0 = c; sv0 = np.linalg.svd(pb.J, compute_uv=False)
    for eps in eps_list:
        c = c0.copy(); hist = []; J = None
        for it in range(12):
            B = Body(pb, eps, c); taus = []; r = []
            for S in pb.Sc: r.append((pb.kap1 - B.M(S * S)) / (pb.gam * eps ** 2) - 1); taus.append(B.tau)
            r = np.array(r); hist.append(np.abs(r).max())
            if hist[-1] < 1e-9 or (it > 3 and hist[-1] > 0.5 * hist[-2]): break
            if J is None:                                            # exact Jacobian: by the envelope theorem at fixed tau
                h = 1e-3; J = np.zeros((len(pb.Sc), len(c)))
                for j in range(1, len(c)):
                    for sg in (1, -1):
                        e = c.copy(); e[j] += sg * h; Be = Body(pb, eps, e)
                        J[:, j] -= sg * np.array([Be.section(S * S, t) for S, t in zip(pb.Sc, taus)]) / (2 * h * pb.gam * eps ** 2)
                J = J[:, 1:]; sv = np.linalg.svd(J, compute_uv=False)
            c[1:] -= np.linalg.lstsq(J, r, rcond=1e-12)[0]
        ok = min(B.F[1]["p"].min(), B.F[-1]["p"].min(), B.F[1]["q"].min(), B.F[-1]["q"].min())
        dens = [np.concatenate([(B.F[sg]["p"] ** (d - 2) * B.F[sg]["q"]).ravel() for sg in (1, -1)])]
        inn = np.linspace(S0, S1, 29)[1:-1] + 0.0007; rin = [abs((pb.kap1 - B.M(S * S)) / (pb.gam * eps ** 2) - 1) for S in inn]
        Pp = max(abs(B.P(S * S) / pb.kap1 - 1) for S in np.linspace(0.02, 0.999, 23))
        dcn = np.abs(pb.wB @ (c - c0)).max(); dd = np.abs(pb.Bs @ (c - c0)).max()
        print(f"  eps={eps:.4f}: |M/M_target - 1|/eps^2-scale: start {hist[0]:.1e} -> {hist[-1]:.1e} in {len(hist) - 1} steps (Jacobian: |J_eps - J_0|/|J_0| = {np.linalg.norm(J - pb.J, 2) / sv0[0]:.1e}, smallest singular value {sv[-1]:.2e}, limit {sv0[-1]:.2e}), other directions {max(rin):.1e}; |P_K/kappa - 1| <= {Pp:.1e}; min principal radius {ok:.3f}, density of S_K in [{dens[0].min():.3f}, {dens[0].max():.3f}]; |w - w_0| = {dcn:.2e}, |g' - g_0'| = {dd:.2e}")
        if eps == eps_scan and len(eps_list) > 1:
            worst, worstc = 0, -1
            for S in np.linspace(S0, S1, 7):
                x = S * S; s_ = np.sqrt(1 - x); m0 = B.M(x); T = np.linspace(-1.1, 1.1, 221) / s_; vals = np.array([B.section(x, t) for t in T]); worst = max(worst, (vals.max() - m0) / m0)
                root = np.clip(vals, 0, None) ** (1 / (d - 1)); pos = root > 0.05; dd2 = np.diff(root, 2)[pos[:-2] & pos[1:-1] & pos[2:]]; worstc = max(worstc, dd2.max())
            print(f"     all translates (221 values of t, 7 directions): max section exceeds the critical one by at most {worst:.1e} (relative); largest second difference of vol^(1/(d-1)): {worstc:.1e}")
            out = [(round(float(S), 3), round(float((pb.kap1 - B.M(S * S)) / (pb.gam * eps ** 2)), 4)) for S in (0.05, S0 - 0.12, S0 - 0.06, S1 + 0.05, S1 + 0.1) if 0 < S < 0.995]
            print(f"     (kappa - M_K)/(gamma eps^2) outside the range (S, value): {out}")


if __name__ == "__main__":                                           # python3 bodies.py 3 > bodies_d3.out  etc.
    {"3": lambda: run(3, 0.42, 0.82, 0.004, 0.03, (0.02, 0.01, 0.005, 0.0025)),
     "5": lambda: run(5, 0.45, 0.75, 0.004, 0.03, (0.01, 0.005, 0.0025), eps_scan=0.005),
     "6": lambda: run(6, 0.45, 0.75, 0.004, 0.03, (0.01, 0.005, 0.0025), eps_scan=0.005, nb=16, nc=12)}[sys.argv[1]]()
