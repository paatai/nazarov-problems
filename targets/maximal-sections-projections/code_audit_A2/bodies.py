"""Curated by Paata Ivanisvili

Audit A2, end-to-end test of Theorems 1 and 2 (evidence only). Own construction of bodies of revolution in R^d, d = 3, 5, 6.
Unknown: g' = beta(z) * (polynomial), beta a smooth cut-off that vanishes for z <= y_a; w(y) = -(d-1) int_0^y s g'(s) ds; p(+-y) = (1 +- eps w)^(1/(d-1)).
 1. second-order equation (1-S^2) Var g(St) = 1 on [S_0, S_1] by Newton (minimal norm);
 2. exact equation M_K = kappa - gamma eps^2 at collocation points by a simplified Newton method (Jacobian of step 1);
 3. checks that do not use the formulas of the report: P_K(u) as the volume of the projection computed from its own support function; M_K(u) as the maximum
    of the section volume over all translates (whole range of t); principal radii; directions that are not collocation points; directions outside the range;
 4. uniformity in eps: size of the correction and of the solution of the linearized equation for eps = 0.08, ..., 0.005 (Lemma 4).
"""
import sys
import numpy as np
from scipy.special import roots_jacobi, gamma as Gam
from scipy.optimize import brentq

NP, NG = 64, 16                                                     # panels on [0,1], Gauss points per panel
gx, gw = np.polynomial.legendre.leggauss(NG)
edges = np.linspace(0, 1, NP + 1); hw = 0.5 / NP
Yg = (edges[:-1, None] + edges[1:, None]) / 2 + hw * gx[None, :]     # nodes (panel, i)
V = np.polynomial.legendre.legvander(gx, NG - 1); Vi = np.linalg.inv(V)
# integration matrix on a panel: values -> values of the antiderivative at the nodes; and total integral
P1 = np.array([[np.polynomial.legendre.legval(x, np.polynomial.legendre.legint(np.eye(NG)[k])) - np.polynomial.legendre.legval(-1, np.polynomial.legendre.legint(np.eye(NG)[k])) for k in range(NG)] for x in gx]) @ Vi


def cumint(f):
    """antiderivative from 0 at the nodes, for values f at the nodes (panel, i, ...)"""
    inner = hw * np.einsum("ij,pj...->pi...", P1, f); tot = hw * np.einsum("j,pj...->p...", gw, f)
    return inner + (np.cumsum(tot, 0) - tot)[:, None]


def ev(F, y):
    """evaluate a function given at the nodes at points y in [0,1]"""
    y = np.asarray(y); k = np.minimum((y * NP).astype(int), NP - 1); s = (y - (edges[k] + edges[k + 1]) / 2) / hw
    B = np.polynomial.legendre.legvander(s, NG - 1) @ Vi
    return np.einsum("...j,...j->...", B, F[k])


step = lambda t: np.where(t <= 0, 0.0, np.where(t >= 1, 1.0, np.exp(-1 / np.clip(t, 1e-300, None)) / (np.exp(-1 / np.clip(t, 1e-300, None)) + np.exp(-1 / np.clip(1 - t, 1e-300, None)))))


