"""One Monte Carlo sample: zeros, critical points, separatrices, zero-saddle graph statistics in a window."""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True

import math
import time
import numpy as np
import gefms as G

HMAX = 41          # histogram length for S, N, deg, M (values >= HMAX-1 are clipped)
NDH = 60           # bins of the Palm histogram of det Hess at critical points, D in [-5, 1)
NLD = 20           # bins of log10(min distance of a separatrix to another saddle), [-10, 0)


class Sample:
    pass


def poisson_zeros(seed, R0):
    """Poisson points of intensity 1/pi in the disk |z| < R0."""
    rng = np.random.default_rng(seed)
    n = rng.poisson(R0 * R0)
    r = R0 * np.sqrt(rng.random(n))
    th = 2 * np.pi * rng.random(n)
    return r * np.exp(1j * th)


def compute_structure(seed, R, Rint, eps=1e-6, atol=1e-10, hmax=0.05, G_newton=6, check_cells=True,
                      trace_radius=None, model="gef", tilt=0j, zeros_in=None, R0=None, tracer="v1"):
    """Zeros, critical points (classified), capture radii, separatrix endpoints for saddles with |s| < Rint.
    model: 'gef' (optionally tilted: g = f exp(-conj(tilt) z)), 'poisson' (polynomial with Poisson zeros of
    intensity 1/pi in |z| < R0), 'zeros' (polynomial with the zeros zeros_in).  tracer: 'v1' or 'c' (exact
    capture-circle crossings, needed for the cyclic consistency check)."""
    t0 = time.time()
    S = Sample()
    S.seed, S.R, S.Rint, S.model, S.tilt = seed, R, Rint, model, tilt
    L = int(math.ceil(R + 2))
    if model == "gef":
        K = G.trunc_K(R + 3.6)
        xi = G.sample_xi(seed, K)
        B, valid, nflag = G.build_patches(xi, L, R + 2.0)
        if tilt != 0:
            B = G.apply_tilt(B, valid, L, complex(tilt))
    else:
        zs = poisson_zeros(seed, R0) if model == "poisson" else np.asarray(zeros_in, complex)
        K, xi, nflag = 0, zs, 0
        B, valid = G.build_patches_zeros(zs.astype(np.complex128), L, R + 2.0)
    S.K, S.L, S.B, S.valid, S.nflag, S.xi = K, L, B, valid, nflag, xi
    n = 2 * L + 1
    Rkeep = R + 1.25
    S.t_patch = time.time() - t0

    # ---- zeros
    Z = G.find_zeros(B, valid, L, 24, 2.5, 0.5 + 1e-9)
    Z = G.dedupe(Z, 1e-8)
    Z = Z[np.abs(Z) <= Rkeep]

    # ---- critical points
    C = G.find_crit(B, valid, L, G_newton, 0.75)
    C = G.dedupe(C[np.abs(C) <= Rkeep], 1e-8)
    S.n_refined_cells = 0
    S.n_cell_mismatch_crit = 0
    S.n_cell_mismatch_zero = 0
    S.n_winding_bad = 0

    def classify(Cpts):
        Dv = np.array([G.hprime(c, B, L)[1] for c in Cpts]) if len(Cpts) else np.zeros(0)
        return Dv

    Dv = classify(C)
    # partner search around near-degenerate critical points
    near = np.where(np.abs(Dv) < 0.2)[0]
    if len(near):
        extra = [G.partner_search(B, L, C[q], np.array([0.002, 0.006, 0.02, 0.05, 0.1]), 24) for q in near]
        extra = np.concatenate(extra) if extra else np.zeros(0, complex)
        extra = extra[np.abs(extra) <= Rkeep]
        if len(extra):
            C = G.dedupe(np.concatenate([C, extra]), 1e-8)
            Dv = classify(C)
    S.n_partner_search = len(near)

    if check_cells:
        # index check per cell: winding(F) = #saddles - #maxima ; winding(f) = #zeros
        wF, badF = G.all_cell_windings(B, valid, L, 1, 16)
        wP, badP = G.all_cell_windings(B, valid, L, 0, 16)
        S.n_winding_bad = badF + badP

        def cell_counts(pts, wts):
            cnt = np.zeros((n, n), np.int64)
            if len(pts):
                ii = np.floor(pts.real + 0.5).astype(int) + L
                jj = np.floor(pts.imag + 0.5).astype(int) + L
                np.add.at(cnt, (ii, jj), wts)
            return cnt

        cz = cell_counts(Z, np.ones(len(Z), int))
        inner = valid.copy()
        # only cells fully inside the kept region are checked
        I, J = np.meshgrid(np.arange(n) - L, np.arange(n) - L, indexing="ij")
        inner &= (np.hypot(I, J) + 0.75 <= Rkeep)
        S.n_cell_mismatch_zero = int(np.sum((cz != wP) & inner))
        for it in range(2):
            cc = cell_counts(C, np.where(Dv < 0, 1, -1))
            bad = np.argwhere((cc != wF) & inner)
            if it == 0:
                S.n_cell_mismatch_crit = len(bad)
            if len(bad) == 0:
                break
            extra = [G.crit_refine_cell(B, L, int(i), int(j), 30, 0.75) for i, j in bad]
            S.n_refined_cells += len(bad)
            extra = np.concatenate(extra) if extra else np.zeros(0, complex)
            extra = extra[np.abs(extra) <= Rkeep]
            C = G.dedupe(np.concatenate([C, extra]), 1e-8)
            Dv = classify(C)
        cc = cell_counts(C, np.where(Dv < 0, 1, -1))
        S.n_cell_mismatch_crit_final = int(np.sum((cc != wF) & inner))
    else:
        S.n_cell_mismatch_crit_final = -1

    keep = np.abs(C) <= Rkeep
    C, Dv = C[keep], Dv[keep]
    sad = C[Dv < 0]
    Ds = Dv[Dv < 0]
    mx = C[Dv > 0]
    Dm = Dv[Dv > 0]
    S.Z, S.sad, S.mx, S.Ds, S.Dm = Z, sad, mx, Ds, Dm
    S.t_points = time.time() - t0

    # ---- capture radii
    allpts = np.concatenate([Z, sad, mx])
    from scipy.spatial import cKDTree
    tree = cKDTree(np.c_[allpts.real, allpts.imag])
    dnn, _ = tree.query(np.c_[allpts.real, allpts.imag], k=2)
    dnn = dnn[:, 1]
    nz, ns = len(Z), len(sad)
    zcap = np.array([G.capture_radius(Z[k], 0, B, L, dnn[k], 0.3) for k in range(nz)])
    mcap = np.array([G.capture_radius(mx[k], 1, B, L, dnn[nz + ns + k], 0.02) for k in range(len(mx))])
    S.n_zcap_fail = int(np.sum(zcap < 0))
    S.n_mcap_fail = int(np.sum(mcap < 0))
    zcap[zcap < 0] = 1e-5
    mcap[mcap < 0] = 1e-5
    S.zcap, S.mcap = zcap, mcap

    zh = G.build_hash(Z, L)
    mh = G.build_hash(mx, L)
    sh = G.build_hash(sad, L)
    S.zh, S.mh, S.sh = zh, mh, sh

    # ---- separatrices
    rt = Rint if trace_radius is None else trace_radius
    sidx = np.where(np.abs(sad) < rt)[0].astype(np.int64)
    if tracer == "v1":
        st, tg, ln, md = G.trace_all(sad, sidx, B, L, R + 0.5,
                                     Z, zcap, zh[0], zh[1], zh[2],
                                     mx, mcap, mh[0], mh[1], mh[2],
                                     sh[0], sh[1], sh[2],
                                     eps, atol, hmax, 40.0, 400000)
        S.fp, S.adir = None, None
    else:
        st, tg, ln, md, fp, adir = G.trace_all_c(sad, sidx, B, L, R + 0.5,
                                                 Z, zcap, zh[0], zh[1], zh[2],
                                                 mx, mcap, mh[0], mh[1], mh[2],
                                                 sh[0], sh[1], sh[2],
                                                 eps, atol, hmax, 40.0, 400000)
        S.fp, S.adir = fp, adir
    S.sidx, S.st, S.tg, S.ln, S.md = sidx, st, tg, ln, md
    S.t_total = time.time() - t0
    return S


