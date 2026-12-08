"""High-precision 2D spot checks (evidence only) of the conclusions of Lemma D / Lemma T0 for the actual harmonic
g = Y + eps E + t h, eps = n^-6, t = 2^-n n^-10.  Usage: python3 spot2d.py [n=1008] [eta=0.005].
Precision: max(430, 60 + 0.31 n) digits for the band, and for the caps when n > 1008 (140 digits for the caps at n = 1008).

For selected band crossings (next to the caustic, i = 1, 2, m-1, m, and near the equator) and cap crossings (first and last
zero of p_h in I_n, eta = 0.005), in the chart z = (theta - theta_c, (phi - phi_c)/lambda) (lambda = 2 band, 28 cap):
  - Newton for the critical point z_* of g near the crossing; report |z_*| (chart), g(z_*)/P(c) and the Hessian signature;
  - g on the ball boundary |z| = r (720 angles, offset from the axes): number of sign changes and their angular distance
    to the nearest half-axis (Lemma D(b) predicts 4, each within 0.13);
  - g on the two diagonals: the one joining the s-quadrants must have s*g > 0 throughout (Lemma D(c) proof);
  - one normal segment across each of the four tubes at mid-edge: number of sign changes (Lemma T0 item 2 predicts 1).
mpmath with gmpy2; Ferrers functions by the upward recursion in l (no scaling needed in mpmath).
"""
import sys
import time
import mpmath as mp
import numpy as np
from math import lgamma, log

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1008
ETA = float(sys.argv[2]) if len(sys.argv) > 2 else 0.005
DPS = max(430, 60 + int(0.31 * N))
m, mh = N // 2, N // 28
_coef = {}


def coefs(n, mu):
    key = (n, mu, mp.mp.prec)
    if key not in _coef:
        a = [None] * (n + 1)
        b = [None] * (n + 1)
        for l in range(mu + 1, n + 1):
            a[l] = mp.sqrt(mp.mpf(4 * l * l - 1) / (l * l - mu * mu))
            b[l] = mp.sqrt(mp.mpf((l - 1) ** 2 - mu * mu) / (4 * (l - 1) ** 2 - 1)) if l > mu + 1 else mp.mpf(0)
        c0 = mp.sqrt(mp.mpf(2 * mu + 1) / 2 * mp.factorial(2 * mu)) / (mp.mpf(2) ** mu * mp.factorial(mu))
        cn = mp.sqrt(mp.mpf(2 * n + 1) / (2 * n - 1)) * mp.sqrt(mp.mpf(n * n - mu * mu))
        _coef[key] = (a, b, c0, cn)
    return _coef[key]


def pbar(n, mu, th):
    a, b, c0, cn = coefs(n, mu)
    s, x = mp.sin(th), mp.cos(th)
    pm2, pm1 = mp.mpf(0), c0 * s ** mu
    for l in range(mu + 1, n + 1):
        pm2, pm1 = pm1, a[l] * (x * pm1 - b[l] * pm2)
    p = pm1
    dp = (n * x * p - cn * pm2) / s
    d2p = -x / s * dp + (mp.mpf(mu) ** 2 / s ** 2 - n * (n + 1)) * p
    return p, dp, d2p


_cache = {}


def gall(th, ph, eps, t):
    key = (th, mp.mp.prec)
    if key not in _cache:
        if len(_cache) > 20000:
            _cache.clear()
        _cache[key] = (pbar(N, m, th), pbar(N, mh, th))
    (p, dp, d2p), (q, dq, d2q) = _cache[key]
    s, c = mp.sin(th), mp.cos(th)
    S = s ** N
    dS = N * s ** (N - 1) * c
    d2S = N * (N - 1) * s ** (N - 2) * c * c - N * S
    cm, sm = mp.cos(m * ph), mp.sin(m * ph)
    cn, sn = mp.cos(N * ph), mp.sin(N * ph)
    ch, sh = mp.cos(mh * ph), mp.sin(mh * ph)
    G = p * cm - eps * S * cn + t * q * ch
    Gt = dp * cm - eps * dS * cn + t * dq * ch
    Gp = -m * p * sm + eps * N * S * sn - t * mh * q * sh
    Gtt = d2p * cm - eps * d2S * cn + t * d2q * ch
    Gtp = -m * dp * sm + eps * N * dS * sn - t * mh * dq * sh
    Gpp = -m * m * p * cm + eps * N * N * S * cn - t * mh * mh * q * ch
    return G, Gt, Gp, Gtt, Gtp, Gpp


