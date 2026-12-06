"""Validation of the numerics (Section 11 of the paper, paragraph 'Validation')."""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import math
import json
import time
import numpy as np
import mpmath as mp
import gefms as G
import pipeline as PL

mp.mp.dps = 60


def mp_f(xi_mp, p, nder=0):
    """f, f', f'' at p (mpmath, all coefficients)."""
    z = mp.mpc(p.real, p.imag)
    s0 = mp.mpc(0)
    s1 = mp.mpc(0)
    s2 = mp.mpc(0)
    t = mp.mpc(1)                    # z^k / sqrt(k!)
    for k, c in enumerate(xi_mp):
        if k > 0:
            t = t * z / mp.sqrt(k)
        s0 += c * t
        if k >= 1:
            s1 += c * t * k / z
        if k >= 2:
            s2 += c * t * k * (k - 1) / (z * z)
    return s0, s1, s2


def check_patch_accuracy(seed, R, npts=40):
    K = G.trunc_K(R + 3.6)
    K2 = K + 300
    xi2 = G.sample_xi(seed, K2)
    xi = xi2[:K]
    L = int(math.ceil(R + 2))
    B, valid, nflag = G.build_patches(xi, L, R + 2.0)
    xi_mp = [mp.mpc(c.real, c.imag) for c in xi2]
    rng = np.random.default_rng(12345)
    r = (R + 1.0) * np.sqrt(rng.random(npts))
    th = 2 * np.pi * rng.random(npts)
    pts = r * np.exp(1j * th)
    errv, errg = [], []
    for p in pts:
        wr, wi = math.floor(p.real + 0.5), math.floor(p.imag + 0.5)
        w = complex(wr, wi)
        z = p - w
        P, dP = G.peval2(B[int(wr) + L, int(wi) + L], z)
        f0, f1, _ = mp_f(xi_mp, p)
        fac = mp.exp(-mp.mpc(z.real, z.imag) * mp.mpc(w.real, -w.imag) - (w.real ** 2 + w.imag ** 2) / 2)
        ft = f0 * fac
        errv.append(float(abs(mp.mpc(P.real, P.imag) - ft) / abs(ft)))
        g_mp = mp.conj(f1 / f0) - mp.mpc(p.real, p.imag)
        g = G.gradU(p, B, L)
        errg.append(float(abs(mp.mpc(g.real, g.imag) - g_mp)))
    return dict(seed=seed, R=R, K=K, nflag=int(nflag), max_rel_err_value=max(errv),
                median_rel_err_value=float(np.median(errv)), max_abs_err_gradU=max(errg),
                median_abs_err_gradU=float(np.median(errg)), radius_max=float(np.max(np.abs(pts))))


def check_points(S, nz=12, nc=12):
    """Polish some zeros / critical points with mpmath on the global f; report position differences."""
    xi2 = G.sample_xi(S.seed, S.K + 300)
    xi_mp = [mp.mpc(c.real, c.imag) for c in xi2]
    rng = np.random.default_rng(7)
    out = {}
    iz = rng.choice(len(S.Z), size=min(nz, len(S.Z)), replace=False)
    dz = []
    for k in iz:
        p = S.Z[k]
        z = mp.mpc(p.real, p.imag)
        for it in range(6):
            f0, f1, _ = mp_f(xi_mp, complex(z))
            z = z - f0 / f1
        dz.append(abs(complex(z) - p))
    out["zero_pos_err_max"] = float(max(dz))
    C = np.concatenate([S.sad, S.mx])
    Dv = np.concatenate([S.Ds, S.Dm])
    ic = rng.choice(len(C), size=min(nc, len(C)), replace=False)
    dc, dD = [], []
    for k in ic:
        p = C[k]
        z = mp.mpc(p.real, p.imag)
        for it in range(6):
            f0, f1, f2 = mp_f(xi_mp, complex(z))
            zc = mp.conj(z)
            F = f1 - zc * f0
            a = f2 - zc * f1
            b = -f0
            den = abs(a) ** 2 - abs(b) ** 2
            dlt = (mp.conj(a) * (-F) - b * mp.conj(-F)) / den
            z = z + dlt
        f0, f1, f2 = mp_f(xi_mp, complex(z))
        hp = f2 / f0 - (f1 / f0) ** 2
        Dmp = 1 - abs(hp) ** 2
        dc.append(abs(complex(z) - p))
        dD.append(abs(float(Dmp) - Dv[k]))
    out["crit_pos_err_max"] = float(max(dc))
    out["crit_detHess_err_max"] = float(max(dD))
    return out


def check_endpoint_robustness(S, Rw):
    """Re-trace all separatrices of window saddles with tighter tolerances; compare endpoints."""
    sidx = np.where(np.abs(S.sad[S.sidx]) < Rw)[0]
    rows = S.sidx[sidx]
    zh, mh, sh = S.zh, S.mh, S.sh
    st2, tg2, ln2, md2 = G.trace_all(S.sad, rows, S.B, S.L, S.R + 0.5,
                                     S.Z, S.zcap, zh[0], zh[1], zh[2],
                                     S.mx, S.mcap, mh[0], mh[1], mh[2],
                                     sh[0], sh[1], sh[2],
                                     1e-8, 1e-13, 0.01, 40.0, 2000000)
    same = np.all((st2 == S.st[sidx]) & (tg2 == S.tg[sidx]))
    ndiff = int(np.sum(np.any((st2 != S.st[sidx]) | (tg2 != S.tg[sidx]), axis=1)))
    dlen = float(np.max(np.abs(ln2 - S.ln[sidx])))
    return dict(n_saddles=len(rows), all_endpoints_identical=bool(same), n_saddles_differ=ndiff,
                max_length_difference=dlen)


