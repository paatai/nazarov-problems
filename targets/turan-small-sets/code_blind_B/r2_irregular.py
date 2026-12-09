"""R2 (vector Lemma W) numerics -- evidence only.

h = (h_0..h_{m-1}), h_j in E_s with frequencies in [0, Lam] (frequency sets differ with j).
For K>0, theta<=1/4: T = theta/K, W_i = [iT,(i+1)T], 0<=i<floor(1/T); W_i irregular if
||h'(tau)|| > K ||h(tau)|| for some tau in W_i.  Claim: #irregular <= C_V (s+Lam+1)/theta, C_V absolute.

We report  rho = #irregular * theta / (s+Lam+1)  over a grid of K and theta, for several m.
Families of h_j (all genuinely in E_s with spread <= Lam):
  'random'  : random frequencies in [0,Lam], complex Gaussian coefficients;
  'nearpoly': h_j(t) = e^{i mu_j t} prod_k (u_eps(t) - z_jk), u_eps(t) = (e^{i eps t}-1)/(i eps),
              zeros z_jk = a + i b with a uniform in [0,1], |b| tiny (zeros hugging I), eps_j <= Lam/(s-1);
  'twoterm' : s = 2, h_j = e^{i al t} - r e^{i be t}, |r| ~ 1, (zeros near the real axis, spacing 2pi/|al-be|);
  'samezero': all h_j vanish (nearly) at the same s-1 points, different slow factors (worst case for
              simultaneous vanishing).
The maximum of ||h'||/||h|| on each cell is located by a fine grid plus local refinement.
"""
import sys
import numpy as np
from scipy.optimize import minimize_scalar


def u_eps(t, eps):
    return (np.exp(1j * eps * t) - 1) / (1j * eps)


def du_eps(t, eps):
    return np.exp(1j * eps * t)


class Family:
    def __init__(self, kind, m, s, Lam, rng):
        self.kind, self.m, self.s, self.Lam = kind, m, s, Lam
        if kind == "random":
            self.fr = rng.uniform(0, Lam, size=(m, s))
            self.co = (rng.standard_normal((m, s)) + 1j * rng.standard_normal((m, s))) * np.exp(rng.uniform(-3, 3, (m, 1)))
        elif kind == "twoterm":
            assert s == 2
            al = rng.uniform(0, Lam, m)
            be = rng.uniform(0, Lam, m)
            self.fr = np.stack([al, be], 1)
            r = np.exp(rng.uniform(-1e-3, 1e-3, m)) * np.exp(1j * rng.uniform(0, 2 * np.pi, m))
            self.co = np.stack([np.ones(m), -r], 1) * np.exp(rng.uniform(-3, 3, (m, 1)))
        elif kind in ("nearpoly", "samezero"):
            self.eps = rng.uniform(0.05, 1.0, m) * Lam / max(s - 1, 1) * 0.5
            self.mu = rng.uniform(0, 1, m) * (Lam - (s - 1) * self.eps)
            if kind == "nearpoly":
                a = rng.uniform(0, 1, (m, s - 1))
            else:
                a = np.tile(rng.uniform(0, 1, (1, s - 1)), (m, 1)) + rng.uniform(-1e-4, 1e-4, (m, s - 1))
            b = rng.uniform(-1e-3, 1e-3, (m, s - 1))
            self.z = a + 1j * b
            self.scale = np.exp(rng.uniform(-3, 3, m))
        else:
            raise ValueError(kind)

    def eval(self, t):
        """returns h (m,len t), h' (m, len t)"""
        t = np.atleast_1d(t)
        if self.kind in ("random", "twoterm"):
            E = np.exp(1j * self.fr[:, :, None] * t[None, None, :])
            h = np.einsum("js,jst->jt", self.co, E)
            dh = np.einsum("js,jst->jt", self.co * 1j * self.fr, E)
            return h, dh
        # product form
        m, s = self.m, self.s
        U = u_eps(t[None, :], self.eps[:, None])  # (m,T)
        dU = du_eps(t[None, :], self.eps[:, None])
        F = U[:, None, :] - self.z[:, :, None]  # (m,s-1,T)
        prodF = np.prod(F, axis=1)
        # derivative of product: sum_k prod_{l!=k} F_l * dU
        dprod = np.zeros_like(prodF)
        for k in range(s - 1):
            others = np.prod(np.delete(F, k, axis=1), axis=1) if s - 1 > 1 else np.ones_like(prodF)
            dprod += others * dU
        ph = np.exp(1j * self.mu[:, None] * t[None, :])
        h = self.scale[:, None] * ph * prodF
        dh = self.scale[:, None] * ph * (1j * self.mu[:, None] * prodF + dprod)
        return h, dh

    def ratio(self, t):
        h, dh = self.eval(t)
        nh = np.sqrt(np.sum(np.abs(h) ** 2, axis=0))
        nd = np.sqrt(np.sum(np.abs(dh) ** 2, axis=0))
        return nd / np.maximum(nh, 1e-300)