class Problem:
    def __init__(self, d, S0, S1, ya, yb, nb=22, nc=13):
        self.d, self.m = d, (d - 2) / 2
        self.kap2 = np.pi ** ((d - 2) / 2) / Gam(d / 2); self.kap1 = np.pi ** ((d - 1) / 2) / Gam((d + 1) / 2)      # kappa_{d-2}, kappa_{d-1}
        self.gam = 0.5 * (d - 1) * self.kap1                                                                       # |S^{d-2}| / 2
        self.S0, self.S1 = S0, S1
        top = S1 + 0.02; self.beta = step((Yg - ya) / (yb - ya)) * step((0.99 - Yg) / (0.99 - top)); z = np.clip(2 * (Yg - ya) / (0.99 - ya) - 1, -1, 1)
        self.Bs = np.polynomial.chebyshev.chebvander(z, nb - 1) * self.beta[..., None] / (1 + np.arange(nb)) ** 2        # basis of g' (weights: smooth solutions are preferred)
        self.gB = cumint(self.Bs); self.wB = -(d - 1) * cumint(Yg[..., None] * self.Bs)
        self.Sc = (S0 + S1) / 2 - (S1 - S0) / 2 * np.cos(np.pi * np.arange(nc) / (nc - 1))
        tn, tw = roots_jacobi(1600, (d - 4) / 2, (d - 4) / 2); pos = tn > 0; self.tn, self.tw = tn[pos], tw[pos] / tw[pos].sum()

    def var_forms(self):
        self.A2, self.mn = [], []
        for S in self.Sc:
            g = np.stack([ev(self.gB[..., j], S * self.tn) for j in range(self.gB.shape[-1])], -1); mean = self.tw @ g
            self.A2.append((1 - S * S) * (np.einsum("t,tj,tk->jk", self.tw, g, g) - np.outer(mean, mean)))
        self.A2 = np.array(self.A2)

    def second_order(self, c):
        for _ in range(60):
            r = np.einsum("j,sjk,k->s", c, self.A2, c) - 1; J = 2 * np.einsum("sjk,k->sj", self.A2, c)
            dc = np.linalg.lstsq(J, r, rcond=1e-7)[0]; a = min(1.0, 0.5 / max(np.linalg.norm(dc) / np.linalg.norm(c), 1e-300)); c = c - a * dc
            if np.abs(r).max() < 1e-13: break
        self.J = 2 * np.einsum("sjk,k->sj", self.A2, c); return c, np.abs(np.einsum("j,sjk,k->s", c, self.A2, c) - 1).max()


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

    def section(self, x, tau, der=False, n=500):
        """volume of K cap (u^perp + s tau u), x = 1 - s^2; direct integration over the parallels that meet the plane"""
        N = lambda y: x * (1 - y * y) * self.get("p", y) ** 2 - (1 - x) * (tau - self.get("X", y)) ** 2
        yy = np.linspace(-1, 1, 401); v = N(yy); 
        if v.max() <= 0: return 0.0
        i = int(v.argmax()); 
        f1 = lambda c: float(N(np.array([c]))[0])
        root = lambda a, b: b if f1(b) == 0 else brentq(f1, a, b, xtol=1e-15, rtol=1e-15)        # N(a) > 0 >= N(b)
        lo = np.nonzero(v[:i] <= 0)[0]; hi = np.nonzero(v[i:] <= 0)[0]; ym = root(yy[i], yy[lo[-1]] if len(lo) else -1.0); yp = root(yy[i], yy[i + hi[0]] if len(hi) else 1.0)
        al = self.m - 1 if der else self.m; t, wt = roots_jacobi(n, al, al) if (n, al) not in CACHE else CACHE[(n, al)]; CACHE[(n, al)] = (t, wt)
        y = (yp + ym) / 2 + (yp - ym) / 2 * t; Q = N(y) / ((yp - y) * (y - ym)); L = (yp - ym) / 2
        f = Q ** al * self.get("q", y) * ((tau - self.get("X", y)) if der else 1.0)
        val = L ** (2 * al + 1) * (wt @ f)
        return val if der else self.pb.kap2 * x ** ((1 - self.d) / 2) * val

    def M(self, x):
        """maximal section: zero of the derivative; second-order exact"""
        a, b = -0.2, 0.2; fa = self.section(x, a, True)
        t0, t1 = -0.01, 0.01; f0, f1 = self.section(x, t0, True), self.section(x, t1, True)
        for _ in range(30):
            t2 = t1 - f1 * (t1 - t0) / (f1 - f0); t0, f0, t1, f1 = t1, f1, t2, self.section(x, t2, True)
            if abs(t1 - t0) < 1e-13: break
        self.tau = t1; return self.section(x, t1)

    def P(self, x, n=500):
        """volume of K | u^perp from its support function h(v) = H(sqrt(x) y') on the unit sphere of u^perp = R^(d-1), a body of revolution"""
        k = self.d - 1; t, wt = roots_jacobi(n, (k - 3) / 2, (k - 3) / 2) if ("P", n, k) not in CACHE else CACHE[("P", n, k)]; CACHE[("P", n, k)] = (t, wt)
        y = np.sqrt(x) * t; H, dH, ddH = self.get("H", y), self.get("dH", y), self.get("ddH", y); p = H - y * dH; q = p + (1 - t * t) * x * ddH
        sph = 2 * np.pi ** ((k - 1) / 2) / Gam((k - 1) / 2)          # |S^{k-2}|
        return sph / k * (wt @ (H * p ** (k - 2) * q))


CACHE = {}


