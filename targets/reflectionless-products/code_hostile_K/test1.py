"""Hostile audit K: sanity checks (evidence only)."""
import sys
import numpy as np
import mpmath as mp
from math import gcd
from scipy.integrate import quad
from eq import phi1, psi, solve, ratios, field

rng = np.random.default_rng(12345)


def check_phi():
    worst = 0
    for beta in (0.2, 0.5, 0.9):
        for y in (0.01, 0.13, 0.37, 0.5, 0.71, 0.99):
            ref = float(mp.zeta(beta, y) - mp.zeta(beta, 1 - y))
            worst = max(worst, abs(phi1(y, beta) - ref) / max(1, abs(ref)))
            refd = float(beta * (mp.zeta(1 + beta, y) + mp.zeta(1 + beta, 1 - y)))
            worst = max(worst, abs(psi(y, beta) - refd) / max(1, abs(refd)))
    print(f"[phi] max rel. error vs mpmath: {worst:.1e}")


def straddle(q, c, beta):
    """X on each gap and X at each particle; W; ordered pairs; open short arcs."""
    n = len(q)
    c = np.asarray(c, float)
    W = 0.0
    Xgap = np.zeros(n)
    Xpt = np.zeros(n)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            z = (q[i] - q[j]) % 1.0
            if abs(z - 0.5) < 1e-15:
                continue
            a = abs(float(phi1(z, beta)))
            if z < 0.5:
                l, length = q[j], z      # arc from q_j to q_i
            else:
                l, length = q[i], 1 - z  # arc from q_i to q_j
            W += c[i] * c[j] * a * length
            # gaps contained in the arc (l, l+length): gap k = (q_k, q_{k+1})
            for k in range(n):
                s = (q[k] - l) % 1.0
                e = s + ((q[(k + 1) % n] - q[k]) % 1.0)
                if s >= -1e-15 and e <= length + 1e-12 and not (s < 1e-15 and e < 1e-15):
                    if s < length - 1e-12:
                        Xgap[k] += c[i] * c[j] * a
                # particle k strictly inside the arc
                if 1e-13 < s < length - 1e-13:
                    Xpt[k] += c[i] * c[j] * a
    return W, Xgap, Xpt


def check_K1(beta=0.5):
    c = np.array([5, 1, 1, 2, 1, 3, 1, 1, 1, 4, 1, 1], float)
    c /= c.sum()
    q, res = solve(c, beta)
    W, Xg, Xp = straddle(q, c, beta)
    E = field(q, c, beta)
    one = []
    n = len(q)
    for i in range(n):
        tot = sum(c[j] * abs(float(phi1(q[i] - q[j], beta))) for j in range(n) if j != i)
        one.append(c[i] * tot - (W - Xp[i]))
    mu = (c + np.roll(c, -1)) / 2
    vir = 0.0
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            z = (q[i] - q[j]) % 1.0
            if abs(z - 0.5) < 1e-15:
                continue
            a = abs(float(phi1(z, beta)))
            l, length = (q[j], z) if z < 0.5 else (q[i], 1 - z)
            D = 0.0
            for k in range(n):
                s = (q[k] - l) % 1.0
                g = (q[(k + 1) % n] - q[k]) % 1.0
                if s < length - 1e-12 and s + g <= length + 1e-12:
                    D += mu[k]
            vir += c[i] * c[j] * a * (D - min(z, 1 - z))
    print(f"[K.1/K.2] beta={beta} res={res:.1e} max|E|={np.max(np.abs(E)):.1e} "
          f"max|Xgap-W|/W={np.max(np.abs(Xg - W)) / W:.1e} "
          f"max|(c')|={np.max(np.abs(one)):.1e} min(W-Xpt)/W={np.min(W - Xp) / W:.3f} virial={vir:.1e}")


