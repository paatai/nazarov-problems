"""Numerical checks (evidence only) of the combinatorial steps of the M2 chain in constructor_C.md (p > 2).

For a depth-n dyadic step pair (v, w) on [0,1) and a dyadic R:
  Y-coronas of R (two-sided ratio-2 stopping for <w>), top(I) = the G with I in cor(G);
  Lemma 3.1:      max over I0 of  sum_{I in cor(G), I <= I0} q_I^2 w(I) / w(I0)           (claim <= 32);
  Prop 3.3 path:  n <= 1 + sum_a (U_a + D_a),  D_a <= U_a + 1[a < M_0],
                  n <= 4 + 2 log2(T/Y_Q) + 2 sum_{a >= 1/(2T)} U_a  (pathwise, a in 2^{Z/2});
  Prop 3.3 mom.:  (avg_Q^w n^t)^{1/t} / (A_t (1 + log2(T/Y_Q)))                           (claim <= 1);
  Prop 3.4 st.1:  #{G : lambda_G(x) in (2^i, 2^{i+1}]} <= 1 + n_i(x)  for every i, and
                  Sigma_R(x) <= sum_{i <= j(x)} 2^{i+1} (1 + n_i(x))                       (pointwise);
  Prop 3.2:       int_R (sum q_I^2 Lambda_I chi_I)^{r'} w / int_R Sigma_R^{r'} w           (claim <= (32 r')^{r'}).
Prints the worst ratios / number of violations.
Usage: python3 check_chain.py
"""
import glob
import math
import re
import sys
import numpy as np

sys.path.insert(0, "/workspace/targets/haar-lp-two-weight/code_B")
from conds import averages  # noqa: E402
from search import build  # noqa: E402

SQ2 = math.sqrt(2.0)


def gamma_t(t):
    return sum((k ** t - (k - 1) ** t) * 2.0 ** (-k / 2) for k in range(1, 4000))


def A_t(t):
    return 4 + 2 * gamma_t(t) ** (1 / t) * (3 + 1 / (1 - 2 ** (-1 / (2 * t))))


def crossings(path, avals):
    """Completed up- and downcrossings of [a, sqrt2 a] by the finite path, vectorized over a."""
    up = np.zeros(len(avals), int)
    dn = np.zeros(len(avals), int)
    s_up = np.zeros(len(avals), bool)   # True: waiting for >= sqrt2 a (upcrossing in progress)
    s_dn = np.zeros(len(avals), bool)   # True: waiting for <= a (downcrossing in progress)
    for m in path:
        lo = m <= avals
        hi = m >= SQ2 * avals
        done_up = s_up & hi
        up += done_up
        s_up = (s_up & ~done_up) | (~s_up & lo)
        done_dn = s_dn & lo
        dn += done_dn
        s_dn = (s_dn & ~done_dn) | (~s_dn & hi)
    return up, dn