def graph_stats(S, Rw, Rwm=None):
    """Window statistics from a computed structure (zeros and saddles in |z| < Rw, maxima in |z| < Rwm)."""
    if Rwm is None:
        Rwm = Rw
    Z, sad, mx = S.Z, S.sad, S.mx
    sidx, st, tg, md = S.sidx, S.st, S.tg, S.md
    out = {}
    nz_all, ns_all, nm_all = len(Z), len(sad), len(mx)
    zin = np.abs(Z) < Rw
    sin_ = np.abs(sad) < Rw
    min_ = np.abs(mx) < Rwm
    out["nz"], out["ns"], out["nm"] = int(zin.sum()), int(sin_.sum()), int(min_.sum())
    out["ns_m"] = int(np.sum(np.abs(sad) < Rwm))

    ok = np.all(st == 1, axis=1)
    # incidence lists
    zsad = [[] for _ in range(nz_all)]   # (saddle row q, other zero)
    msad = [[] for _ in range(nm_all)]   # saddle rows
    bad_rows = np.where(~ok)[0]
    for q in range(len(sidx)):
        a, b = tg[q, 0], tg[q, 1]
        if st[q, 0] == 1:
            zsad[a].append((q, b if st[q, 1] == 1 else -9))
        if st[q, 1] == 1:
            zsad[b].append((q, a if st[q, 0] == 1 else -9))
        for r in (2, 3):
            if st[q, r] == 1:
                msad[tg[q, r]].append(q)

    sad_traced = sad[sidx]
    # failures among saddles that could matter for the window
    near_w = np.abs(sad_traced) < Rw + 6
    out["n_sep_fail"] = int(np.sum(st[near_w] != 1))
    out["n_sep_escaped"] = int(np.sum(st[near_w] == -1))
    out["n_sep_long"] = int(np.sum(st[near_w] == -2))

    # ---- zeros
    Svals, Nvals, loops_at, inc_flag = [], [], [], []
    dz_edges = []
    for a in np.where(zin)[0]:
        lst = zsad[a]
        Sa = len(lst)
        nb = set()
        nloop = 0
        incomplete = False
        for (q, b) in lst:
            if b == -9:
                incomplete = True
                continue
            if b != a:
                nb.add(b)
            dz_edges.append(abs(sad_traced[q] - Z[a]))
        # loop saddles appear twice in lst
        qs = [q for (q, b) in lst if b == a]
        nloop = len(qs) // 2
        # zero is possibly incomplete if a failed descending separatrix starts within 5 of it
        if len(bad_rows):
            fr = bad_rows[np.any(st[bad_rows, :2] != 1, axis=1)]
            if len(fr) and np.any(np.abs(sad_traced[fr] - Z[a]) < 5.0):
                incomplete = True
        Svals.append(Sa)
        Nvals.append(len(nb))
        loops_at.append(nloop)
        inc_flag.append(incomplete)
    Svals = np.array(Svals, int)
    Nvals = np.array(Nvals, int)
    loops_at = np.array(loops_at, int)
    out["z_incomplete"] = int(np.sum(inc_flag))
    out["S_sum"] = int(Svals.sum())
    out["N_sum"] = int(Nvals.sum())
    out["S2_sum"] = int((Svals ** 2).sum())
    out["N2_sum"] = int((Nvals ** 2).sum())
    hS = np.bincount(np.minimum(Svals, HMAX - 1), minlength=HMAX)
    hN = np.bincount(np.minimum(Nvals, HMAX - 1), minlength=HMAX)
    hSN = np.bincount(np.minimum(Svals - Nvals, HMAX - 1), minlength=HMAX)
    out["hS"], out["hN"], out["hSN"] = hS, hN, hSN
    out["n_zero_with_loop"] = int(np.sum(loops_at > 0))
    out["n_zero_N_lt_S"] = int(np.sum(Nvals < Svals))
    out["dz_max"] = float(max(dz_edges)) if dz_edges else 0.0
    out["dz_hist"] = np.histogram(dz_edges, bins=np.arange(0, 8.25, 0.25))[0]

    # ---- saddles (window)
    rows_w = np.where(np.abs(sad_traced) < Rw)[0]
    pair_count = {}
    mpair_count = {}
    for q in range(len(sidx)):
        if st[q, 0] == 1 and st[q, 1] == 1:
            key = (min(tg[q, 0], tg[q, 1]), max(tg[q, 0], tg[q, 1]))
            pair_count[key] = pair_count.get(key, 0) + 1
        if st[q, 2] == 1 and st[q, 3] == 1:
            key = (min(tg[q, 2], tg[q, 3]), max(tg[q, 2], tg[q, 3]))
            mpair_count[key] = mpair_count.get(key, 0) + 1
    n_loop = n_multi = n_multiloop = n_dloop = n_dmulti = 0
    loop_rows, multi_rows, dloop_rows, dmulti_rows = [], [], [], []
    for q in rows_w:
        if not ok[q]:
            continue
        a, b = tg[q, 0], tg[q, 1]
        key = (min(a, b), max(a, b))
        if a == b:
            n_loop += 1
            loop_rows.append(q)
            if pair_count[key] > 1:
                n_multiloop += 1
        elif pair_count[key] > 1:
            n_multi += 1
            multi_rows.append(q)
        m1, m2 = tg[q, 2], tg[q, 3]
        mkey = (min(m1, m2), max(m1, m2))
        if m1 == m2:
            n_dloop += 1
            dloop_rows.append(q)
        elif mpair_count[mkey] > 1:
            n_dmulti += 1
            dmulti_rows.append(q)
    out["ns_ok"] = int(np.sum(ok[rows_w]))
    out["n_loop"], out["n_multi"], out["n_multiloop"] = n_loop, n_multi, n_multiloop
    out["n_dloop"], out["n_dmulti"] = n_dloop, n_dmulti
    # number of zero pairs (a<b, a or b in window ... count pairs whose midpoint saddles lie in window)
    out["loop_rows"], out["multi_rows"] = loop_rows, multi_rows
    out["dloop_rows"], out["dmulti_rows"] = dloop_rows, dmulti_rows

    # ---- maxima (window)
    degv, Mv, dm_edges = [], [], []
    for m in np.where(min_)[0]:
        qs = msad[m]
        deg = len(qs)
        basins = set()
        for q in qs:
            basins.add(tg[q, 0] if st[q, 0] == 1 else -1000 - q)
            basins.add(tg[q, 1] if st[q, 1] == 1 else -2000 - q)
            dm_edges.append(abs(sad_traced[q] - mx[m]))
        degv.append(deg)
        Mv.append(len(basins))
    degv = np.array(degv, int)
    Mv = np.array(Mv, int)
    out["deg_sum"], out["M_sum"] = int(degv.sum()), int(Mv.sum())
    out["deg2_sum"], out["M2_sum"] = int((degv ** 2).sum()), int((Mv ** 2).sum())
    out["hdeg"] = np.bincount(np.minimum(degv, HMAX - 1), minlength=HMAX)
    out["hM"] = np.bincount(np.minimum(Mv, HMAX - 1), minlength=HMAX)
    out["hdM"] = np.bincount(np.clip(degv - Mv, 0, HMAX - 1), minlength=HMAX)
    out["n_M_gt_deg"] = int(np.sum(Mv > degv))
    out["dm_max"] = float(max(dm_edges)) if dm_edges else 0.0
    out["dm_hist"] = np.histogram(dm_edges, bins=np.arange(0, 8.25, 0.25))[0]
    out["deg1_idx"] = [int(m) for m, d in zip(np.where(min_)[0], degv) if d == 1]
    out["deg2_idx"] = [int(m) for m, d in zip(np.where(min_)[0], degv) if d == 2]
    out["n_deg1"] = len(out["deg1_idx"])
    out["n_deg2"] = len(out["deg2_idx"])
    out["n_deg2_M2"] = int(np.sum((degv == 2) & (Mv == 2)))
    out["n_pendant"] = int(np.sum(Svals == 1))
    out["n_M_lt_deg"] = int(np.sum(Mv < degv))

    # ---- explicit examples (coordinates), for the construction of a robust configuration
    def c2(p):
        return [round(float(p.real), 10), round(float(p.imag), 10)]

    def sad_rec(q):
        s = sad_traced[q]
        return dict(s=c2(s), D_s=float(S.Ds[sidx[q]]), zeros=[int(tg[q, 0]), int(tg[q, 1])],
                    maxima=[int(tg[q, 2]), int(tg[q, 3])], min_dist_to_other_saddle=[float(x) for x in md[q]])

    def zrec(idx):
        return {str(int(k)): c2(Z[k]) for k in idx if k >= 0}

    def mrec(idx):
        return {str(int(k)): dict(m=c2(mx[k]), D_m=float(S.Dm[k])) for k in idx if k >= 0}

    ex = {"loop": [], "double": [], "deg1": [], "deg2": [], "pendant": []}
    for q in loop_rows:
        r = sad_rec(q)
        ex["loop"].append(dict(saddle=r, zero_coords=zrec(set(r["zeros"])), max_coords=mrec(set(r["maxima"]))))
    done = set()
    for q in multi_rows:
        key = (min(tg[q, 0], tg[q, 1]), max(tg[q, 0], tg[q, 1]))
        if key in done:
            continue
        done.add(key)
        qs = [qq for qq in range(len(sidx)) if ok[qq] and (min(tg[qq, 0], tg[qq, 1]), max(tg[qq, 0], tg[qq, 1])) == key]
        recs = [sad_rec(qq) for qq in qs]
        ms = set()
        for r in recs:
            ms.update(r["maxima"])
        ex["double"].append(dict(saddles=recs, zero_coords=zrec(key), max_coords=mrec(ms)))
    for kind, lst in (("deg1", out["deg1_idx"]), ("deg2", out["deg2_idx"])):
        for m in lst[:3]:
            recs = [sad_rec(q) for q in msad[m]]
            zs = set()
            for r in recs:
                zs.update(r["zeros"])
            ex[kind].append(dict(max=int(m), saddles=recs, zero_coords=zrec(zs), max_coords=mrec({m})))
    for a, Sa in zip(np.where(zin)[0], Svals):
        if Sa == 1 and len(ex["pendant"]) < 2:
            q = zsad[a][0][0]
            r = sad_rec(q)
            ex["pendant"].append(dict(zero=int(a), saddle=r, zero_coords=zrec(set(r["zeros"])),
                                      max_coords=mrec(set(r["maxima"]))))
    out["examples"] = ex

    # ---- validation quantities
    out["S_total_check"] = int(Svals.sum()) - 2 * out["ns"]       # mean 0 (boundary terms)
    out["deg_total_check"] = int(degv.sum()) - 2 * out["ns_m"]    # mean 0 (boundary terms)
    out["euler"] = out["nz"] - out["ns"] + int(np.sum(np.abs(mx) < Rw))   # mean 0
    # Palm histogram of det Hess at critical points in the window
    Dw = np.concatenate([S.Ds[np.abs(sad) < Rw], S.Dm[np.abs(mx) < Rw]])
    out["hD"] = np.histogram(np.clip(Dw, -5, 0.999999), bins=np.linspace(-5, 1, NDH + 1))[0]
    out["n_D_below_m5"] = int(np.sum(Dw < -5))
    # angle of the descending direction at saddles (mod pi): rotation invariance check
    ang = []
    for q in rows_w:
        hp, _ = G.hprime(sad_traced[q], S.B, S.L)
        ang.append((math.pi / 2 - 0.5 * np.angle(hp)) % math.pi)
    out["hang"] = np.histogram(ang, bins=np.linspace(0, math.pi, 13))[0]
    # near saddle-saddle connections: min distance of each window-saddle's separatrices to other saddles
    mdw = md[rows_w].ravel()
    out["hlogmd"] = np.histogram(np.log10(np.clip(mdw, 1e-10, 0.999)), bins=np.linspace(-10, 0, NLD + 1))[0]
    out["min_md"] = float(mdw.min()) if len(mdw) else 1.0
    # radial uniformity of counts (edge-effect check): counts in annuli of equal area
    redges = Rw * np.sqrt(np.linspace(0, 1, 5))
    out["z_ann"] = np.histogram(np.abs(Z[zin]), bins=redges)[0]
    out["s_ann"] = np.histogram(np.abs(sad[sin_]), bins=redges)[0]
    out["m_ann"] = np.histogram(np.abs(mx[min_]), bins=redges)[0]
    return out


