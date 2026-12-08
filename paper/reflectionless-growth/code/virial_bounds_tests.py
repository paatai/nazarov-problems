"""Numerical check (evidence only, not proof) for the paper
"Power growth of reflectionless measures for Riesz transforms", Section 13.2(e):
the estimates in the proofs of Proposition 10.7 (ii),(iii) and Proposition 12.1 (ii),(iii)
on adversarial discrete measures in R^3.

These estimates do not use the reflectionless property: given the selected set G and the
profile psi = psi_G of (10.5), they bound the terms Cross and Far of the radial virial
identity (10.2) for ANY measure satisfying the hypotheses (light annulus, resp. the slow
profile (12.2)).  So they can be tested on finite atomic measures (the cut lemma for s < 2
needs no niceness).  In Proposition 12.1 the supremum of Y over G is used in place of its
upper bound Upsilon_s.  Each piece of the proofs (mixed pairs, pairs in A x A, near/far pairs,
the far term) is compared with its own bound.
"""
import numpy as np

rng = np.random.default_rng(7)
D = 3


def A_s(s):
    b = 1 - s / 2
    return 1 + 2 ** (4 + s) / ((1 - 2 ** (-b)) * (1 - 2 ** (-b / 2)) ** 2)


def unit(n):
    v = rng.normal(size=(n, D))
    return v / np.linalg.norm(v, axis=1)[:, None]


def ball_pts(n, c, rad):
    v = unit(n) * rad * rng.uniform(0, 1, (n, 1)) ** (1 / D)
    return c + v


# ---------------- cut energy and selected set ----------------
def cut_energy_pieces(X, w, s):
    """exact piecewise-constant Y(t) (centre 0) for an atomic measure: returns knots, values."""
    r = np.linalg.norm(X, axis=1)
    o = np.argsort(r)
    X, w, r = X[o], w[o], r[o]
    n = len(r)
    if n < 2:
        return np.array([0.0]), np.array([0.0])
    et, ev = [], []
    for i in range(n - 1):
        dist = np.linalg.norm(X[i + 1:] - X[i], axis=1)
        val = w[i] * w[i + 1:] * dist ** (-s)
        et.append(np.full(n - 1 - i, r[i])); ev.append(val)
        et.append(r[i + 1:]); ev.append(-val)
    et = np.concatenate(et); ev = np.concatenate(ev)
    o = np.argsort(et, kind="stable")
    et, ev = et[o], ev[o]
    cum = np.cumsum(ev)
    # value on [et_k, et_{k+1}) is cum[k] (after processing all events at et_k)
    uk, last = np.unique(et, return_index=False), None
    idx = np.searchsorted(et, uk, side="right") - 1
    return uk, cum[idx]


def Y_on_interval(knots, vals, a, b):
    pts = np.concatenate([[a], knots[(knots > a) & (knots < b)], [b]])
    segs = []
    for x, y in zip(pts[:-1], pts[1:]):
        if y <= x:
            continue
        k = np.searchsorted(knots, x, side="right") - 1
        segs.append((x, y, vals[k] if k >= 0 else 0.0))
    return segs


def select_G(segs, thr):
    G = [(x, y) for (x, y, v) in segs if v <= thr]
    Ystar = max([v for (x, y, v) in segs if v <= thr], default=0.0)
    avg = sum((y - x) * v for (x, y, v) in segs if v <= thr)
    lenG = sum(y - x for x, y in G)
    return G, lenG, Ystar, (avg / lenG if lenG > 0 else 0.0)


def Psi_factory(G, lenG):
    G = sorted(G)
    def Psi(r):
        r = np.atleast_1d(r)
        out = np.zeros_like(r, dtype=float)
        for (x, y) in G:
            out += np.clip(y - np.maximum(r, x), 0, None)
        return out / lenG
    return Psi


