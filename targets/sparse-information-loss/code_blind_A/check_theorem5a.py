# Curated by Paata Ivanisvili
# Blind reconstruction A, target sparse-information-loss: random tests of the inequalities of Section 8.2 (n = 1).
# Weights: products of random dyadic cascades on [0,1) with 2^L leaves.  Ncal is replaced by a LOWER bound for the
# supremum over Haar multipliers (alternating maximization), so a confirmed inequality is confirmed a fortiori.
import numpy as np

rng = np.random.default_rng(58)


def levels(a):
    out = [a]
    while len(out[-1]) > 1:
        b = out[-1]
        out.append((b[0::2] + b[1::2]) / 2)
    return out  # out[k]: averages over intervals of length 2^k leaves


def haar_coef(h):
    out, a = [], h.copy()
    while len(a) > 1:
        out.append((a[0::2] - a[1::2]) / np.sqrt(2))
        a = (a[0::2] + a[1::2]) / np.sqrt(2)
    return out


def haar_synth(c):
    a = np.zeros(1)
    for d in reversed(c):
        b = np.empty(2 * len(d))
        b[0::2], b[1::2] = (a + d) / np.sqrt(2), (a - d) / np.sqrt(2)
        a = b
    return a


def ncal(sig, w, starts=5, it=40):
    s, v = np.sqrt(sig), np.sqrt(w)
    best = 0
    for r in range(starts):
        a = s / np.linalg.norm(s) if r == 0 else rng.standard_normal(len(s))
        b = v / np.linalg.norm(v) if r == 0 else rng.standard_normal(len(s))
        a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
        for _ in range(it):
            ca, cb = haar_coef(s * a), haar_coef(v * b)
            sg = [np.where(p * q >= 0, 1.0, -1.0) for p, q in zip(ca, cb)]
            b = v * haar_synth([e * p for e, p in zip(sg, ca)])
            b /= np.linalg.norm(b)
            a = s * haar_synth([e * q for e, q in zip(sg, haar_coef(v * b))])
            val = np.linalg.norm(a)
            a /= val
        best = max(best, val)
    # the necessary condition z_I <= Ncal^2 (single Haar functions)
    zs = max((p * q).max() for p, q in zip(levels(sig)[1:], levels(w)[1:]))
    return max(best, np.sqrt(zs))


def cascade(L, amp, mode, prev=None):
    a = np.ones(1)
    moves = []
    for k in range(L):
        r = rng.uniform(-amp, amp, len(a))
        if mode == "alternate" and k % 2 == (0 if prev is None else 1):
            r = r * 0
        b = np.empty(2 * len(a))
        b[0::2], b[1::2] = a * (1 + r), a * (1 - r)
        a = b
    return a


def stopping_family(sig, w, L):
    """a Carleson family: greedy random subfamily with children covering at most half of the parent"""
    n = 2 ** L
    fam = []
    stack = [(0, n)]
    while stack:
        st, ln = stack.pop()
        fam.append((st, ln))
        if ln < 4:
            continue
        budget, m = ln // 2, ln
        cand = []
        for _ in range(6):
            k = rng.integers(1, int(np.log2(ln)) + 1)
            l2 = ln >> k
            cand.append((st + l2 * rng.integers(0, 2 ** k), l2))
        # prefer candidates with large sigma or large w average
        key = rng.integers(0, 3)
        cand.sort(key=lambda c: -(sig[c[0]:c[0] + c[1]].mean() if key == 0 else w[c[0]:c[0] + c[1]].mean() if key == 1 else rng.random()))
        used = []
        for c in cand:
            if c[1] <= budget and all(c[0] + c[1] <= u[0] or u[0] + u[1] <= c[0] for u in used):
                used.append(c)
                budget -= c[1]
        stack += used
    return fam


def sparse_norm(sig, w, fam, it=80):
    s, v = np.sqrt(sig), np.sqrt(w)
    n = len(sig)

    def A(h):
        c = np.concatenate([[0], np.cumsum(h)])
        d = np.zeros(n + 1)
        for st, ln in fam:
            av = (c[st + ln] - c[st]) / ln
            d[st] += av
            d[st + ln] -= av
        return np.cumsum(d)[:n]
    a = s / np.linalg.norm(s)
    for _ in range(it):
        b = v * A(s * a)
        lam = np.linalg.norm(b)
        a = s * A(v * b / lam)
        a /= np.linalg.norm(a)
    return lam


L = 9
worst = {"8.1": 0, "8.2": 0, "drift": 0, "5a": 0}
for trial in range(120):
    amp = rng.uniform(0.3, 0.97)
    mode = "alternate" if trial % 3 == 0 else "free"
    sig = cascade(L, amp, mode)
    w = cascade(L, amp, mode, prev=1)
    if trial % 3 == 1:
        w = 1 / sig  # one-weight case
    N2 = ncal(sig, w) ** 2
    ls, lw = levels(sig), levels(w)
    # quantities for R = [0,1): lengths in units of leaves
    S = sig.sum()
    q81 = q82 = dr = 0.0
    for k in range(1, L + 1):
        x, y = ls[k], lw[k]
        u = (ls[k - 1][0::2] - ls[k - 1][1::2]) / 2
        v = (lw[k - 1][0::2] - lw[k - 1][1::2]) / 2
        yl, yr = lw[k - 1][0::2], lw[k - 1][1::2]
        ln = 2 ** k
        q81 += (u ** 2 * (yl + yr) / 2 * ln).sum()
        q82 += (x * np.abs(u * v) * ln).sum()
        dr += (x * np.abs(2 * u * v + u ** 2 * (yl + yr) / 2 / x) * ln).sum()
    worst["8.1"] = max(worst["8.1"], q81 / S / N2)
    worst["8.2"] = max(worst["8.2"], q82 / S / N2)
    worst["drift"] = max(worst["drift"], dr / S / N2)
    fam = stopping_family(sig, w, L)
    zz = [sig[a:a + b].mean() * w[a:a + b].mean() for a, b in fam]
    A = max((p * q).max() for p, q in zip(ls, lw))
    worst["5a"] = max(worst["5a"], sparse_norm(sig, w, fam) / (2 * (1 + np.log2(A / min(zz))) * np.sqrt(N2)))
print("120 random pairs, 2^%d leaves; maximal quotients (Ncal replaced by a lower bound):" % L)
print("  (8.1): sum int (Delta sigma)^2 w / (Ncal^2 sigma(R))              = %.3f   (proved: <= 1)" % worst["8.1"])
print("  (8.2): sum x_I |int Delta sigma Delta w| / (Ncal^2 sigma(R))      = %.3f   (proved: <= 5)" % worst["8.2"])
print("  drift: E sum |D(I_k)| / Ncal^2                                    = %.3f   (proved: <= 11)" % worst["drift"])
print("  Theorem 5(a): ||A_S|| / (Lambda (1+log2(A/a)) Ncal), Lambda = 2   = %.3f   (proved: <= absolute constant)" % worst["5a"])
