"""Numerical attack with extremal functions.

For compact K in D and delta > 0 let u_K be the largest function with u <= log^+|z| and u <= -delta on K
(subharmonic, logarithmic growth coefficient <= 1).  By Lemma 1 every admissible u with u <= -delta on K satisfies
u <= u_K, so {u <= -c delta} contains {u_K <= -c delta}: for a given K the function u_K is the worst case.
u_K = U_mu - M, where mu is the equilibrium measure of T u K in the external field -delta*1_K; it is computed here
from the discretised complementarity problem  U_mu - M <= 0 on T, <= -delta on K, equality where mu > 0, mass 1.

usage: envelope_attack.py mode seed ntrials
"""
import sys
import time
import numpy as np
from potcap import Elements, arc_elements, circle_elements, graded_angles, equilibrium, cap_sublevel


def log_Rstar(delta, Lam):
    """log R_*, R_*(Lam + log R_*) = delta (delta <= Lam)"""
    y = np.log(delta) + Lam
    s = max(y - np.log(max(y, 1.0)), 0.3) if y > 1 else np.exp(y) * 0.6
    for _ in range(100):
        g = s + np.log(s) - y
        sn = s - g / (1 + 1 / s)
        s = sn if sn > 0 else s / 2
    return s - Lam


class Env:
    def __init__(self, comps, delta, nK=40, nmin=0.08, growth=0.2):
        """comps: list of (centre, radius)"""
        self.comps, self.delta = comps, delta
        c = np.array([x[0] for x in comps], complex)
        r = np.array([x[1] for x in comps], float)
        eta = 1 - np.abs(c)
        gap = eta - r
        ang = np.angle(c)
        edges = graded_angles(ang, np.maximum(gap, 0.02 * eta), growth=growth, nmin=nmin)
        T, mid, half = arc_elements(edges)
        Ks = []
        for i in range(len(c)):
            dist = np.abs(c - c[i]) - r
            dist[i] = np.inf
            dmin = min(gap[i], dist.min() if len(c) > 1 else np.inf)
            if r[i] < 0.03 * dmin:
                Ks.append(Elements([c[i]], [1.0], [r[i]], [1]))
            else:
                n = int(min(160, max(nK, 6 * r[i] / max(dmin, 1e-3 * r[i]))))
                Ks.append(circle_elements(c[i], r[i], n))
        K = Elements.join(*Ks)
        self.T, self.K, self.nT = T, K, len(T)
        self.all = Elements.join(T, K)
        C = self.all.pot(self.all.p)
        psi = np.concatenate([np.zeros(len(T)), np.full(len(K), -delta)])
        # write mu = s - eta + mu_K with s = normalised arc length, whose potential is exactly log^+|z|; the unknown
        # correction is O(delta), so that the relative accuracy does not deteriorate for tiny delta
        self.s = np.concatenate([half / np.pi, np.zeros(len(K))])
        self.s /= self.s.sum()
        q, self.M = equilibrium(C, psi + C @ self.s, tol=1e-7 * delta)
        self.q = q
        self.dq = q - self.s
        self.CK = C[self.nT:, self.nT:]
        qk, MK = equilibrium(self.CK)
        self.capK = np.exp(MK)
        self.feats, self.fsize = c, r

    def u(self, z):
        return np.log(np.maximum(1.0, np.abs(np.asarray(z).ravel()))) + self.all.potsum(z, self.dq) - self.M

    def cap_level(self, t, eps=0.12, **kw):
        """capacity of {z in D: u_K <= -t}, t < delta; K itself is always counted as inside"""
        def f(z):
            v = self.u(z) + t
            ink = (np.abs(z[:, None] - self.feats[None, :]) <= self.fsize[None, :]).any(1)
            return np.where(ink, -1.0, v)
        return cap_sublevel(f, self.feats, self.fsize, eps=eps, **kw)


def ratios(env, c, eps=0.15):
    L = -np.log(env.capK)
    d = env.delta
    ca = env.cap_level(c * d, eps=eps)
    lA = np.log(ca)
    q2 = lA + c * L - (1 - c) * np.log(min(1.0, d / L))
    q3 = lA + c * L - (1 - c) * log_Rstar(d, L) if d <= L else np.nan
    # Theorem 1 defect
    R = np.minimum(.5, (1 - c) * d) * 10 ** np.linspace(0, -10, 200)
    l = -np.log(R)
    defect = np.max(-lA - (c * L + (1 - c) * l + (R / d) * (L - l)))
    return L, ca, np.exp(q2), np.exp(q3), defect