def cross_pieces(X, w, psi, mvec, s, labels):
    """cross term integrand pieces summed over ordered pairs (i != j) in Omega.
    labels: 0 = core, 1 = annulus. returns total, mixed, AA."""
    n = len(w)
    tot = mixed = aa = 0.0
    q = np.sum((X - mvec) ** 2, axis=1)
    for i in range(n):
        dif = X[i] - X
        dist = np.linalg.norm(dif, axis=1)
        dist[i] = np.inf
        c = 0.25 * w[i] * w * dist ** (-s - 1) * (q[i] - q) * (psi[i] - psi)
        tot += c.sum()
        mixed += c[labels != labels[i]].sum()
        if labels[i] == 1:
            aa += c[labels == 1].sum()
    return tot, mixed, aa


def far_term(Xfar, wfar, X, w, psi, mvec, s):
    F = (X - mvec) * psi[:, None] * w[:, None]
    tot = 0.0
    for x, wx in zip(Xfar, wfar):
        dif = x - X
        K = dif / np.linalg.norm(dif, axis=1)[:, None] ** (s + 1)
        tot += wx * np.sum(K * F)
    return tot


# ---------------- Proposition 10.7 ----------------
def test_select(s, kind, eta=1 / 20, lam=16.0, ncore=300):
    rho, M = 1.0, 1.0
    Xc = ball_pts(ncore, np.zeros(D), rho)
    wc = np.full(ncore, M / ncore)
    mA = eta * M
    if kind == "dense blobs in [2,4]":
        cs = unit(12) * rng.uniform(2, 4, (12, 1))
        Xa = np.vstack([ball_pts(40, c, 0.003) for c in cs])
    elif kind == "radial filament through [1,8]":
        e = unit(1)[0]
        Xa = np.linspace(1.05, 7.9, 600)[:, None] * e + 0.002 * rng.normal(size=(600, D))
    elif kind == "blob hugging the core (r~1.02)":
        Xa = ball_pts(400, 1.03 * unit(1)[0], 0.01)
    elif kind == "uniform thin shells r=2.5,3.5":
        Xa = np.vstack([2.5 * unit(300), 3.5 * unit(300)])
    elif kind == "radial chain of blobs (s-adversarial)":
        e = unit(1)[0]
        Xa = np.vstack([ball_pts(25, r * e, 0.002) for r in np.linspace(1.9, 4.1, 24)])
    else:
        raise ValueError
    Xa = Xa[(np.linalg.norm(Xa, axis=1) > rho) & (np.linalg.norm(Xa, axis=1) <= lam * rho / 2)]
    wa = np.full(len(Xa), mA / len(Xa))
    # far mass
    Xf = unit(200) * rng.uniform(lam * rho / 2 * 1.01, 40, (200, 1))
    wf = np.full(200, 5.0 / 200)
    # selected set
    knots, vals = cut_energy_pieces(Xa, wa, s)
    segs = Y_on_interval(knots, vals, 2 * rho, 4 * rho)
    if s < 2:
        thr = A_s(s) * mA ** 2 * (2 * rho) ** (-s)
        G, lenG, Ystar, Yavg = select_G(segs, thr)
    else:  # s = 2: no universal threshold; take the lower half (in measure) of Y values
        vs = sorted(segs, key=lambda z: z[2])
        acc, G = 0.0, []
        for (x, y, v) in vs:
            if acc >= rho:
                break
            G.append((x, y)); acc += y - x; Ystar = v
        lenG = acc
        thr = mA ** 2 * (2 * rho) ** (-s)  # normalisation only
    Psi = Psi_factory(G, lenG)
    X = np.vstack([Xc, Xa]); w = np.concatenate([wc, wa])
    lab = np.concatenate([np.zeros(len(wc), int), np.ones(len(wa), int)])
    psi = Psi(np.linalg.norm(X, axis=1))
    mvec = (psi * w) @ X / (psi * w).sum()
    tot, mixed, aa = cross_pieces(X, w, psi, mvec, s, lab)
    bound_mixed = 3.5 * eta * rho ** (1 - s) * M ** 2
    bound_aa = 0.25 * rho ** (1 - s) * eta ** 2 * M ** 2 + 6 * rho * Ystar
    bound_tot = rho ** (1 - s) * M ** 2 * (3.5 * eta + 0.25 * eta ** 2) + 6 * rho * Ystar
    rhs = far_term(Xf, wf, X, w, psi, mvec, s)
    I_far = np.sum(wf * np.linalg.norm(Xf, axis=1) ** (-s - 1))
    bound_rhs = s * 2 ** (s + 1) * (1 + 16 * eta) * rho ** 2 * M * I_far
    # compare with fixed linear profile: average cut energy over [2,4]
    Yavg_full = sum((y - x) * v for (x, y, v) in segs) / (2 * rho)
    return (f"   {kind:40s} |G|={lenG:.3f} Y*/thr={Ystar / thr:.3g} avgY[2,4]/thr={Yavg_full / thr:.3g}\n"
            f"      |mixed|/bd={abs(mixed) / bound_mixed:.3f} |AA|/bd={abs(aa) / bound_aa:.3f}"
            f" |cross|/bd={abs(tot) / bound_tot:.3f} |far|/bd={abs(rhs) / bound_rhs:.3f}"
            f"  |m-p|/rho={np.linalg.norm(mvec):.3f}")


