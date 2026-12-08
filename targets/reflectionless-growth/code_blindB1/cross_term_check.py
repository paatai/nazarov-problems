"""Evidence for the deterministic inequalities of J2, Steps 2-4 (they hold for every finite measure;
the virial identity itself is not tested here). For an atomic measure mu on Omega = closed ball B(p,R_Omega):

  (i)   |Cross| <= (1/(2|G|)) int_G Z(t) dt        for the cut-off psi built from any Borel G in [rho,2rho];
  (ii)  Z(t) <= 9 rho Y_Omega(t) + rho^{1-s} mu(Omega) mu(A)   for t in [rho, 2rho];
  (iii) with G = {t in [rho,2rho]: Y_Omega(t) <= 4 A M m_A rho^{-s}}, A the smallest value giving |G| >= rho/2:
        |Cross| <= (18 A + 1) rho^{1-s} M m_A.
We also compute Cross for the fixed linear cut-off psi_lin = min(1,max(0,2-r/rho)) (constructor A, Prop. 7.1)
to illustrate why the choice of G matters when the annulus has locally dense pieces. Evidence only.
"""
import numpy as np

rng = np.random.default_rng(7)


def unit(n):
    Z = rng.normal(size=(n, 3))
    return Z / np.linalg.norm(Z, axis=1)[:, None]


def make_measure(kind, s, rho=1.0, Rom=8.0, M=1.0, mA=1e-2):
    nin = 600
    Xin = unit(nin) * rho * rng.random(nin)[:, None] ** (1 / 3)
    win = np.ones(nin) * M / nin
    if kind == "diffuse":
        na = 600
        rad = rng.uniform(rho * 1.0001, Rom, na)
        Xa = unit(na) * rad[:, None]
        wa = np.ones(na) * mA / na
    elif kind == "dense_pieces":
        # light but locally dense pieces inside [rho, 2rho] (the obstruction of constructor A, sec. 10)
        nc, per, eps = 12, 50, 2e-3
        cs = []
        for _ in range(nc):
            c = unit(1)[0] * rng.uniform(rho * 1.01, 2 * rho * 0.99)
            cs.append(c + eps * unit(per) * rng.random(per)[:, None] ** (1 / 3))
        Xa = np.concatenate(cs)
        wa = np.ones(len(Xa)) * mA / len(Xa)
    elif kind == "one_piece_at_boundary":
        per, eps = 400, 5e-3
        c = np.array([rho + 2 * eps, 0, 0])
        Xa = c + eps * unit(per) * rng.random(per)[:, None] ** (1 / 3)
        wa = np.ones(per) * mA / per
    elif kind == "very_dense_piece":
        # one piece of radius 1e-5 and mass mA at radius 1.5 rho: local density >> inner density
        per, eps = 500, 1e-5
        c = np.array([1.5 * rho, 0, 0])
        Xa = c + eps * unit(per) * rng.random(per)[:, None] ** (1 / 3)
        wa = np.ones(per) * mA / per
    X = np.concatenate([Xin, Xa]); w = np.concatenate([win, wa])
    return X, w, M, wa.sum()


def phi_from_G(G, u):
    """phi(u) = |G cap [u,inf)|/|G| for G a list of disjoint intervals."""
    tot = sum(b - a for a, b in G)
    out = np.zeros_like(u)
    for a, b in G:
        out += np.clip(b - np.maximum(u, a), 0, b - a)
    return out / tot


