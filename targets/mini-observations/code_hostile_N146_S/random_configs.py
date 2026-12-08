"""Hostile numerical search for small |F|/phi(|E|) (evidence only; Theorem S says >= kappa2 = 4^-c e^(-2/delta0)/32).

u(x) = sum_j m_j log|x - z_j| + G(x) + C on [0,1], normalised so that max_[0,1] u = 0.
Sublevel sets are computed per half-gap between breakpoints (0, 1, real atoms in [0,1]) with a parametrisation
x = b + e^s near the breakpoint b (so components adjacent to atoms of size e^-700 are resolved) plus a uniform grid;
crossings refined by brentq; component lengths combined in log scale.
Families: (a) atoms m at 0 and 1-m at 1 [catalog]; (b) m at 0 and 1-m at 2 [first-pass O2']; (c) the endpoint example
discretised (atom m at 0, the continuous part replaced by n equal atoms at its quantiles: a polynomial times x^(mn));
(d) random atoms (real in [-0.2,1.2], at 0, or complex with |Im| >= 0.02); (e) perturbations of the endpoint example:
atom moved to p0 != 0, or continuous part on [b,1] with b != m^2 (mass m' = sqrt(b) of the reflected part, m <= m').
"""
import numpy as np
from scipy.optimize import brentq, minimize_scalar

rng = np.random.default_rng(20261208)
NL1, NL2 = 1200, 2500


def arcsine_pot(x, al, be):
    """U^{lambda_[al,be]}(x) for real x (P4)."""
    tau = np.abs(2 * x - al - be) / (be - al)
    return np.log((be - al) / 4) + np.arccosh(np.maximum(1.0, tau))


def make_G_endpoint(b, mp_):
    """potential of lambda_[b,1] - mp_ * (image of lambda_[1,1/b] under w -> 1/w), real x > 0."""
    U0 = arcsine_pot(0.0, 1.0, 1.0 / b)

    def G(x):
        x = np.asarray(x, dtype=float)
        return arcsine_pot(x, b, 1.0) - mp_ * (np.log(np.abs(x)) + arcsine_pot(1.0 / x, 1.0, 1.0 / b) - U0)
    return G


class Config:
    def __init__(self, z, m, G=None, name=""):
        self.z = np.asarray(z, dtype=complex)
        self.m = np.asarray(m, dtype=float)
        self.G = G
        self.name = name
        real = np.abs(self.z.imag) < 1e-15
        br = set([0.0, 1.0])
        for zz, r in zip(self.z, real):
            if r and 0.0 <= zz.real <= 1.0:
                br.add(float(zz.real))
        self.br = np.array(sorted(br))
        self.C = 0.0
        self.C = -self.max_u()

    def u_param(self, b, sign, s, exact_atom=True):
        """u at x = b + sign*e^s (vectorised in s)."""
        s = np.asarray(s, dtype=float)
        x = b + sign * np.exp(s)
        val = np.zeros_like(x)
        for zz, mm in zip(self.z, self.m):
            if exact_atom and abs(zz.imag) < 1e-15 and zz.real == b:
                val += mm * s
            else:
                val += mm * np.log(np.abs(x - zz))
        if self.G is not None:
            val += self.G(x)
        return val + self.C

    def halves(self):
        for k in range(len(self.br) - 1):
            b0, b1 = self.br[k], self.br[k + 1]
            h = (b1 - b0) / 2
            if h <= 0:
                continue
            s = np.concatenate([np.linspace(-740, np.log(h) - 4, NL1), np.log(np.linspace(h * np.exp(-4), h, NL2))[1:]])
            yield b0, +1, s
            yield b1, -1, s

    def max_u(self):
        best, arg = -np.inf, None
        for b, sg, s in self.halves():
            v = self.u_param(b, sg, s)
            i = int(np.argmax(v))
            if v[i] > best:
                best, arg = v[i], (b, sg, s, i)
        b, sg, s, i = arg
        lo, hi = s[max(i - 1, 0)], s[min(i + 1, len(s) - 1)]
        if hi > lo:
            r = minimize_scalar(lambda q: -float(self.u_param(b, sg, np.array([q]))[0]), bounds=(lo, hi), method="bounded",
                                options={"xatol": 1e-13})
            best = max(best, -r.fun)
        return best

    def log_sublevel(self, t):
        logs = []
        for b, sg, s in self.halves():
            f = self.u_param(b, sg, s) + t
            neg = f <= 0
            if not neg.any():
                continue
            fun = lambda q: float(self.u_param(b, sg, np.array([q]))[0] + t)
            i = 0
            n = len(s)
            while i < n:
                if not neg[i]:
                    i += 1
                    continue
                j = i
                while j + 1 < n and neg[j + 1]:
                    j += 1
                s_lo = -np.inf if i == 0 else brentq(fun, s[i - 1], s[i], xtol=1e-14)
                s_hi = s[-1] if j == n - 1 else brentq(fun, s[j], s[j + 1], xtol=1e-14)
                if s_lo == -np.inf:
                    logs.append(s_hi)
                else:
                    logs.append(s_hi + np.log1p(-np.exp(s_lo - s_hi)))
                i = j + 1
        if not logs:
            return -np.inf
        L = np.array(logs)
        mx = L.max()
        return mx + np.log(np.exp(L - mx).sum())