def check_K7(trials=60):
    worst = np.inf
    cnt_mm = 0
    for t in range(trials):
        beta = rng.choice([0.1, 0.3, 0.5, 0.8, 0.95])
        n = int(rng.integers(3, 40))
        mode = t % 4
        if mode == 0:
            k = rng.integers(1, 4, n)
        elif mode == 1:
            k = np.where(rng.random(n) < 0.8, 1, rng.integers(2, 60, n))
        elif mode == 2:
            k = np.ones(n, int)
            k[::3] = rng.integers(5, 40)
        else:
            k = np.ones(n, int)
            k[0] = rng.integers(2, 500)
            k[n // 2] = rng.integers(2, 500)
        c = k / k.sum()
        m = 1 / k.sum()
        q, res = solve(c, beta)
        r = ratios(q, c)
        nxt = np.roll(k, -1)
        mm = (k == 1) & (nxt == 1)
        heavy = ~mm
        lam_star = r[heavy].min() if heavy.any() else np.inf
        bound = min(1 / (1 + m), lam_star)
        worst = min(worst, r.min() - bound)
        if mm.any() and np.argmin(r) in np.where(mm)[0]:
            cnt_mm += 1
        mmmin = r[mm].min() if mm.any() else np.nan
        if t < 8 or r.min() - bound < 1e-9:
            print(f"  [K.7] beta={beta} n={n} res={res:.1e} min ratio={r.min():.4f} "
                  f"bound={bound:.4f} mm-min={mmmin:.4f}")
    print(f"[K.7] {trials} trials: min over trials of (min ratio - bound) = {worst:.3e}; "
          f"global min at an m-m gap in {cnt_mm} trials")


def int_phi(x, beta):
    f = lambda y: float(phi1(y, beta)) - y ** (-beta)
    return x ** (1 - beta) / (1 - beta) + quad(f, 0, x, limit=200)[0]


def check_K9p(trials=40):
    worst = np.inf
    for t in range(trials):
        beta = rng.choice([0.2, 0.5, 0.8, 0.95])
        n = int(rng.integers(6, 60))
        k = np.where(rng.random(n) < 0.7, 1, rng.integers(1, 30, n))
        r0 = int(rng.integers(0, n))
        k[r0] = int(rng.integers(2, 80))          # any parity
        k[(r0 - 1) % n] = 1
        k[(r0 + 1) % n] = 1
        c = k / k.sum()
        m = 1 / k.sum()
        q, res = solve(c, beta)
        rr = ratios(q, c)
        gaps = np.diff(np.concatenate([q, [q[0] + 1]]))
        # gap r0 = (q_r0, q_r0+1), gap r0-1 = (q_r0-1, q_r0); take r = smaller one
        g_right, g_left = gaps[r0], gaps[(r0 - 1) % n]
        lam = min(rr[r0], rr[(r0 - 1) % n])
        gam = g_right if rr[r0] <= rr[(r0 - 1) % n] else g_left
        mask = np.ones(n, bool)
        mask[r0] = mask[(r0 - 1) % n] = False
        lamp = min(1.0, rr[mask].min())
        Wt = c[r0]
        if gam > 1 / 8:
            ok = lam > 0.25
            slack = lam - 0.25
        else:
            lhs = Wt * float(phi1(gam, beta))
            rhs = int_phi(2 * gam, beta) / lamp
            slack = (rhs - lhs) / rhs
            ok = lhs <= rhs
        worst = min(worst, slack)
        if t < 6 or not ok:
            print(f"  [K.9'] beta={beta} n={n} W/m={k[r0]} res={res:.1e} lam={lam:.4f} "
                  f"lam'={lamp:.4f} gamma={gam:.4f} ok={ok} slack={slack:.3f}")
    print(f"[K.9'] {trials} trials (W any multiple of m): min relative slack = {worst:.3f}")


def rationals(n):
    out, d = [], 1
    while len(out) < n:
        for a in range(d):
            if gcd(a, d) == 1:
                out.append(a / d)
                if len(out) == n:
                    break
        d += 1
    return out


def check_K8(n=5, beta=0.5):
    pos = rationals(n)
    w = [2.0 ** (-(j + 1)) for j in range(n)]
    kind = list(range(1, n + 1))
    for i in range(2 ** n):
        pos.append((i + 0.5) * 2.0 ** (-n) + 1e-3 * 2.0 ** (-n) * np.sqrt(2))
        w.append(2.0 ** (-n))
        kind.append(0)
    o = np.argsort(pos, kind="stable")
    c = np.array(w)[o]
    kind = np.array(kind)[o]
    q, res = solve(c / c.sum(), beta)
    r = ratios(q, c)
    nxt = np.roll(kind, -1)
    heavy = ((kind >= 1) & (kind < n)) | ((nxt >= 1) & (nxt < n))
    i = np.where(heavy)[0][np.argmin(r[heavy])]
    m = 2.0 ** (-n) / c.sum()
    print(f"[K.8] n={n} beta={beta} N={len(c)} res={res:.1e} K=1/m={1/m:.6f} LG-min={r[heavy].min():.4f} "
          f"(kinds {kind[i]},{nxt[i]}) all-min={r.min():.4f} medium-min={r[(kind==0)&(nxt==0)].min():.4f}")


if __name__ == "__main__":
    what = sys.argv[1:] or ["phi", "K1", "K7", "K9p", "K8"]
    if "phi" in what:
        check_phi()
    if "K1" in what:
        check_K1(0.5)
        check_K1(0.9)
    if "K7" in what:
        check_K7()
    if "K9p" in what:
        check_K9p()
    if "K8" in what:
        check_K8(5, 0.5)
        check_K8(6, 0.9)