def analyse(X, w, s, rho, M, mA, G):
    r = np.linalg.norm(X, axis=1)
    psi = phi_from_G(G, r)
    m = (X * (w * psi)[:, None]).sum(0) / (w * psi).sum()
    diff = X[:, None, :] - X[None, :, :]
    dist = np.sqrt((diff ** 2).sum(-1)); np.fill_diagonal(dist, np.inf)
    sq = ((X - m) ** 2).sum(1)
    WW = np.outer(w, w)
    cross = 0.25 * np.sum(WW * dist ** (-s - 1) * (sq[:, None] - sq[None, :]) * (psi[:, None] - psi[None, :]))
    # Z(t), Y(t) as step functions in t
    order = np.argsort(r); rs = r[order]
    Xs = X[order]; ws = w[order]
    d2 = dist[np.ix_(order, order)]
    plus = np.linalg.norm(Xs[:, None, :] + Xs[None, :, :] - 2 * m, axis=-1)
    Wy = np.outer(ws, ws) * d2 ** (-s)
    Wz = Wy * plus
    def steps(Wm):
        a = np.tril(Wm, -1).sum(1); b = np.triu(Wm, 1).sum(1)
        return np.concatenate([[0.0], np.cumsum(b - a)])
    Yk = steps(Wy); Zk = steps(Wz)
    # value on [rs[k-1], rs[k]) is index k
    intG = 0.0; lenG = 0.0; maxviol_ii = -np.inf
    muOm = w.sum(); rhs_ii_const = rho ** (1 - s) * muOm * mA
    for k in range(1, len(rs)):
        lo, hi = rs[k - 1], rs[k]
        if hi <= lo:
            continue
        if hi > rho and lo < 2 * rho:
            maxviol_ii = max(maxviol_ii, Zk[k] - (9 * rho * Yk[k] + rhs_ii_const))
        for a, b in G:
            ln = max(0.0, min(b, hi) - max(a, lo))
            intG += ln * Zk[k]
    lenG = sum(b - a for a, b in G)  # Z = 0 outside [rs[0], rs[-1])
    bound_i = intG / (2 * lenG)
    return cross, bound_i, maxviol_ii, (rs, Yk, Zk)


def good_set(rs, Yk, rho, M, mA, s):
    """Smallest A with |{t in [rho,2rho]: Y <= 4 A M mA rho^-s}| >= rho/2; return A and G."""
    vals, ivs = [], []
    # Y on [rs[k-1], rs[k]) = Yk[k]; beyond the last radius Y = 0
    for k in range(1, len(rs)):
        lo, hi = max(rs[k - 1], rho), min(rs[k], 2 * rho)
        if hi > lo:
            vals.append(Yk[k]); ivs.append((lo, hi))
    if rs[-1] < 2 * rho:
        vals.append(0.0); ivs.append((max(rs[-1], rho), 2 * rho))
    vals = np.array(vals); idx = np.argsort(vals)
    c = 0.0; G = []
    for i in idx:
        G.append(ivs[i]); c += ivs[i][1] - ivs[i][0]
        if c >= rho / 2:
            thr = vals[i]; break
    G = [iv for iv, v in zip(ivs, vals) if v <= thr]
    A = thr / (4 * M * mA * rho ** (-s))
    return A, sorted(G)


if __name__ == "__main__":
    rho = 1.0
    for s in [1.2, 1.5, 1.8]:
        for kind in ["diffuse", "dense_pieces", "one_piece_at_boundary", "very_dense_piece"]:
            X, w, M, mA = make_measure(kind, s, rho=rho)
            # (i),(ii) for a random G
            cuts = np.sort(rng.uniform(rho, 2 * rho, 8))
            Grand = [(cuts[i], cuts[i + 1]) for i in range(0, 8, 2)]
            cr, b1, v2, _ = analyse(X, w, s, rho, M, mA, Grand)
            # (iii) for the good set
            _, _, _, (rs, Yk, Zk) = analyse(X, w, s, rho, M, mA, [(rho, 2 * rho)])
            A, G = good_set(rs, Yk, rho, M, mA, s)
            crG, b1G, v2G, _ = analyse(X, w, s, rho, M, mA, G)
            # linear cut-off of constructor A = G=[rho,2rho]
            crL, b1L, _, _ = analyse(X, w, s, rho, M, mA, [(rho, 2 * rho)])
            unit_ = rho ** (1 - s) * M * mA
            print(f"s={s} {kind:22s} random G: |Cross|={abs(cr):.3e} <= (i) {b1:.3e}; (ii) max viol {v2:.2e} | "
                  f"good G: A={A:.3g}, |Cross|/(rho^(1-s) M mA)={abs(crG)/unit_:.3g} <= 18A+1={18*A+1:.3g} | "
                  f"linear psi: |Cross|/(rho^(1-s) M mA)={abs(crL)/unit_:.3g}")