def window_windings(S, Rw):
    wf = G.winding_circle(S.B, S.L, Rw, 0, 2000)
    wF = G.winding_circle(S.B, S.L, Rw, 1, 2000)
    nz = int(np.sum(np.abs(S.Z) < Rw))
    ns = int(np.sum(np.abs(S.sad) < Rw))
    nm = int(np.sum(np.abs(S.mx) < Rw))
    return wf, wF, nz, ns - nm


def arrivals(S):
    """Arrivals of separatrices at zeros and maxima, with the labels of the two sides.
    Saddle with ascending direction A, descending D = iA; separatrices r=0 (+D), 1 (-D), 2 (+A), 3 (-A).
    Left/right of the direction of travel: r=0: faces (tg3, tg2); r=1: (tg2, tg3); r=2: basins (tg0, tg1);
    r=3: (tg1, tg0).  Arriving at a target from angle phi, the left side is the clockwise side."""
    sidx, st, tg, fp = S.sidx, S.st, S.tg, S.fp
    zarr, marr = {}, {}

    def lab(q, r):
        return int(tg[q, r]) if st[q, r] == 1 else -1

    for q in range(len(sidx)):
        for r in (0, 1):
            if st[q, r] != 1:
                continue
            a = int(tg[q, r])
            ang = float(np.angle(fp[q, r] - S.Z[a]))
            lr = (lab(q, 3), lab(q, 2)) if r == 0 else (lab(q, 2), lab(q, 3))
            zarr.setdefault(a, []).append((ang, lr[0], lr[1], q))
        for r in (2, 3):
            if st[q, r] != 1:
                continue
            m = int(tg[q, r])
            ang = float(np.angle(fp[q, r] - S.mx[m]))
            lr = (lab(q, 0), lab(q, 1)) if r == 2 else (lab(q, 1), lab(q, 0))
            marr.setdefault(m, []).append((ang, lr[0], lr[1], q))
    return zarr, marr