def check_basins(S, box, h, Rcent):
    """Assign grid points to sinks via the descending flow; basin areas of zeros with |a| < Rcent;
    adjacency of basins on the grid vs separatrix-derived neighbours."""
    xs = np.arange(-box + h / 2, box, h)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    pts = (X + 1j * Y).ravel()
    zh = S.zh
    t0 = time.time()
    lab = G.flow_assign(pts, S.B, S.L, S.R + 0.5, S.Z, S.zcap, zh[0], zh[1], zh[2], 1e-7, 0.05, 40.0, 200000)
    t1 = time.time() - t0
    lab2 = lab.reshape(X.shape)
    cent = np.where(np.abs(S.Z) < Rcent)[0]
    areas = np.array([np.sum(lab == a) * h * h for a in cent])
    # grid adjacency (4-neighbour) between labels
    adj = {}
    for (A, Bm) in ((lab2[1:, :], lab2[:-1, :]), (lab2[:, 1:], lab2[:, :-1])):
        msk = (A != Bm) & (A >= 0) & (Bm >= 0)
        for a, b in zip(A[msk], Bm[msk]):
            adj.setdefault(int(a), set()).add(int(b))
            adj.setdefault(int(b), set()).add(int(a))
    # separatrix neighbours
    sepnb = {}
    sad_tr = S.sad[S.sidx]
    for q in range(len(S.sidx)):
        if S.st[q, 0] == 1 and S.st[q, 1] == 1 and S.tg[q, 0] != S.tg[q, 1]:
            a, b = int(S.tg[q, 0]), int(S.tg[q, 1])
            sepnb.setdefault(a, set()).add(b)
            sepnb.setdefault(b, set()).add(a)
    # basins that meet at a maximum (corner contacts can look adjacent on a grid)
    meet = {}
    for m in range(len(S.mx)):
        qs = [q for q in range(len(S.sidx)) if (S.st[q, 2] == 1 and S.tg[q, 2] == m) or
              (S.st[q, 3] == 1 and S.tg[q, 3] == m)]
        bs = set()
        for q in qs:
            bs.add(int(S.tg[q, 0]))
            bs.add(int(S.tg[q, 1]))
        for a in bs:
            meet.setdefault(a, set()).update(bs - {a})
    n_missing = n_extra_unexpl = 0
    for a in cent:
        a = int(a)
        g = adj.get(a, set())
        s = sepnb.get(a, set())
        n_missing += len(s - g)
        n_extra_unexpl += len((g - s) - meet.get(a, set()))
    return dict(grid_h=h, box=box, n_points=len(pts), n_unassigned=int(np.sum(lab < 0)), time_s=t1,
                n_basins=len(cent), area_mean=float(areas.mean()), area_min=float(areas.min()),
                area_max=float(areas.max()), area_std=float(areas.std()),
                sep_neighbours_missing_on_grid=n_missing,
                grid_neighbours_not_explained=n_extra_unexpl)


def check_patch_stationarity(S):
    """sqrt(n!) b_n over all patches should be iid standard complex Gaussian: E|.|^2 = 1."""
    v = S.B[S.valid]
    res = []
    for m in range(12):
        x = v[:, m] * math.exp(0.5 * math.lgamma(m + 1))
        res.append(float(np.mean(np.abs(x) ** 2)))
    return res


if __name__ == "__main__":
    out = {}
    t0 = time.time()
    out["patch_accuracy"] = [check_patch_accuracy(s, 18.0, 30) for s in (11, 12)]
    print(json.dumps(out["patch_accuracy"], indent=1), flush=True)
    S = PL.compute_structure(11, 18.0, 17.0)
    out["points_mpmath"] = check_points(S)
    print(out["points_mpmath"], flush=True)
    out["patch_stationarity_E|b_n|^2n!"] = check_patch_stationarity(S)
    print(out["patch_stationarity_E|b_n|^2n!"], flush=True)
    rob = []
    for seed in (11, 13, 14):
        S = PL.compute_structure(seed, 18.0, 17.0)
        rob.append(dict(seed=seed, **check_endpoint_robustness(S, 12.0)))
        print(rob[-1], flush=True)
    out["endpoint_robustness"] = rob
    bas = []
    for seed in (21, 22):
        S = PL.compute_structure(seed, 14.0, 13.0)
        bas.append(dict(seed=seed, **check_basins(S, 7.0, 0.04, 3.5)))
        print(bas[-1], flush=True)
    out["basins"] = bas
    out["time_s"] = time.time() - t0
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"), exist_ok=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "validation.json"), "w") as fh:
        json.dump(out, fh, indent=1)
