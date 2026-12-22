# Curated by Paata Ivanisvili
"""Lemmas 1, 2 and 3 of constructor_A7.md for functions f that are NOT superharmonic, so that the error terms with g are present (the constructor tested g = 0).  Evidence only.
lambda = 0: g = M_0 f - f is then smallest, so this is the hardest case for the inequalities of Lemmas 2 and 3 (their left sides do not contain lambda).
f is radial about 0, f = |x|^(2-n) phi(log|x|); all means are computed with exact weights.  Lemma 2: x = 0, D = 1, delta = max(|z|, s) or a rough 1-Lipschitz function of |z|;
the ratio LHS/(eps^2 D^(n-2) A_D f(x) + int_(B(x,11D)) g/delta^2) is maximized over random f, then by a random local search; it must stay bounded for eps -> 0 and s -> 0.
Lemma 3: Y = {0}, x at distance d or 0; the smallest value of [A_2d f(x) + int g/max(|w|,t)^2 d^(2-n)] / [(t/d)^(n-2) (A_t f(0) - A_t A_Lt A_Lt f(0))] must stay away from 0."""
import numpy as np, sys
from radial_minimize_n import cellweights
rng = np.random.default_rng(7); dl = .05; lo, hi = -9.0, 5.0; x = np.arange(int(round((hi - lo)/dl)) + 1)*dl + lo; N = len(x); rho = np.exp(x)

class Op:
    """matrix of f -> A_{r(|z|)} f(z) for radial functions; the relative radius q = r/|z| may depend on z; acts on phi"""
    def __init__(self, n):
        self.n = n; self.lq = np.concatenate([np.linspace(-6.5, -3, 15), np.linspace(-2.9, 3, 119)]); a, b = int(4.0/dl), int(4.0/dl); self.a = a
        self.E = (np.arange(-a, b + 1) - .5)*dl; self.K = np.array([cellweights(n, 1., np.exp(q), self.E) for q in self.lq])
        self.pad = np.pad
    def apply(self, phi, q):        # q = r/|z| at the grid points
        P = np.concatenate([np.exp((self.n - 2)*np.arange(-self.a, 0)*dl)*phi[0], phi, np.zeros(self.K.shape[1] - self.a)])     # f constant near 0
        S = np.lib.stride_tricks.sliding_window_view(P, self.K.shape[1])[:N]; u = np.clip(np.log(q), self.lq[0], self.lq[-1] - 1e-9); j = np.searchsorted(self.lq, u, 'right') - 1; j = np.clip(j, 0, len(self.lq) - 2)
        w = (u - self.lq[j])/(self.lq[j + 1] - self.lq[j]); K = (1 - w)[:, None]*self.K[j] + w[:, None]*self.K[j + 1]; return (K*S).sum(1)
    def M0(self, phi):
        P = np.concatenate([np.exp((self.n - 2)*np.arange(-self.a, 0)*dl)*phi[0], phi, np.zeros(self.K.shape[1] - self.a)])
        S = np.lib.stride_tricks.sliding_window_view(P, self.K.shape[1])[:N]; return np.maximum((S@self.K.T).max(1), phi)

def rand_phi(n):
    k = rng.integers(1, 7); L = np.zeros(N) + 10.0**rng.uniform(-5, -1)
    for _ in range(k): L = np.maximum(L, 10**rng.uniform(-3, 0)*np.exp(-np.abs((x - rng.uniform(-7, 1))/rng.uniform(.05, 3))**rng.choice([1, 2, 6])))
    if rng.random() < .3: L = L*np.exp(rng.uniform(-1.5, 1.5)*x)
    return L/L.max()

def lemma2(op, phi, eps, s, rough):
    n = op.n; d = np.maximum(rho, np.exp(s))
    if rough: d = np.minimum.reduce([np.maximum(np.abs(rho - c), t) for c, t in rough] + [np.maximum(rho, .3)])
    d = np.minimum(d, 12.0); g = op.M0(phi) - phi; T = op.apply(phi, eps*d/rho); v = rho**2*dl    # |z|^(2-n) |z|^(n-1) d|z| = |z|^2 dlog|z|
    A = np.sum((phi*v)[rho < 1])*n; lhs = np.sum((np.maximum(phi - T, 0)*v/d**2)[rho < 3]); return lhs/(eps*eps*A/n + np.sum((g*v/d**2)[rho < 11]))

if __name__ == "__main__":
    for n in (3, 4, 5):
        op = Op(n); sup = np.where(x < -3, np.exp((n - 2)*(x + 3)), 1.0)*(x < 4.0); g0 = (op.M0(sup) - sup)[x < 1.0].max(); print(f"n={n} control: M_0 f - f for min(1,|x|^(2-n)): {g0:.1e}", flush=True)
        for eps in (.5, .1, .02):
            best = (0, None)
            for tr in range(250):
                phi = rand_phi(n); s = rng.uniform(-6, 0); rough = None if tr % 2 else [(10**rng.uniform(-2.5, .3), 10**rng.uniform(-3, -1)) for _ in range(rng.integers(1, 5))]
                q = lemma2(op, phi, eps, s, rough)
                if q > best[0]: best = (q, phi, s, rough)
            q, phi, s, rough = best; r0 = q
            for it in range(500):
                b = np.exp(rng.normal()*.5*np.exp(-((x - rng.uniform(-7, 2.4))/rng.uniform(.05, 1.5))**2)); t = phi*b; q1 = lemma2(op, t, eps, s, rough)
                if q1 > q: q, phi = q1, t
            print(f"n={n} Lemma 2, eps={eps}: largest ratio, random {r0:.2f}, after local search {q:.2f}", flush=True)
        for Lam in (1., 3., 10.):
            best = (9e9, None)
            def lem3(phi, lt):
                t = np.exp(lt); d = 1.0; g = op.M0(phi) - phi
                h = phi.copy()
                for _ in range(2): h = op.apply(h, np.minimum(Lam*t/rho, np.exp(2.99)))
                h = np.where(rho < Lam*t*.08, np.interp(np.log(Lam*t*.08), x, h/rho**(n - 2))*rho**(n - 2), h)     # near 0 the means are constant
                v = rho**2*dl; i = rho < t; At = n*np.sum((phi*v)[i])/t**n; Ah = n*np.sum((h*v)[i])/t**n; num = n*np.sum((phi*v)[rho < 2])/2**n + np.sum((g*v/np.maximum(rho, t)**2)[rho < 20])
                den = t**(n - 2)*(At - Ah); return num/den if den > 0 else 9e9
            for tr in range(250):
                lt = rng.uniform(-6, -np.log(4*(2*Lam + 1))); phi = rand_phi(n); q = lem3(phi, lt)
                if q < best[0]: best = (q, phi, lt)
            q, phi, lt = best; r0 = q
            for it in range(400):
                b = np.exp(rng.normal()*.5*np.exp(-((x - rng.uniform(-7, 2.4))/rng.uniform(.05, 1.5))**2)); q1 = lem3(phi*b, lt)
                if q1 < q: q, phi = q1, phi*b
            print(f"n={n} Lemma 3, Lambda={Lam:.0f}: smallest ratio, random {r0:.3f}, after local search {q:.3f}", flush=True)