def irregular_counts(fam, Ks, thetas, N=200_000):
    t = np.linspace(0, 1, N + 1)
    rho = np.concatenate([fam.ratio(t[i:i + 20000]) for i in range(0, len(t), 20000)])
    # local refinement at local maxima of rho
    idx = np.where((rho[1:-1] >= rho[:-2]) & (rho[1:-1] >= rho[2:]))[0] + 1
    # keep the largest few thousand local maxima
    if len(idx) > 4000:
        idx = idx[np.argsort(rho[idx])[-4000:]]
    pts, vals = [t, ], [rho, ]
    rp, rv = [], []
    for i in idx:
        lo, hi = t[max(i - 1, 0)], t[min(i + 1, N)]
        res = minimize_scalar(lambda x: -fam.ratio(np.array([x]))[0], bounds=(lo, hi), method="bounded",
                              options={"xatol": 1e-13})
        rp.append(res.x)
        rv.append(-res.fun)
    allt = np.concatenate([t, np.array(rp)])
    allv = np.concatenate([rho, np.array(rv)])
    out = {}
    for th in thetas:
        for K in Ks:
            T = th / K
            nper = int(np.floor(1 / T))
            if nper == 0:
                out[(th, K)] = 0
                continue
            cell = np.minimum((allt / T).astype(np.int64), nper)  # cell index; points at iT belong to two cells
            irr = np.zeros(nper + 1, bool)
            mask = allv > K
            irr[cell[mask]] = True
            # endpoints iT also belong to W_{i-1}
            on_edge = mask & (np.abs(allt / T - np.round(allt / T)) < 1e-12)
            e = np.round(allt[on_edge] / T).astype(np.int64) - 1
            irr[e[(e >= 0)]] = True
            out[(th, K)] = int(np.sum(irr[:nper]))
    return out, float(np.max(allv))


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    Ks = np.geomspace(1, 3000, 25)
    thetas = [0.25, 1 / 16]
    print("rho = max_K #irregular*theta/(s+Lam+1);  (also max over K of #irregular)")
    for kind, s, Lam in [("random", 4, 10.0), ("twoterm", 2, 40.0), ("nearpoly", 5, 4.0), ("samezero", 5, 4.0),
                         ("nearpoly", 8, 2.0)]:
        for m in [1, 10, 100, 400]:
            best = {th: (0, 0, 0) for th in thetas}
            for rep in range(3):
                fam = Family(kind, m, s, Lam, rng)
                cnt, mx = irregular_counts(fam, Ks, thetas)
                for th in thetas:
                    for K in Ks:
                        r = cnt[(th, K)] * th / (s + Lam + 1)
                        if r > best[th][0]:
                            best[th] = (r, cnt[(th, K)], K)
            line = f"{kind:9s} s={s} Lam={Lam:5.1f} m={m:4d}: " + "  ".join(
                f"theta={th:.4f}: rho={best[th][0]:.3f} (#={best[th][1]} at K={best[th][2]:.1f})" for th in thetas)
            print(line, flush=True)