def log_phi(lt, c):
    return c * lt - 2 * (1 - c) * np.log(-lt)


def evaluate(cfg, deltas, cs, rec):
    for d in deltas:
        lE = cfg.log_sublevel(d)
        if not (lE <= -2):
            continue
        for c in cs:
            lF = cfg.log_sublevel(c * d)
            r = np.exp(lF - log_phi(lE, c))
            kap2 = 4 ** (-c) * np.exp(-2 / d) / 32
            key = (d, c)
            if key not in rec or r < rec[key][0]:
                rec[key] = (r, cfg.name, lE, r / kap2)


def endpoint_quantile_atoms(m, n):
    a = m * m
    th = (np.arange(n) + 0.5) / n * (np.pi / 2)
    # cdf of the continuous part in th-variable (t = a + (1-a) sin^2 th): density 2(1-a) sin^2(th)/(pi t)/(1-m)
    grid = np.linspace(0, np.pi / 2, 200001)
    t = a + (1 - a) * np.sin(grid) ** 2
    dens = 2 * (1 - a) * np.sin(grid) ** 2 / (np.pi * t)
    cdf = np.concatenate([[0], np.cumsum((dens[1:] + dens[:-1]) / 2 * np.diff(grid))])
    cdf /= cdf[-1]
    q = (np.arange(n) + 0.5) / n
    thq = np.interp(q, cdf, grid)
    return a + (1 - a) * np.sin(thq) ** 2


if __name__ == "__main__":
    deltas = [0.5, 1.0, 2.0]
    cs = [0.25, 0.5, 0.75]
    print("Exact endpoint family limit (2 delta/e)^(2(1-c)):")
    for d in deltas:
        print("  delta", d, [round((2 * d / np.e) ** (2 * (1 - c)), 4) for c in cs])
    fams = {}
    # (a), (b)
    for name, far in [("a:atoms 0,1", 1.0), ("b:atoms 0,2", 2.0)]:
        rec = {}
        for m in [0.3, 0.1, 0.03, 0.01, 0.003]:
            evaluate(Config([0, far], [m, 1 - m], name=f"{name} m={m}"), deltas, cs, rec)
        fams[name] = rec
    # (c) discretised endpoint example (polynomial-type)
    rec = {}
    for m in [0.2, 0.1, 0.05]:
        for n in [100, 400]:
            pts = endpoint_quantile_atoms(m, n)
            cfg = Config(np.concatenate([[0.0], pts]), np.concatenate([[m], np.full(n, (1 - m) / n)]), name=f"c:disc m={m} n={n}")
            evaluate(cfg, deltas, cs, rec)
    fams["c:discretised endpoint"] = rec
    # (e) perturbations of the exact endpoint example
    rec = {}
    for m in [0.2, 0.1, 0.05]:
        a = m * m
        for p0f in [0.0, -1e-3, -0.1, 0.1, 0.5]:
            G = make_G_endpoint(a, m)
            cfg = Config([p0f * a], [m], G=G, name=f"e:p0={p0f}*m^2 m={m}")
            evaluate(cfg, deltas, cs, rec)
        for bf in [0.5, 0.8, 1.25, 2.0]:
            b = bf * a
            mp_ = np.sqrt(b)
            if mp_ < m or b >= 1:
                mm = min(m, mp_)
            else:
                mm = m
            G = make_G_endpoint(b, mp_)
            cfg = Config([0.0], [mm], G=G, name=f"e:b={bf}*m^2 m={mm:.4f} m'={mp_:.4f}")
            evaluate(cfg, deltas, cs, rec)
    fams["e:perturbed endpoint"] = rec
    # (d) random
    rec = {}
    for trial in range(1500):
        N = rng.integers(1, 7)
        z = []
        for _ in range(N):
            r = rng.uniform()
            if r < 0.25:
                z.append(0.0)
            elif r < 0.75:
                z.append(rng.uniform(-0.2, 1.2))
            else:
                z.append(rng.uniform(-0.2, 1.2) + 1j * rng.choice([-1, 1]) * rng.uniform(0.02, 0.5))
        m = rng.dirichlet(np.ones(N) * 0.5) * rng.uniform(0.3, 1.0)
        try:
            cfg = Config(z, m, name=f"d:trial {trial}")
            evaluate(cfg, deltas, cs, rec)
        except Exception as ex:
            print("trial", trial, "error", ex)
    fams["d:random"] = rec
    for fam, rec in fams.items():
        print(f"\n== family {fam}: minimum over the family of |F|/phi(|E|) (only configurations with |E| <= e^-2)")
        for key in sorted(rec):
            r, name, lE, rk = rec[key]
            print(f"   delta={key[0]:<4} c={key[1]:<5} min ratio={r:9.4f}  at [{name}], log|E|={lE:9.3f}; ratio/kappa2={rk:10.1f}")