def refine_zero(mu, th0):
    th = mp.mpf(th0)
    for _ in range(60):
        p, dp, _ = pbar(N, mu, th)
        d = p / dp
        th -= d
        if abs(d) < mp.mpf(10) ** (-mp.mp.dps + 10):
            break
    return th


def check_crossing(kind, thc, phc, lam, r, s_expected, eps, t, F_is_Y):
    out = {}
    # value of the perturbation at the crossing: P(c) = g(c) - F(c), F(c) = 0 at the exact crossing
    G0 = gall(thc, phc, eps, t)[0]
    # Newton for the critical point
    th, ph = thc, phc
    for it in range(40):
        G, Gt, Gp, Gtt, Gtp, Gpp = gall(th, ph, eps, t)
        det = Gtt * Gpp - Gtp * Gtp
        dth = -(Gpp * Gt - Gtp * Gp) / det
        dph = -(-Gtp * Gt + Gtt * Gp) / det
        th += dth
        ph += dph
        if abs(dth) + abs(dph) < mp.mpf(10) ** (-mp.mp.dps + 20):
            break
    G, Gt, Gp, Gtt, Gtp, Gpp = gall(th, ph, eps, t)
    det = Gtt * Gpp - Gtp * Gtp
    zst = mp.sqrt((th - thc) ** 2 + ((ph - phc) / lam) ** 2)
    out["newton_its"] = it + 1
    out["|z_*|/r"] = float(zst / r)
    out["g(z*)/P(c)"] = float(G / G0)
    out["sign g(z*)"] = int(mp.sign(G))
    out["sign P(c)"] = int(mp.sign(G0))
    out["Hessian det<0 (saddle)"] = bool(det < 0)
    # ball boundary
    K = 720
    vals = []
    for k in range(K):
        a = 2 * mp.pi * (k + 0.5) / K
        vals.append(gall(thc + r * mp.cos(a), phc + lam * r * mp.sin(a), eps, t)[0])
    sg = [int(mp.sign(v)) for v in vals]
    ch = [k for k in range(K) if sg[k] != sg[(k + 1) % K]]
    angs = [2 * np.pi * (k + 1) / K for k in ch]
    dist = [min(abs(((a + np.pi / 4) % (np.pi / 2)) - np.pi / 4), 1) for a in angs]
    out["boundary sign changes"] = len(ch)
    out["max angular dist to half-axis"] = max(dist) if dist else None
    # diagonals: find the one along which F has sign s_expected at both ends
    res = []
    for d in ((1, 1), (1, -1)):
        e0 = gall(thc + r * d[0] / mp.sqrt(2), phc + lam * r * d[1] / mp.sqrt(2), eps, t)[0]
        e1 = gall(thc - r * d[0] / mp.sqrt(2), phc - lam * r * d[1] / mp.sqrt(2), eps, t)[0]
        if mp.sign(e0) == s_expected and mp.sign(e1) == s_expected:
            ok = True
            for k in range(-100, 101):
                tau = r * mp.mpf(k) / 100
                v = gall(thc + tau * d[0] / mp.sqrt(2), phc + lam * tau * d[1] / mp.sqrt(2), eps, t)[0]
                if mp.sign(v) != s_expected:
                    ok = False
                    break
            res.append(("s-diagonal", d, ok))
        else:
            nchg = 0
            prev = None
            for k in range(-100, 101):
                tau = r * mp.mpf(k) / 100
                v = mp.sign(gall(thc + tau * d[0] / mp.sqrt(2), phc + lam * tau * d[1] / mp.sqrt(2), eps, t)[0])
                if prev is not None and v != prev:
                    nchg += 1
                prev = v
            res.append(("other diagonal", d, nchg))
    out["diagonals"] = res
    return out


