"""Symmetric tail functions in weighted value coordinates (better conditioned than Krawtchouk coefficients).

F(j) = w_j^{-1/p} v_j with v = P u, P = orthogonal projector (in R^{n+1}) onto {v : sum_j w_j^{1-1/p} k_m(j) v_j = 0, m < d}
(i.e. F in the symmetric tail space).  Then ||F||_p = ||v||_{l^p},
  ||Delta F||_p = ||M v||_{l^p},  M = W^{1/p} L W^{-1/p}  (L = Ehrenfest generator, tridiagonal, exact),
  ||e^{-t Delta} F||_p = ||N_t v||_{l^p},  N_t = W^{1/p} K_t W^{-1/p}, K_t = Ehrenfest transition kernel (positive entries),
  P(F) = sum_j (M v)_j |v_j|^{p-2} v_j / ||v||_p^p.
Usage: python sym_u.py n out.json d1,d2,... [p1,p2,...]
Evidence only (local optimisation)."""
import sys, json, time
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom
from hs_common import krawtchouk_values, log_binom_weights


def accurate_Q(n, d, p, dps=None, as_mp=False):
    """Orthonormal basis of span{w^{1-1/p} j^i : i < d} (the constraint space in u-coordinates), computed by
    Lanczos on diag(j) in mpmath and rounded to float64.  A float64 QR of w^{1-1/p} k_m is NOT accurate for
    large n and p far from 2 (condition number up to 2^{n|1/2-1/p|}); see verify_sym.py."""
    import mpmath as mp
    if dps is None:
        dps = int(0.31 * n) + 40
    mp.mp.dps = max(mp.mp.dps, dps)
    pm = mp.mpf(p)
    s = np.array([mp.power(mp.binomial(n, j) / mp.power(2, n), 1 - 1 / pm) for j in range(n + 1)], dtype=object)
    jv = np.array([mp.mpf(j) for j in range(n + 1)], dtype=object)
    q = s / mp.sqrt(mp.fsum(s * s))
    q_prev, beta = np.zeros(n + 1, dtype=object), mp.mpf(0)
    cols = [q]
    for _ in range(d - 1):
        z = jv * q - beta * q_prev
        z = z - mp.fsum(z * q) * q
        beta = mp.sqrt(mp.fsum(z * z))
        q_prev, q = q, z / beta
        cols.append(q)
    if as_mp:
        return cols
    return np.array([[float(x) for x in c] for c in cols]).T


class SymU:
    def __init__(self, n, d, p, Vfull=None, accurate=True):
        self.n, self.d, self.p = n, d, p
        if Vfull is None:
            Vfull = krawtchouk_values(n)
        self.Vfull = Vfull
        logw = log_binom_weights(n)
        self.logw = logw
        j = np.arange(n + 1)
        if d > 0 and accurate:
            self.Q = accurate_Q(n, d, p)
        elif d > 0:
            B = np.exp((1 - 1 / p) * logw)[:, None] * Vfull[:, :d]
            Q, _ = np.linalg.qr(B)
            self.Q = Q
        else:
            self.Q = np.zeros((n + 1, 0))
        # M = W^{1/p} L W^{-1/p}
        M = np.zeros((n + 1, n + 1))
        M[j, j] = n / 2.0
        jj = j[1:]
        M[jj, jj - 1] = -(jj / 2.0) * np.exp((logw[jj] - logw[jj - 1]) / p)
        jj = j[:-1]
        M[jj, jj + 1] = -((n - jj) / 2.0) * np.exp((logw[jj] - logw[jj + 1]) / p)
        self.M = M
        self._Nt = {}

    def proj(self, u):
        return u - self.Q @ (self.Q.T @ u)

    def Nt(self, t):
        if t not in self._Nt:
            n, p = self.n, self.p
            rho = np.exp(-t)
            a, b = (1 + rho) / 2, (1 - rho) / 2
            K = np.zeros((n + 1, n + 1))
            for j in range(n + 1):
                x = binom.pmf(np.arange(j + 1), j, a)          # minus-coordinates staying minus
                y = binom.pmf(np.arange(n - j + 1), n - j, b)  # plus-coordinates becoming minus
                K[j] = np.convolve(x, y)
            # N = W^{1/p} K W^{-1/p}
            N = K * np.exp((self.logw[:, None] - self.logw[None, :]) / p)
            self._Nt[t] = N
        return self._Nt[t]