def run(d, S0, S1, ya, yb, eps_list, **kw):
    from limit_equation import series
    pb = Problem(d, S0, S1, ya, yb, **kw); pb.var_forms()
    # start: cut-off of the global solution, projected on the basis
    from global_solution import solve
    s = solve(d, 0.97 if d == 3 else 0.95); dh = np.polynomial.chebyshev.chebder(s["c"]); Yc = np.minimum(Yg, np.sqrt(s["X"]) * 0.995)
    dg = (s["A"] / Yc + 2 * Yc * (2 / s["X"]) * np.polynomial.chebyshev.chebval(2 * Yc ** 2 / s["X"] - 1, dh)) * pb.beta
    use = Yg.ravel() < S1 + 0.05
    c = np.linalg.lstsq(pb.Bs.reshape(-1, pb.Bs.shape[-1])[use], dg.ravel()[use], rcond=1e-4)[0]
    c, r2 = pb.second_order(c)
    W = np.array([ev(pb.gB @ c, np.array([S]))[0] - pb.tw @ ev(pb.gB @ c, S * pb.tn) for S in pb.Sc])
    print(f"d={d}, range {S0} <= S <= {S1}, g_0 constant for z <= {ya}: residual of (1.1) {r2:.1e}, W_0 in [{W.min():.3f}, {W.max():.3f}], max |w_0| = {np.abs(pb.wB @ c).max():.2f}")
    c0 = c; sv0 = np.linalg.svd(pb.J, compute_uv=False)
    for eps in eps_list:
        c = c0.copy(); hist = []; J = None
        for it in range(12):
            B = Body(pb, eps, c); taus = []; r = []
            for S in pb.Sc: r.append((pb.kap1 - B.M(S * S)) / (pb.gam * eps ** 2) - 1); taus.append(B.tau)
            r = np.array(r); hist.append(np.abs(r).max())
            if hist[-1] < 1e-9 or (it > 3 and hist[-1] > 0.5 * hist[-2]): break
            if J is None:                                            # exact Jacobian: by the envelope theorem at fixed tau
                h = 2e-3; J = np.zeros((len(pb.Sc), len(c)))
                for j in range(len(c)):
                    for sg in (1, -1):
                        e = c.copy(); e[j] += sg * h; Be = Body(pb, eps, e)
                        J[:, j] -= sg * np.array([Be.section(S * S, t) for S, t in zip(pb.Sc, taus)]) / (2 * h * pb.gam * eps ** 2)
                sv = np.linalg.svd(J, compute_uv=False)
            c = c - np.linalg.lstsq(J, r, rcond=1e-9)[0]
        ok = min(B.F[1]["p"].min(), B.F[-1]["p"].min(), B.F[1]["q"].min(), B.F[-1]["q"].min())
        dens = [np.concatenate([(B.F[sg]["p"] ** (d - 2) * B.F[sg]["q"]).ravel() for sg in (1, -1)])]
        inn = np.linspace(S0, S1, 29)[1:-1] + 0.0007; rin = [abs((pb.kap1 - B.M(S * S)) / (pb.gam * eps ** 2) - 1) for S in inn]
        Pp = max(abs(B.P(S * S) / pb.kap1 - 1) for S in np.linspace(0.02, 0.999, 23))
        dcn = np.abs(pb.wB @ (c - c0)).max(); dd = np.abs(pb.Bs @ (c - c0)).max()
        print(f"  eps={eps:.4f}: |M/M_target - 1|/eps^2-scale: start {hist[0]:.1e} -> {hist[-1]:.1e} in {len(hist) - 1} steps (Jacobian: |J_eps - J_0|/|J_0| = {np.linalg.norm(J - pb.J, 2) / sv0[0]:.1e}, smallest singular value {sv[-1]:.2e}, limit {sv0[-1]:.2e}), other directions {max(rin):.1e}; |P_K/kappa - 1| <= {Pp:.1e}; min principal radius {ok:.3f}, density of S_K in [{dens[0].min():.3f}, {dens[0].max():.3f}]; |w - w_0| = {dcn:.2e}, |g' - g_0'| = {dd:.2e}")
        if eps == 0.01 and len(eps_list) > 1:
            worst, worstc = 0, -1
            for S in np.linspace(S0, S1, 7):
                x = S * S; s_ = np.sqrt(1 - x); m0 = B.M(x); T = np.linspace(-1.1, 1.1, 441) / s_; vals = np.array([B.section(x, t, n=80) for t in T]); worst = max(worst, (vals.max() - m0) / m0)
                root = np.clip(vals, 0, None) ** (1 / (d - 1)); pos = root > 0.05; dd2 = np.diff(root, 2)[pos[:-2] & pos[1:-1] & pos[2:]]; worstc = max(worstc, dd2.max())
            print(f"     all translates (441 values of t, 7 directions): max section exceeds the critical one by at most {worst:.1e} (relative); largest second difference of vol^(1/(d-1)): {worstc:.1e}")
            out = [(round(float(S), 3), round(float((pb.kap1 - B.M(S * S)) / (pb.gam * eps ** 2)), 4)) for S in (0.05, S0 - 0.12, S0 - 0.06, S1 + 0.05, S1 + 0.1) if 0 < S < 0.995]
            print(f"     (kappa - M_K)/(gamma eps^2) outside the range: {out}")


if __name__ == "__main__":
    E = (0.02, 0.01, 0.005, 0.0025)
    run(3, 0.42, 0.82, 0.08, 0.40, E)
    run(3, 0.42, 0.82, 0.08, 0.40, (0.01,), nb=32, nc=19)
    run(5, 0.45, 0.78, 0.10, 0.43, E)
    run(6, 0.45, 0.78, 0.10, 0.43, E)