def check_R(v, w, p, l0, i0, stats):
    rp = p / (p - 2)
    X, Y = averages(v), averages(w)
    n = len(X) - 1
    L = n - l0
    # per relative level k = 0..L: arrays of length 2^k
    Xs = [X[l0 + k][i0 << k:(i0 + 1) << k] for k in range(L + 1)]
    Ys = [Y[l0 + k][i0 << k:(i0 + 1) << k] for k in range(L + 1)]
    Lam = [Xs[k] * Ys[k] for k in range(L + 1)]
    eta = [Xs[k] * Ys[k] ** (p - 1) for k in range(L + 1)]
    wI = [Ys[k] * 2.0 ** (-(l0 + k)) for k in range(L + 1)]
    vI = [Xs[k] * 2.0 ** (-(l0 + k)) for k in range(L + 1)]
    q = [(Ys[k + 1][0::2] - Ys[k + 1][1::2]) / Ys[k] for k in range(L)] + [np.zeros(2 ** L)]
    CR = max(float(np.max(e)) for e in eta)
    # corona tops: topk[k][j] = relative level of top, topj[k][j] = index of top
    topk = [np.zeros(1, int)]
    topj = [np.zeros(1, int)]
    for k in range(1, L + 1):
        par = np.arange(2 ** k) // 2
        tk, tj = topk[k - 1][par], topj[k - 1][par]
        YG = np.array([Ys[a][b] for a, b in zip(tk, tj)])
        stop = (Ys[k] > 2 * YG) | (Ys[k] < 0.5 * YG)
        topk.append(np.where(stop, k, tk))
        topj.append(np.where(stop, np.arange(2 ** k), tj))
    # Lemma 3.1: bottom-up sums within the same corona
    S = [None] * (L + 1)
    S[L] = q[L] ** 2 * wI[L]
    worst31 = 0.0
    for k in range(L - 1, -1, -1):
        same = (topk[k + 1] == np.repeat(topk[k], 2)) & (topj[k + 1] == np.repeat(topj[k], 2))
        ch = np.where(same, S[k + 1], 0.0)
        S[k] = q[k] ** 2 * wI[k] + ch[0::2] + ch[1::2]
        worst31 = max(worst31, float(np.max(S[k] / wI[k])))
    stats["L31"] = max(stats["L31"], worst31)
    # leaves
    nleaf = 2 ** L
    sq = np.zeros(nleaf)          # sum_I q_I^2 Lambda_I chi_I on leaves
    Sigma = np.zeros(nleaf)
    MR = np.zeros(nleaf)
    At = {}
    mom = {}                      # (k_Q, j_Q, tag) -> sum of n^t w over leaves
    for x in range(nleaf):
        idx = [x >> (L - k) for k in range(L + 1)]
        pY = np.array([Ys[k][idx[k]] for k in range(L + 1)])
        pLam = np.array([Lam[k][idx[k]] for k in range(L + 1)])
        ptop = [(topk[k][idx[k]], topj[k][idx[k]]) for k in range(L + 1)]
        sq[x] = sum(q[k][idx[k]] ** 2 * pLam[k] for k in range(L))
        MR[x] = float(np.max(pLam))
        tops = []
        lam = {}
        for k in range(L + 1):
            G = ptop[k]
            if G not in lam:
                tops.append(G)
                lam[G] = 0.0
            lam[G] = max(lam[G], pLam[k])
        Sigma[x] = sum(lam.values())
        Gk = np.array([G[0] for G in tops])
        GY = np.array([Ys[G[0]][G[1]] for G in tops])
        # Prop 3.3 pathwise, Q on the path at relative levels kq
        for kq in sorted(set([0, L // 3, (2 * L) // 3])):
            YQ = pY[kq]
            M = 1.0 / pY[kq:]
            for tag, T in (("1", YQ), ("4", 4 * YQ), ("max", max(YQ, float(np.max(pY[kq:]))))):
                cnt = int(np.sum((Gk >= kq) & (GY <= T)))
                jlo = math.ceil(2 * math.log2(1 / (2 * T)) - 1e-12)
                jhi = math.floor(2 * math.log2(float(np.max(M)))) + 1
                avals = 2.0 ** (np.arange(jlo, jhi + 1) / 2)
                U, D = crossings(M, avals)
                if cnt > 1 + int(np.sum(U + D)):
                    stats["v33a"] += 1
                if np.any(D > U + (avals < M[0])):
                    stats["v33b"] += 1
                if cnt > 4 + 2 * math.log2(T / YQ) + 2 * int(np.sum(U)) + 1e-9:
                    stats["v33c"] += 1
                stats["n33"] += 1
                if tag == "max":
                    continue
                key = (kq, idx[kq], tag)
                rec = mom.setdefault(key, [0.0, 0.0, T, YQ])
                rec[0] += cnt ** rp * Ys[L][x] * 2.0 ** (-(l0 + L))
                rec[1] += Ys[L][x] * 2.0 ** (-(l0 + L))
        # Prop 3.4 step 1
        jx = math.floor(math.log2(MR[x]))
        if 2.0 ** jx >= MR[x]:
            jx -= 1
        maxY = float(np.max(pY))
        total = 0.0
        i = jx
        lamv = np.array([lam[G] for G in tops])
        while True:
            Ti = 2 * (CR / 2.0 ** i) ** (1 / (p - 2))
            kQ = int(np.argmax(pLam > 2.0 ** i))   # first (largest) interval on the path with Lambda > 2^i
            ni = int(np.sum((Gk >= kQ) & (GY <= Ti)))
            cls = int(np.sum((lamv > 2.0 ** i) & (lamv <= 2.0 ** (i + 1))))
            if cls > 1 + ni:
                stats["v34cls"] += 1
            total += 2.0 ** (i + 1) * (1 + ni)
            if kQ == 0 and Ti >= maxY:
                total += 2.0 ** (i + 1) * (1 + ni)  # tail sum_{i' < i} 2^{i'+1}(1 + n_i), n_i constant from here on
                break
            i -= 1
        if Sigma[x] > total * (1 + 1e-12):
            stats["v34"] += 1
        stats["r34"] = max(stats["r34"], Sigma[x] / total)
        stats["n34"] += 1
    t = rp
    if t not in At:
        At[t] = A_t(t)
    for (kq, jq, tag), (s, wq, T, YQ) in mom.items():
        val = (s / wq) ** (1 / t) / (At[t] * (1 + math.log2(T / YQ)))
        stats["m33"] = max(stats["m33"], val)
    wl = Ys[L] * 2.0 ** (-(l0 + L))
    lhs = float(np.sum(sq ** rp * wl))
    rhs = float(np.sum(Sigma ** rp * wl))
    stats["r32"] = max(stats["r32"], lhs / rhs / (32 * rp) ** rp)
    stats["r32raw"] = max(stats["r32raw"], lhs / rhs)


def new_stats():
    return dict(L31=0.0, v33a=0, v33b=0, v33c=0, n33=0, m33=0.0, v34cls=0, v34=0, r34=0.0, n34=0,
                r32=0.0, r32raw=0.0)


def report(label, st):
    print(f"{label}: Lemma3.1 max ratio {st['L31']:.3f} (<=32) | Prop3.3 path checks {st['n33']}: "
          f"violations a/b/c = {st['v33a']}/{st['v33b']}/{st['v33c']}, moment ratio max {st['m33']:.3f} | "
          f"Prop3.4 step1 points {st['n34']}: violations class/total = {st['v34cls']}/{st['v34']}, "
          f"max Sigma/bound {st['r34']:.3f} | Prop3.2 LT/Sigma raw max {st['r32raw']:.3g}, "
          f"/(32r')^r' {st['r32']:.2e}", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    for p in (2.5, 3.0, 4.0, 6.0):
        st = new_stats()
        for trial in range(12):
            n = 8 + trial % 2
            corr = (-0.9, 0.0, 0.9, -0.5)[trial % 4]
            scale = (0.5, 1.5, 3.0)[(trial // 4) % 3]
            th = scale * rng.standard_normal((2, 2 ** n - 1))
            if corr:
                th[1] = corr * th[0] + math.sqrt(1 - corr ** 2) * th[1]
            v, w = build(th, n)
            for (l0, i0) in ((0, 0), (1, 1), (2, 1)):
                check_R(v, w, p, l0, i0, st)
        report(f"random cascades p={p}", st)
    files = sorted(glob.glob("/tmp/cb_n004/*.npy"))
    by_p = {}
    for f in files:
        mm = re.search(r"_p([\d.]+)_n(\d+)_", f)
        if not mm:
            continue
        p, n = float(mm.group(1)), int(mm.group(2))
        if n > 10:
            continue
        try:
            v, w = build(np.load(f), n)
        except Exception:
            continue
        st = by_p.setdefault(p, new_stats())
        check_R(v, w, p, 0, 0, st)
    for p, st in sorted(by_p.items()):
        report(f"saved extremizers p={p}", st)