def lp(v, p):
    a = np.abs(v)
    m = a.max()
    if m == 0:
        return -np.inf, np.zeros_like(v)
    s = ((a / m) ** p).sum()
    # gradient of log ||v||_p : |v|^{p-2} v / ||v||_p^p
    g = np.sign(v) * (a / m) ** (p - 1) / (m * s)
    return np.log(m) + np.log(s) / p, g


def obj_ratio(S, A, sense):
    """sense * (log||A P u|| - log||P u||)."""
    def fg(u):
        v = S.proj(u)
        la, ga = lp(A @ v, S.p)
        lb, gb = lp(v, S.p)
        g = S.proj(A.T @ ga - gb)
        return sense * (la - lb), sense * g
    return fg


def obj_poincare(S):
    p = S.p
    def fg(u):
        v = S.proj(u)
        Mv = S.M @ v
        a = np.abs(v)
        m = a.max()
        vs, Mvs = v / m, Mv / m
        phi = np.sign(vs) * np.abs(vs) ** (p - 1)
        num = Mvs @ phi
        den = (np.abs(vs) ** p).sum()
        q = num / den
        gnum = S.M.T @ phi + (p - 1) * (np.abs(vs) ** (p - 2) * Mvs)
        gden = p * phi
        g = S.proj((gnum - q * gden) / den) / m
        return q, g
    return fg


def run_starts(fg, starts, maxiter=6000):
    best_v, best_u = np.inf, None
    def fun(u):
        val, g = fg(u)
        if not (np.isfinite(val) and np.all(np.isfinite(g))):
            return 1e6, np.zeros_like(u)
        r = u @ u - 1.0
        return val + r * r, g + 4 * r * u
    for u0 in starts:
        u0 = u0 / np.linalg.norm(u0)
        v0, _ = fg(u0)
        if np.isfinite(v0) and v0 < best_v:
            best_v, best_u = v0, u0
        res = minimize(fun, u0, jac=True, method="L-BFGS-B", options={"maxiter": maxiter, "gtol": 1e-13})
        u1 = res.x / np.linalg.norm(res.x)
        v1, _ = fg(u1)
        if np.isfinite(v1) and v1 < best_v:
            best_v, best_u = v1, u1
    return best_v, best_u


def starts_for(S, rng, nrand=6):
    n, p, d = S.n, S.p, S.d
    st = []
    kd = np.exp(S.logw / p) * S.Vfull[:, d]           # u of F = k_d
    st.append(S.proj(kd))
    for j0 in sorted(set([0, 1, n // 8, n // 4, (3 * n) // 8, n // 2])):
        e = np.zeros(n + 1)
        e[j0] = 1.0
        st.append(S.proj(e) + 1e-12)
    sd = np.sqrt(n) / 2
    jgrid = np.arange(n + 1)
    for _ in range(nrand):
        # random smooth bulk profile
        c = rng.uniform(n / 2 - 3 * sd, n / 2 + 3 * sd)
        wdt = rng.uniform(0.3, 2.0) * sd
        prof = np.exp(-0.5 * ((jgrid - c) / wdt) ** 2) * rng.standard_normal(n + 1)
        st.append(S.proj(prof) + 1e-12)
    return st


if __name__ == "__main__":
    n = int(sys.argv[1])
    out = sys.argv[2]
    ds = [int(x) for x in sys.argv[3].split(",")]
    ps = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else [1.25, 1.5, 3.0, 4.0, 6.0]
    rng = np.random.default_rng(3)
    Vfull = krawtchouk_values(n)
    data, warm = [], {}
    for d in ds:
        for p in ps:
            t0 = time.time()
            S = SymU(n, d, p, Vfull)
            st = starts_for(S, rng)
            res = {}
            for key in ["W", "P", "H"]:
                stk = st + ([warm[(key, p)]] if (key, p) in warm else [])
                if key == "W":
                    v, u = run_starts(obj_ratio(S, S.M, +1), stk)
                    res[key] = np.exp(v) / d
                elif key == "P":
                    v, u = run_starts(obj_poincare(S), stk)
                    res[key] = v / d
                else:
                    v, u = run_starts(obj_ratio(S, S.Nt(1.0 / d), -1), stk)
                    res[key] = np.exp(-v)
                warm[(key, p)] = u
            rec = dict(n=n, d=d, p=p, W_over_d=res["W"], P_over_d=res["P"], H_at_1_over_d=res["H"],
                       secs=round(time.time() - t0, 2))
            data.append(rec)
            print(json.dumps(rec), flush=True)
        with open(out, "w") as fh:
            json.dump(data, fh, indent=0)
