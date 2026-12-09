"""Part (b) numerics for S(lam) = C_{1/4} + lam*C_{1/3}  (our normalisation, hull [0, 1+lam]).

NPS normalisation: X_a = sum +-a^j, and lam_NPS = (8/9) lam_ours for (a,b) = (1/4,1/3).
NPS singular set B = {lam_NPS : |lam_NPS 4^n - 3^m| < eps for infinitely many (n,m)}.

Quantities (all [numerical]):
  M(lam; n, m)  = Lebesgue measure of the outer approximation
                  U_{n,m} = union_{u,v} [t_u + lam s_v, t_u + lam s_v + a^n + lam b^m]  (contains S(lam))
                  at balanced depth (a^n ~ lam b^m).  Upper bound for Leb S(lam).
  Ncov_k(lam)   = number of 12-adic intervals [j 12^-k, (j+1) 12^-k] meeting U_{n,m} with pieces
                  of length <= 12^-k / 4; Ncov_k * 12^-k is an upper bound for the 12^-k-box measure.
  Nlow_k(lam)   = number of 12-adic intervals containing a point t_u + lam s_v (points of S(lam));
                  Nlow_k * 12^-k is a lower bound for the measure of the closed 12^-k-box cover.
  E_k(lam)      = 12^k * sum_I nu(I)^2 over 12-adic I of level k, nu = mu_a * (lam mu_b) (natural
                  measures), computed from depth-(n,m) atoms (histogram convolution, approximate).

usage: python partb.py out.json
"""
import sys
import json
import math
import time
import numpy as np

A, B = 0.25, 1.0 / 3.0


def words(r, n):
    t = np.zeros(1)
    for j in range(n):
        t = np.concatenate([t, t + (1 - r) * r ** j])
    return t


def merge(st, en):
    o = np.argsort(st, kind="mergesort")
    st, en = st[o], en[o]
    run = np.maximum.accumulate(en)
    brk = st[1:] > run[:-1]
    return np.concatenate([[st[0]], st[1:][brk]]), np.concatenate([run[:-1][brk], [run[-1]]])


def outer(lam, n, m):
    tb = words(B, m)
    st = lam * tb
    en = st + lam * B ** m + A ** n
    st, en = merge(st, en)
    for k in range(n - 1, -1, -1):
        sh = (1 - A) * A ** k
        st, en = merge(np.concatenate([st, st + sh]), np.concatenate([en, en + sh]))
    return st, en


def balanced_m(lam, n):
    return max(0, int(round((n * math.log(4) + math.log(lam)) / math.log(3))))


def measure(lam, n):
    m = balanced_m(lam, n)
    st, en = outer(lam, n, m)
    return float((en - st).sum()), len(st), m


def cover_counts(lam, k):
    r = 12.0 ** (-k)
    n = int(math.ceil(math.log(4 / r) / math.log(4)))
    m = int(math.ceil(math.log(4 * lam / r) / math.log(3)))
    st, en = outer(lam, n, m)
    lo = np.floor(st / r).astype(np.int64)
    hi = np.floor(en / r).astype(np.int64)
    up = int((hi - lo + 1).sum())
    # remove double counting of shared boxes between consecutive components
    up -= int((lo[1:] == hi[:-1]).sum())
    ta = words(A, n)
    tb = lam * words(B, m)
    nb = int(math.ceil((1 + lam) / r)) + 2
    hit = np.zeros(nb, dtype=bool)
    for chunk in np.array_split(tb, max(1, len(tb) // 4096)):
        idx = np.floor((ta[:, None] + chunk[None, :]).ravel() / r).astype(np.int64)
        hit[idx] = True
    low = int(hit.sum())
    return up * r, low * r, n, m


def energy(lam, k):
    r = 12.0 ** (-k)
    n = int(math.ceil(math.log(1 / r) / math.log(4))) + 3
    m = int(math.ceil(math.log(lam / r) / math.log(3))) + 3
    nb = int(math.ceil((1 + lam) / r)) + 2
    ha = np.bincount(np.floor(words(A, n) / r).astype(np.int64), minlength=nb).astype(float)
    hb = np.bincount(np.floor(lam * words(B, m) / r).astype(np.int64), minlength=nb).astype(float)
    ha /= ha.sum()
    hb /= hb.sum()
    L = 1 << int(math.ceil(math.log2(2 * nb)))
    h = np.fft.irfft(np.fft.rfft(ha, L) * np.fft.rfft(hb, L), L)
    h = np.clip(h, 0, None)
    return float((h ** 2).sum() / r)


# A point of the NPS set B needs near-coincidences |lam_NPS 4^n - 3^m| < eps at depths n_1 < n_2 < ...
# with n_{k+1} of order 4^{n_k}/eps (equidistribution of n log 4 mod log 3), so below depth ~12 such a
# lam is indistinguishable from an exact-coincidence value lam_NPS = 3^m / 4^n.  These are tested below.
COINC = [(0, 0), (3, 4), (4, 5), (7, 9), (8, 10), (11, 14)]


if __name__ == "__main__":
    out = sys.argv[1]
    t0 = time.time()
    res = {"note": "lam is in our normalisation; lam_NPS = (8/9) lam", "series": {}, "scan": None}
    lams = {
        "lam=1": 1.0,
        "lam=sqrt2": math.sqrt(2),
        "lam=golden-1+0.5": 0.5 + (math.sqrt(5) - 1) / 2,
    }
    for (n, m) in COINC:
        lams["lam_NPS=3^%d/4^%d" % (m, n)] = (9 / 8) * 3.0 ** m / 4.0 ** n
    for name, lam in lams.items():
        rec = {"lam": lam, "measure": [], "cover": [], "energy": []}
        for n in range(4, 13, 2):
            M, nc, m = measure(lam, n)
            rec["measure"].append({"n": n, "m": m, "M": M, "ncomp": nc})
        for k in range(2, 7):
            up, low, n, m = cover_counts(lam, k)
            rec["cover"].append({"k": k, "upper": up, "lower": low, "n": n, "m": m})
        for k in range(2, 6):
            rec["energy"].append({"k": k, "E": energy(lam, k)})
        res["series"][name] = rec
        print(name, json.dumps(rec), flush=True)
    # fine scan of lam_NPS over [1, 4/3) (a fundamental domain for lam -> 4 lam / 3 up to rescaling)
    grid = np.linspace(1.0, 4.0 / 3.0, 801)[:-1]
    vals = []
    for g in grid:
        lam = (9 / 8) * g
        M8, _, _ = measure(lam, 8)
        vals.append(M8)
    vals = np.array(vals)
    order = np.argsort(vals)[:8]
    deep = []
    for i in order:
        lam = (9 / 8) * grid[i]
        deep.append({"lam_NPS": float(grid[i]), "M8": float(vals[i]),
                     "M10": measure(lam, 10)[0], "M12": measure(lam, 12)[0]})
    res["scan"] = {"lam_NPS_grid": [1.0, 4.0 / 3.0, 800], "n": 8,
                   "M8_min": float(vals.min()), "M8_max": float(vals.max()),
                   "M8_mean": float(vals.mean()), "lowest8_deepened": deep}
    print("scan", json.dumps(res["scan"]), flush=True)
    res["secs"] = time.time() - t0
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