def tube_segments(thc, phc, th_next, ph_next, lam, r, eps, t):
    """mid-edge normal segments across the parallel tube (phi direction edge) and meridian tube (theta direction edge)."""
    out = []
    # parallel edge from (thc, phc) to (thc, ph_next): at its middle, segment |theta - thc| <= r/2
    phm = (phc + ph_next) / 2
    sg = [int(mp.sign(gall(thc + r / 2 * mp.mpf(k) / 50, phm, eps, t)[0])) for k in range(-50, 51)]
    out.append(("parallel tube", sum(1 for k in range(100) if sg[k] != sg[k + 1])))
    # meridian edge from (thc, phc) to (th_next, phc): at its middle, segment |phi - phc| <= lam r/2
    thm = (thc + th_next) / 2
    sg = [int(mp.sign(gall(thm, phc + lam * r / 2 * mp.mpf(k) / 50, eps, t)[0])) for k in range(-50, 51)]
    out.append(("meridian tube", sum(1 for k in range(100) if sg[k] != sg[k + 1])))
    return out


if __name__ == "__main__":
    t0 = time.time()
    sys.path.insert(0, ".")
    from ferrers_indep import zeros as zeros_d
    print(f"n = {N}, m = {m}, m' = {mh}")
    # ---------------- band ----------------
    mp.mp.dps = DPS
    eps = mp.mpf(N) ** -6
    t = mp.mpf(2) ** (-N) * mp.mpf(N) ** -10
    om = np.sqrt(N + 0.5)
    bstar = np.pi ** -0.5 * (np.pi / 2 * (N * N - 1)) ** (1 / 3)
    rb = mp.mpf(bstar / (40 * np.sqrt(2) * N * N * om))
    thc_ = np.arcsin(np.sqrt(N * N - 1.0) / (2 * N + 1))
    zb = zeros_d(N, m, thc_, np.pi - thc_, 60 * N)
    print(f"band: {len(zb)} zeros; r_b = {mp.nstr(rb, 6)}; eps = {mp.nstr(eps, 6)}; t = {mp.nstr(t, 6)}")
    for i in (1, 2, m // 2, m - 1, m):
        tau = refine_zero(m, zb[i - 1])
        tau_next = refine_zero(m, zb[i]) if i < m else None
        for j in (0, 7, 2 * m - 1):
            phj = (2 * j + 1) * mp.pi / (2 * m)
            phn = (2 * j + 3) * mp.pi / (2 * m)
            r = check_crossing("band", tau, phj, 2, rb, +1, eps, t, True)
            line = (f"  band i={i:4d} j={j:4d} tau={mp.nstr(tau, 10)}  P(c)={mp.nstr(gall(tau, phj, eps, t)[0], 5)}  "
                    + "  ".join(f"{k}={v}" for k, v in r.items()))
            print(line, flush=True)
            if tau_next is not None and j == 0:
                print("      tubes:", tube_segments(tau, phj, tau_next, phn, 2, rb, eps, t), flush=True)
    print(f"band done, {time.time() - t0:.0f}s", flush=True)
    # ---------------- cap ----------------
    mp.mp.dps = 140 if N <= 1008 else DPS
    _cache.clear()
    eps = mp.mpf(N) ** -6
    t = mp.mpf(2) ** (-N) * mp.mpf(N) ** -10
    mu = 1 / 28
    eta = ETA
    tha = np.arcsin(mu) + eta
    q = 1 - mu ** 2 / np.sin(tha) ** 2
    rc = mp.mpf(np.pi ** -0.5 * N * np.sqrt(q) / (40 * np.sqrt(2) * N * N * om))
    th1 = 0.0970632485134102
    zc = zeros_d(N, mh, tha, th1 - N ** -0.5, 40000)
    print(f"cap (eta = {eta}): zeros of p_h in I_n: {len(zc)}; r_c = {mp.nstr(rc, 6)}")
    for i in (1, len(zc)):
        vt = refine_zero(mh, zc[i - 1])
        vt_next = refine_zero(mh, zc[i]) if i < len(zc) else None
        for j in (0, 1, 2 * mh - 1):
            phj = (2 * j + 1) * mp.pi / (2 * mh)
            phn = (2 * j + 3) * mp.pi / (2 * mh)
            r = check_crossing("cap", vt, phj, 28, rc, -1, eps, t, False)
            line = (f"  cap i={i:3d} j={j:3d} theta={mp.nstr(vt, 10)}  P(c)/t={mp.nstr(gall(vt, phj, eps, t)[0] / t, 5)}  "
                    + "  ".join(f"{k}={v}" for k, v in r.items()))
            print(line, flush=True)
            if vt_next is not None and j == 0:
                print("      tubes:", tube_segments(vt, phj, vt_next, phn, 28, rc, eps, t), flush=True)
    print(f"cap done, {time.time() - t0:.0f}s", flush=True)
