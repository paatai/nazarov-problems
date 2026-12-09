"""Hostile audit B: adversarial search against Theorem VW, case (b) (arbitrary frequency sets per component).

h_j(t) = sum_k c_{jk} e^{i lam_{jk} t}, lam_{jk} in [0, Lam] free for each component j (no common frequency set).
Irregular period: W_i = [iT,(i+1)T], T = 1/(4K), containing a grid point with ||h'|| > K ||h||.
We hill-climb (incremental per-component updates) to MAXIMIZE the number of irregular periods, for growing m,
and also evaluate hand-made 'dominance switching' constructions.  Theorem VW predicts a bound C (s+Lam+1)/theta
independent of m; what we look for is growth of the best count with m.

Run: OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 vw_adv_b.py
"""
import sys
import numpy as np


class Vec:
    def __init__(self, lam, c, t):
        self.lam, self.c, self.t = lam.copy(), c.copy(), t
        m = lam.shape[0]
        self.H2 = np.zeros((m, t.size))
        self.D2 = np.zeros((m, t.size))
        for j in range(m):
            self._upd(j)

    def comp(self, j, lam=None, c=None):
        lam = self.lam[j] if lam is None else lam
        c = self.c[j] if c is None else c
        E = np.exp(1j * np.outer(lam, self.t))
        return np.abs(c @ E) ** 2, np.abs((1j * lam * c) @ E) ** 2

    def _upd(self, j):
        self.H2[j], self.D2[j] = self.comp(j)


def score(H2s, D2s, K, npar, per):
    psi2 = D2s / np.maximum(H2s, 1e-300)
    mx = np.zeros(npar)
    np.maximum.at(mx, per, psi2)
    cnt = int(np.sum(mx > K * K))
    return cnt, cnt + 1e-3 * np.sum(np.minimum(np.sqrt(mx) / K, 1.0))


def climb(m, s, Lam, K, iters, seed):
    rng = np.random.default_rng(seed)
    T = 1.0 / (4 * K)
    npar = int(np.floor(1 / T))
    t = (np.arange(npar * 16) + 0.5) * (T / 16)
    per = np.minimum((t / T).astype(int), npar - 1)
    lam = rng.uniform(0, Lam, (m, s))
    c = rng.standard_normal((m, s)) + 1j * rng.standard_normal((m, s))
    v = Vec(lam, c, t)
    H2s, D2s = v.H2.sum(0), v.D2.sum(0)
    cnt, sc = score(H2s, D2s, K, npar, per)
    step = 0.3
    best = cnt
    for it in range(iters):
        j = rng.integers(m)
        lam_j, c_j = v.lam[j].copy(), v.c[j].copy()
        r = rng.random()
        k = rng.integers(s)
        if r < 0.45:
            c_j[k] *= np.exp(step * (rng.normal() + 1j * rng.normal()))
        elif r < 0.75:
            lam_j[k] = np.clip(lam_j[k] + step * Lam * 0.1 * rng.normal(), 0, Lam)
        elif r < 0.9:
            # try to create a zero of h_j near a random point (balance two coefficients)
            tau = rng.uniform(0, 1)
            k2 = (k + 1 + rng.integers(s - 1)) % s if s > 1 else k
            rest = sum(c_j[q] * np.exp(1j * lam_j[q] * tau) for q in range(s) if q != k)
            c_j[k] = -rest / np.exp(1j * lam_j[k] * tau) * (1 + 1e-3 * rng.normal())
        else:
            c_j *= np.exp(step * 2 * rng.normal())
        h2, d2 = v.comp(j, lam_j, c_j)
        H2n = H2s - v.H2[j] + h2
        D2n = D2s - v.D2[j] + d2
        cnt2, sc2 = score(H2n, D2n, K, npar, per)
        if sc2 >= sc:
            v.lam[j], v.c[j], v.H2[j], v.D2[j] = lam_j, c_j, h2, d2
            H2s, D2s, cnt, sc = H2n, D2n, cnt2, sc2
            best = max(best, cnt)
        if it % 400 == 399:
            step *= 0.8
            H2s, D2s = v.H2.sum(0), v.D2.sum(0)  # resync against drift
    return best, npar


def dominance_construction(m, s, Lam, K):
    """Components that dominate in different sub-intervals and each vanish there.
    h_j(t) = w_j * e^{i b_j t} * prod_{k<s-1} (e^{i mu t} - e^{i mu z_jk}), mu = Lam/(s-1), with zeros z_jk placed in the
    j-th sub-interval, and weights chosen so that the j-th component is largest on its own sub-interval."""
    T = 1.0 / (4 * K)
    npar = int(np.floor(1 / T))
    t = (np.arange(npar * 16) + 0.5) * (T / 16)
    per = np.minimum((t / T).astype(int), npar - 1)
    mu = Lam / max(s - 1, 1)
    H2s = np.zeros_like(t)
    D2s = np.zeros_like(t)
    for j in range(m):
        centre = (j + 0.5) / m
        z = centre + 0.3 / m * np.linspace(-1, 1, s - 1) if s > 2 else np.array([centre])
        h = np.ones_like(t, dtype=complex)
        dh = np.zeros_like(t, dtype=complex)
        for zk in z:
            f = np.exp(1j * mu * t) - np.exp(1j * mu * zk)
            df = 1j * mu * np.exp(1j * mu * t)
            dh = dh * f + h * df
            h = h * f
        H2s += np.abs(h) ** 2
        D2s += np.abs(dh) ** 2
    cnt, _ = score(H2s, D2s, K, npar, per)
    return cnt, npar


if __name__ == "__main__":
    iters = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    print("adversarial hill-climb, case (b): independent frequency sets per component")
    for s, Lam in [(2, 10.0), (3, 20.0)]:
        for K in [200]:
            for m in [1, 2, 4, 8, 16]:
                res = [climb(m, s, Lam, K, iters, seed) for seed in range(2)]
                best = max(r[0] for r in res)
                npar = res[0][1]
                print(f"s={s} Lam={Lam:5.1f} K={K} m={m:3d}: best #irregular = {best:4d} of {npar}  "
                      f"(best/(s+Lam+1) = {best/(s+Lam+1):.2f})", flush=True)
    print("dominance-switching constructions (zeros of component j placed in the j-th subinterval)")
    for s, Lam in [(2, 10.0), (3, 20.0), (4, 40.0)]:
        for m in [1, 2, 4, 8, 16, 32]:
            cnt, npar = dominance_construction(m, s, Lam, 200)
            print(f"s={s} Lam={Lam:5.1f} K=200 m={m:3d}: #irregular = {cnt:4d} of {npar}  (/(s+Lam+1) = {cnt/(s+Lam+1):.2f})",
                  flush=True)
