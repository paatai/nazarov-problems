#!/usr/bin/env python3
"""Independent audit numerics for targets/kostlan-variance-lower/constructor_A.md (case S^2).

Sampler (exact up to dropping modes mu > 7 sqrt(n), whose relative variance is < e^{-24}):
with c = north pole and polar angles (theta, phi) about c,
  (x.y)^n = sum_l binom(n,l) (cos th cos th')^(n-l) (sin th sin th')^l cos^l(phi-phi'),
  cos^l(psi) = 2^-l sum_{mu = l mod 2} binom(l,(l+mu)/2) e^{i mu psi},
so  f = sum_{l, mu>=0, mu=l mod 2} sqrt(c_{l,mu}) cos^(n-l)th sin^l th (a_{l,mu} cos mu phi + b_{l,mu} sin mu phi),
c_{l,mu} = binom(n,l) 2^-l binom(l,(l+mu)/2) (times 2 if mu>0), a, b iid N(0,1).
The (l,mu) = (0,0) term is f(c) K_c with K_c = cos^n th; the rest, bg, is exactly f conditioned on f(c)=0
(covariance K - K_c (x) K_c) and is independent of f(c).

Theorem 2 set-up (a = 1/2): phi = bg + sqrt(1-a^2) zeta K_c, h_s = phi + a s K_c, h_xi =_d f_n for xi ~ N(0,1);
g = phi + a (t chi + xi (1-chi)) K_c with chi = chi0(r - R'), r = chart radius sqrt(n) tan(dist to {c,-c});
R' from (9.1) with m = 2:  a (t+1) R'^4 exp(-R'^2/2) = 1.  B = two caps of chart radius R'+1 (snapped to a grid ring).
Per sample we record N(f_n) (= N(h_xi)), N(bg + y K_c) for y in YS, and for each t in TS:
N(h_t), N(g), N_in = N(h_xi; B°), crit = #Crit(g; B°) (winding numbers of the gradient), bd = #(Z(g) cap dB),
and the slack of the accounting inequality (Theorem 3 with s0 = xi, s1 = t):
  N(h_t) - N(h_xi) <= #Z^{-1}(0) + crit + bd - N_in,    using |N(h_t) - N(g)| as a lower bound for #Z^{-1}(0).
Counting: piecewise-linear interpolant on the triangulated latitude-longitude mesh (poles + Nt rings x Np);
#nodal curves = #sign components - 1 on S^2.
Usage: nice -n 10 python3 bigbump_audit_s2.py n M seed outfile   (single thread)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import sys
import time
import numpy as np
from scipy.special import gammaln
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.optimize import brentq

A_BUMP = 0.5
YS = [2.0, 4.0, 1e2, 1e4, 1e8, 1e16]
TS_T = [1e2, 1e4, 1e8]          # values of T = a t


def chi0(s):
    s = np.asarray(s, float)
    out = np.where(s <= 0, 1.0, 0.0)
    mid = (s > 0) & (s < 1)
    sm = s[mid]
    A = np.exp(-1.0 / (1.0 - sm))
    B = np.exp(-1.0 / sm)
    out[mid] = A / (A + B)
    return out


def dchi0(s):
    s = np.asarray(s, float)
    out = np.zeros_like(s)
    mid = (s > 0) & (s < 1)
    sm = s[mid]
    A = np.exp(-1.0 / (1.0 - sm))
    B = np.exp(-1.0 / sm)
    dA = -A / (1.0 - sm) ** 2
    dB = B / sm ** 2
    out[mid] = (dA * B - A * dB) / (A + B) ** 2
    return out


def rprime_of_t(t, m=2):
    T1 = A_BUMP * (t + 1.0)
    fun = lambda R: np.log(T1) + (m + 2) * np.log(R) - R * R / 2.0
    return brentq(fun, 2.0, 200.0)


class KostlanS2:
    def __init__(self, n, h=0.3):
        self.n = n
        L = np.sqrt(n)
        Nt = int(np.ceil(np.pi * L / h))
        if Nt % 2 == 1:
            Nt += 1                     # avoid theta = pi/2 exactly
        Np = int(np.ceil(2 * np.pi * L / h))
        self.mu_max = min(n, int(np.ceil(7 * L)))
        Np = max(Np, 2 * self.mu_max + 2)
        Np += Np % 2
        assert 2 * self.mu_max < Np
        self.Nt, self.Np = Nt, Np
        self.th = (np.arange(Nt) + 1) * np.pi / (Nt + 1)
        self.ph = 2 * np.pi * np.arange(Np) / Np
        ct, st = np.cos(self.th), np.sin(self.th)
        lac, sgc, ls_ = np.log(np.abs(ct)), np.sign(ct), np.log(st)
        self.M = []
        self.ls = []
        for mu in range(self.mu_max + 1):
            ls = np.arange(mu, n + 1, 2)
            logc = (gammaln(n + 1) - gammaln(n - ls + 1) - ls * np.log(2.0)
                    - gammaln((ls + mu) // 2 + 1) - gammaln((ls - mu) // 2 + 1)
                    + (np.log(2.0) if mu > 0 else 0.0))
            e = (n - ls)[None, :] * lac[:, None] + ls[None, :] * ls_[:, None] + 0.5 * logc[None, :]
            sign = sgc[:, None] ** ((n - ls)[None, :])
            self.M.append(sign * np.exp(e))
            self.ls.append(ls)
        self.Kc = ct ** n                                   # K_c on rings
        self.dKc = -n * ct ** (n - 1) * st                  # d/dtheta K_c
        # mesh: vertex 0 = north pole c, 1 + i*Np + j = ring vertices, last = south pole -c
        V = Nt * Np + 2
        self.V = V
        idx = 1 + np.arange(Nt * Np).reshape(Nt, Np)
        e = [np.stack([idx, np.roll(idx, -1, axis=1)], -1).reshape(-1, 2),
             np.stack([idx[:-1], idx[1:]], -1).reshape(-1, 2),
             np.stack([idx[:-1], np.roll(idx[1:], -1, axis=1)], -1).reshape(-1, 2),
             np.stack([np.zeros(Np, int), idx[0]], -1),
             np.stack([np.full(Np, V - 1), idx[-1]], -1)]
        E = np.concatenate(e)
        self.E0, self.E1 = E[:, 0].copy(), E[:, 1].copy()
        # chart radius about the nearer of c, -c (gnomonic chart, metric of S^2(sqrt n))
        dist = np.minimum(self.th, np.pi - self.th)
        self.rchart = L * np.tan(dist)

    def sample_bg(self, rng):
        """Returns ring values bg (Nt x Np) and Fourier coefficients needed for derivatives."""
        Nt, Np = self.Nt, self.Np
        X = np.zeros((Nt, Np // 2 + 1), complex)
        dTh = []
        coefs = []
        for mu in range(self.mu_max + 1):
            Mm = self.M[mu]
            a = rng.standard_normal(Mm.shape[1])
            if mu == 0:
                a[0] = 0.0                  # remove the f(c) K_c mode
                X[:, 0] = (Mm @ a) * Np
                coefs.append((a, None))
            else:
                b = rng.standard_normal(Mm.shape[1])
                X[:, mu] = (Mm @ a - 1j * (Mm @ b)) * (Np / 2.0)
                coefs.append((a, b))
        bg = np.fft.irfft(X, n=Np, axis=1)
        return bg, X, coefs

    def derivs(self, X, coefs, rows):
        """d/dtheta and d/dphi of bg on the given ring rows."""
        Np = self.Np
        key = tuple(int(r) for r in rows)
        if getattr(self, "_dkey", None) != key:
            th = self.th[rows]
            tt, ctt = np.tan(th), 1.0 / np.tan(th)
            self._dM = []
            for mu in range(self.mu_max + 1):
                ls = self.ls[mu]
                fac = -(self.n - ls)[None, :] * tt[:, None] + ls[None, :] * ctt[:, None]
                self._dM.append(self.M[mu][rows] * fac)
            self._dkey = key
        Xt = np.zeros((len(rows), Np // 2 + 1), complex)
        for mu in range(self.mu_max + 1):
            dM = self._dM[mu]
            a, b = coefs[mu]
            if mu == 0:
                Xt[:, 0] = (dM @ a) * Np
            else:
                Xt[:, mu] = (dM @ a - 1j * (dM @ b)) * (Np / 2.0)
        dth = np.fft.irfft(Xt, n=Np, axis=1)
        mu = np.arange(Np // 2 + 1)
        dph = np.fft.irfft(X[rows] * (1j * mu)[None, :], n=Np, axis=1)
        return dth, dph

    def label(self, ring_vals, north, south):
        vals = np.concatenate([[north], ring_vals.ravel(), [south]])
        s = vals > 0
        same = s[self.E0] == s[self.E1]
        G = coo_matrix((np.ones(int(same.sum()), np.int8), (self.E0[same], self.E1[same])),
                       shape=(self.V, self.V))
        ncomp, lab = connected_components(G, directed=False)
        return ncomp, lab, same

    def count(self, ring_vals, north, south):
        return self.label(ring_vals, north, south)[0] - 1

    def n_inside(self, labelled, inside_v):
        ncomp, lab, same = labelled
        ch = ~same
        a, b = lab[self.E0[ch]], lab[self.E1[ch]]
        key = np.minimum(a, b).astype(np.int64) * ncomp + np.maximum(a, b)
        ins = inside_v[self.E0[ch]] & inside_v[self.E1[ch]]
        uk, inv = np.unique(key, return_inverse=True)
        tot = np.bincount(inv)
        nin = np.bincount(inv, weights=ins.astype(float))
        return int(np.sum(nin == tot)), len(uk), ncomp - 1


def winding_cells(V1, V2):
    """|winding number| of (V1,V2) around each cell of consecutive rows (rows i, i+1; cyclic columns)."""
    ang = np.arctan2(V2, V1)
    a00, a01 = ang[:-1], np.roll(ang[:-1], -1, axis=1)
    a11, a10 = np.roll(ang[1:], -1, axis=1), ang[1:]
    def w(x, y):
        d = y - x
        return (d + np.pi) % (2 * np.pi) - np.pi
    tot = w(a00, a01) + w(a01, a11) + w(a11, a10) + w(a10, a00)
    return np.abs(np.rint(tot / (2 * np.pi))).sum()


def winding_loop(V1, V2):
    ang = np.arctan2(V2, V1)
    d = np.roll(ang, -1) - ang
    d = (d + np.pi) % (2 * np.pi) - np.pi
    return abs(int(np.rint(d.sum() / (2 * np.pi))))


def main():
    n, M, seed, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = np.random.default_rng(seed)
    t0 = time.time()
    K = KostlanS2(n)
    a = A_BUMP
    sa = np.sqrt(1 - a * a)
    Nt, Np = K.Nt, K.Np
    pole_sgn = (-1) ** n
    # per-t geometry
    geo = []
    for T in TS_T:
        t = T / a
        Rp = rprime_of_t(t)
        # snap the cap boundary (chart radius R'+1) to the nearest ring (north cap rows 0..ib)
        ib = int(np.argmin(np.abs(K.rchart[: Nt // 2] - (Rp + 1))))
        Rb = K.rchart[ib]
        Rp_eff = Rb - 1.0
        chi = chi0(K.rchart - Rp_eff)
        dchi = dchi0(K.rchart - Rp_eff) * np.sqrt(n) / np.cos(np.minimum(K.th, np.pi - K.th)) ** 2
        dchi = np.where(K.th < np.pi / 2, dchi, -dchi)      # d/dtheta of chi
        inside_ring = K.rchart < Rb - 1e-12
        inside_v = np.concatenate([[True], np.repeat(inside_ring, Np), [True]])
        rows_n = np.arange(0, ib + 1)                      # rows 0..ib (ib = boundary ring)
        rows_s = np.arange(Nt - 1 - ib, Nt)                # rows Nt-1-ib..Nt-1
        geo.append(dict(T=T, t=t, Rp=Rp, Rp_eff=Rp_eff, ib=ib, chi=chi, dchi=dchi,
                        inside_v=inside_v, rows_n=rows_n, rows_s=rows_s))
    rows_all = np.unique(np.concatenate([np.concatenate([g['rows_n'], g['rows_s']]) for g in geo]))
    hdr = ["N_f", "N_f0"] + ["Phi_y%g" % y for y in YS]
    for g in geo:
        T = g['T']
        hdr += ["Nht_T%g" % T, "Ng_T%g" % T, "Nin_T%g" % T, "crit_T%g" % T, "bd_T%g" % T,
                "slack_T%g" % T]
    with open(out, "w") as fo:
        fo.write("# n=%d M=%d seed=%d Nt=%d Np=%d mu_max=%d h=0.3\n" % (n, M, seed, Nt, Np, K.mu_max))
        for g in geo:
            fo.write("# T=%g t=%g R'(9.1)=%.4f R'_eff=%.4f cap chart radius=%.4f ib=%d\n"
                     % (g['T'], g['t'], g['Rp'], g['Rp_eff'], g['Rp_eff'] + 1, g['ib']))
        fo.write("# " + " ".join(hdr) + "\n")
        fo.flush()
        for it in range(M):
            bg, X, coefs = K.sample_bg(rng)
            zeta, xi = rng.standard_normal(2)
            cf = sa * zeta + a * xi                          # f_n(c) for h_xi = f_n
            Kc = K.Kc[:, None]
            f = bg + cf * Kc
            row = []
            lab_f = K.label(f, cf, pole_sgn * cf)
            Nf = lab_f[0] - 1
            row.append(Nf)
            # N(f_n) with an independent f(c) (unpaired control for E N): reuse bg, new coefficient
            c2 = rng.standard_normal()
            row.append(K.count(bg + c2 * Kc, c2, pole_sgn * c2))
            for y in YS:
                row.append(K.count(bg + y * Kc, y, pole_sgn * y))
            dth_bg, dph_bg = K.derivs(X, coefs, rows_all)
            pos = {r: k for k, r in enumerate(rows_all)}
            for g in geo:
                t = g['t']
                ch = g['chi'][:, None]
                cht = sa * zeta + a * t
                ht = bg + cht * Kc
                Nht = K.count(ht, cht, pole_sgn * cht)
                wcoef = sa * zeta + a * (t * ch + xi * (1 - ch))
                gg = bg + wcoef * Kc
                gN = sa * zeta + a * t                       # chi = 1 at the poles
                Ng = K.count(gg, gN, pole_sgn * gN)
                Nin, ncurves, _ = K.n_inside(lab_f, g['inside_v'])
                assert ncurves == Nf
                # boundary zeros of g on the two boundary rings
                ib = g['ib']
                bd = 0
                for r in (ib, Nt - 1 - ib):
                    s = gg[r] > 0
                    bd += int(np.sum(s != np.roll(s, -1)))
                # critical points of g in B°: band cells between rows inside the caps + pole disks
                crit = 0
                for rows, polesign in ((g['rows_n'], 1.0), (g['rows_s'][::-1], -1.0)):
                    kk = [pos[r] for r in rows]
                    th = K.th[rows][:, None]
                    wc = wcoef[rows]
                    dw = (a * (t - xi) * g['dchi'][rows][:, None] * K.Kc[rows][:, None]
                          + wc * K.dKc[rows][:, None])
                    Gth = dth_bg[kk] + dw
                    Gph = dph_bg[kk]
                    crit += winding_cells(Gth, Gph)
                    # pole disk inside the first ring of this cap
                    phv = K.ph
                    radial = polesign * Gth[0]
                    ang = Gph[0] / np.sin(th[0])
                    gx = radial * np.cos(phv) - ang * np.sin(phv)
                    gy = radial * np.sin(phv) + ang * np.cos(phv)
                    crit += winding_loop(gx, gy)
                slack = (abs(Nht - Ng) + crit + bd - Nin) - (Nht - Nf)
                row += [Nht, Ng, Nin, int(crit), bd, int(slack)]
            fo.write(" ".join(str(int(v)) for v in row) + "\n")
            if it % 10 == 0:
                fo.flush()
        fo.write("# done in %.1f s\n" % (time.time() - t0))


if __name__ == "__main__":
    main()