# ---------------- Proposition 12.1 ----------------
def test_farcut(s, a, tau, kind, ncore=250):
    rho, M = 1.0, 1.0
    T = tau * rho
    lam = 8 * tau
    Xc = ball_pts(ncore, np.zeros(D), rho)
    wc = np.full(ncore, M / ncore)
    # annulus mass with profile h(r) <= 0.95*(r^a - 1) on [2, lam/2], and h(r) <= 0.95(2^a-1) below 2
    pieces = []
    if kind == "blobs at dyadic radii":
        radii = 2.0 ** np.arange(1, np.log2(lam / 2) + 1e-9, 0.5)
    elif kind == "blobs concentrated near the cut [T,3T]":
        radii = np.concatenate([[2.0], np.linspace(T, 3 * T, 12)])
    elif kind == "filament + blobs":
        radii = np.concatenate([[2.0], np.linspace(1.5 * T, 2.5 * T, 6)])
    else:
        raise ValueError
    radii = np.sort(radii[(radii >= 2) & (radii <= lam / 2)])
    hprev = 0.0
    Xa, wa = [], []
    for r in radii:
        target = 0.95 * (r ** a - 1)  # allowed cumulative annulus mass at radius r
        dm = target - hprev
        if dm <= 0:
            continue
        P = ball_pts(30, r * unit(1)[0] * 0.999, 0.002 * r)
        Xa.append(P); wa.append(np.full(30, dm / 30)); hprev = target
    if kind == "filament + blobs":
        e = unit(1)[0]
        ts = np.linspace(T, 2.2 * T, 400)
        # filament mass: must fit; take 30% of the slack at radius 2.2T
        slack = 0.95 * ((2.2 * T) ** a - 1) - hprev
        if slack > 0:
            Xa.append(ts[:, None] * e + 0.001 * rng.normal(size=(400, D)))
            wa.append(np.full(400, 0.3 * slack / 400))
    Xa = np.vstack(Xa); wa = np.concatenate(wa)
    ra = np.linalg.norm(Xa, axis=1)
    keep = (ra > rho) & (ra <= lam * rho / 2)
    Xa, wa, ra = Xa[keep], wa[keep], ra[keep]
    # verify (H_a) on a grid of r
    rr = np.linspace(2, lam / 2, 2000)
    hcum = np.array([wa[ra <= x].sum() for x in rr])
    assert np.all(M + hcum < rr ** a * M), "(12.2) violated by construction"
    # nu' = mu|A cap B(3T); selected set on [T, 2T], L = T
    sel = ra <= 3 * T
    knots, vals = cut_energy_pieces(Xa[sel], wa[sel], s)
    segs = Y_on_interval(knots, vals, T, 2 * T)
    mprime = wa[sel].sum()
    if s < 2:
        thr = A_s(s) * mprime ** 2 * T ** (-s)
    else:
        thr = np.inf  # use the actual Y (deterministic part of the proof only)
    G, lenG, Ystar, Yavg = select_G(segs, thr)
    if s >= 2:  # choose G as the lower half (in measure) of Y values
        vs = sorted(segs, key=lambda z: z[2])
        acc, G = 0.0, []
        for (x, y, v) in vs:
            if acc >= T / 2:
                break
            G.append((x, y)); acc += y - x; Ystar = v
        lenG = acc
        Yavg = sum((y - x) * v for (x, y, v) in vs if (x, y) in G) / lenG
    Psi = Psi_factory(G, lenG)
    X = np.vstack([Xc, Xa]); w = np.concatenate([wc, wa])
    lab = np.concatenate([np.zeros(len(wc), int), np.ones(len(wa), int)])
    psi = Psi(np.linalg.norm(X, axis=1))
    mvec = (psi * w) @ X / (psi * w).sum()
    tot, mixed, aa = cross_pieces(X, w, psi, mvec, s, lab)
    bd_mixed = 13 * 2 ** (s - 1) * tau ** a * T ** (1 - s) * M ** 2
    bd_aa = 2 * ((9 / 4) * T * Yavg + 13 * tau ** (2 * a) * T ** (1 - s) * M ** 2)
    bd_tot = (9 / 2) * T * Ystar + (13 * 2 ** (s - 1) + 26) * tau ** (2 * a) * T ** (1 - s) * M ** 2
    # far term
    Xf = unit(200) * rng.uniform(lam / 2 * 1.01, 30 * lam, (200, 1))
    wf = np.full(200, 1.0 / 200)
    rhs = far_term(Xf, wf, X, w, psi, mvec, s)
    I_far = np.sum(wf * np.linalg.norm(Xf, axis=1) ** (-s - 1))
    bd_rhs = s * 2 ** (s + 1) * (1 + 6 * tau ** (2 + a)) * rho ** 2 * M * I_far
    main_lb = 2 ** (-s) * rho ** (1 - s) * M ** 2
    return (f"   {kind:40s} tau={tau} a={a} m'={mprime:.3f} |G|/T={lenG / T:.3f}\n"
            f"      |mixed|/bd={abs(mixed) / bd_mixed:.3f} |AA|/bd={abs(aa) / bd_aa:.3f}"
            f" |cross|/bd={abs(tot) / bd_tot:.3f} |far|/bd={abs(rhs) / bd_rhs:.3f}"
            f"  |cross|/main_lb={abs(tot) / main_lb:.3g}")


if __name__ == "__main__":
    out = []
    for s in [1.2, 1.5, 1.8, 2.0]:
        out.append(f"=== Proposition 10.7, s = {s} (eta = 1/20, lambda = 16)")
        for kind in ["dense blobs in [2,4]", "radial filament through [1,8]",
                     "blob hugging the core (r~1.02)", "uniform thin shells r=2.5,3.5",
                     "radial chain of blobs (s-adversarial)"]:
            out.append(test_select(s, kind))
    for s, a in [(1.5, 0.2), (1.8, 0.35), (2.5, 0.3), (3.0, 0.25)]:
        out.append(f"=== Proposition 12.1, s = {s}, a = {a}")
        for tau in [2.0, 6.0]:
            for kind in ["blobs at dyadic radii", "blobs concentrated near the cut [T,3T]",
                         "filament + blobs"]:
                out.append(test_farcut(s, a, tau, kind))
    print("\n".join(out))