def random_K(rng):
    n = int(rng.choice([1, 1, 2, 3, 5, 8, 14]))
    mode = rng.integers(0, 4)
    scale = 10 ** rng.uniform(-5, -0.3)
    comps = []
    for _ in range(400):
        if len(comps) == n:
            break
        if mode == 0:       # cluster of size ~scale near 1
            eta = scale * 10 ** rng.uniform(-1.0, 0.3)
            th = scale * rng.normal() * 2
        elif mode == 1:     # spread on the circle
            eta = scale * 10 ** rng.uniform(-1.0, 0.3)
            th = rng.uniform(-np.pi, np.pi)
        elif mode == 2:     # row parallel to the circle, close to it
            eta = scale * 0.05 * 10 ** rng.uniform(-0.3, 0.3)
            th = scale * rng.uniform(-3, 3)
        else:               # radial row
            eta = scale * 10 ** rng.uniform(-2.5, 0.5)
            th = 0.1 * eta * rng.normal()
        eta = min(eta, 0.999)
        r = eta * 10 ** rng.uniform(-9, -0.05) if rng.random() < .5 else eta * 10 ** rng.uniform(-1.0, -0.05)
        z = (1 - eta) * np.exp(1j * th)
        if all(abs(z - w) > 1.3 * (r + s) for w, s in comps):
            comps.append((z, r))
    return comps


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "random"
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    ntr = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    tmax = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0
    rng = np.random.default_rng(seed)
    t0 = time.time()
    if mode == "selftest":
        # Moebius check: single small disc with mass strictly below the critical one: u_K must be m log|phi_a|
        a, m = 0.9, 0.03                      # critical mass (1-a)/(1+a)=0.0526
        d = 0.4
        r = np.exp(-d / m)
        rad = r * (1 - a * a) / (1 - r * r * a * a)
        cen = a * (1 - r * r) / (1 - r * r * a * a)
        e = Env([(cen, rad)], d)
        zz = np.array([0.0, 0.5, 0.8, 0.88 + 0.03j, 0.97, -0.9, 0.99 * np.exp(0.05j)])
        ex = m * np.log(np.abs((zz - a) / (1 - a * zz)))
        print("selftest u_K vs m log|phi_a|:", np.c_[e.u(zz), ex])
        for c in (.2, .5, .8):
            rc = np.exp(-c * d / m)
            print(c, ratios(e, c, 0.08), " exact cap A", rc * (1 - a * a) / (1 - rc * rc * a * a))
        return
    best2, best3, bestd = (9e9, None), (9e9, None), (-9e9, None)
    k = 0
    while k < ntr and time.time() - t0 < tmax:
        comps = random_K(rng)
        d = 10 ** rng.uniform(-3, 1) if rng.random() < .6 else 10 ** rng.uniform(-9, 0.5)
        try:
            e = Env(comps, d)
            if len(e.all) > 2600:
                continue
            for c in rng.choice([.05, .2, .35, .5, .65, .8, .95], 2, replace=False):
                L, ca, q2, q3, df = ratios(e, c)
                if not np.isfinite(q2) or ca <= 0:
                    print("bad", comps, d, c, ca)
                    continue
                rec = (seed, k, d, c, L, ca, len(comps), len(e.all))
                if q2 < best2[0]:
                    best2 = (q2, rec); print("%6.0fs new min q2 %.4f (q3 %.4f, defect %.3f)" % (time.time() - t0, q2, q3, df), rec, flush=True)
                if q3 < best3[0]:
                    best3 = (q3, rec); print("%6.0fs new min q3 %.4f (q2 %.4f, defect %.3f)" % (time.time() - t0, q3, q2, df), rec, flush=True)
                if df > bestd[0]:
                    bestd = (df, rec); print("%6.0fs new max defect %.4f" % (time.time() - t0, df), rec, flush=True)
        except (np.linalg.LinAlgError, MemoryError) as ex:
            print("fail", ex)
        k += 1
    print("DONE trials", k, "time %.0f" % (time.time() - t0))
    print("min q2", best2)
    print("min q3", best3)
    print("max defect (compare C0 = 4.4716)", bestd)


if __name__ == "__main__":
    main()