def cycle_violations(lst):
    """Number of consecutive (counterclockwise) arrival pairs whose common sector labels disagree."""
    lst = sorted(lst)
    n = len(lst)
    bad = 0
    for i in range(n):
        if lst[i][2] != lst[(i + 1) % n][1] or lst[i][2] < 0:
            bad += 1
    return bad


def cycle_multiset_bad(lst):
    """Order-free necessary condition for the arrivals to chain into one cycle (left_i -> right_i -> ...):
    every label occurs equally often as a left and as a right label, and no label is unresolved."""
    from collections import Counter
    lefts = Counter(x[1] for x in lst)
    rights = Counter(x[2] for x in lst)
    return int(lefts != rights or (-1 in lefts) or (-1 in rights) or len(lst) == 0)


def graph_stats2(S, Rw, Rwm):
    """graph_stats with maxima in |m| < Rwm, plus: planar cyclic consistency around zeros (|a|<Rw) and maxima
    (|m|<Rwm), and a loop / double-edge search over ALL saddles whose four separatrices are resolved."""
    out = graph_stats(S, Rw, Rwm)
    zarr, marr = arrivals(S)
    zin = np.where(np.abs(S.Z) < Rw)[0]
    min_ = np.where(np.abs(S.mx) < Rwm)[0]
    out["cyc_bad_zero"] = int(sum(cycle_violations(zarr.get(int(a), [])) > 0 for a in zin))
    out["cyc_bad_zero_ms"] = int(sum(cycle_multiset_bad(zarr.get(int(a), [])) for a in zin))
    out["cyc_bad_max"] = int(sum(cycle_multiset_bad(marr.get(int(m), [])) for m in min_))
    # M from the sectors around each maximum (independent of the saddle-based count)
    nbad = 0
    for m in min_:
        lst = marr.get(int(m), [])
        secs = set(x[1] for x in lst) | set(x[2] for x in lst)
        qs = set(x[3] for x in lst)
        bs = set()
        for q in qs:
            bs.add(int(S.tg[q, 0]))
            bs.add(int(S.tg[q, 1]))
        if secs != bs:
            nbad += 1
    out["M_sector_mismatch"] = nbad
    ok = np.all(S.st == 1, axis=1)
    out["n_res_all"] = int(ok.sum())
    tg = S.tg
    loop_all = ok & (tg[:, 0] == tg[:, 1])
    keys = {}
    for q in np.where(ok)[0]:
        if tg[q, 0] != tg[q, 1]:
            k = (min(tg[q, 0], tg[q, 1]), max(tg[q, 0], tg[q, 1]))
            keys[k] = keys.get(k, 0) + 1
    out["n_loop_all"] = int(loop_all.sum())
    out["n_multi_pairs_all"] = int(sum(1 for v in keys.values() if v > 1))
    out["multi_pairs_all"] = [[int(k[0]), int(k[1]), int(v)] for k, v in keys.items() if v > 1]
    out["loop_rows_all"] = [int(q) for q in np.where(loop_all)[0]]
    return out
