"""Numerical exploration (evidence only): for c in Omega, search for a round circle Gamma (in w-coordinates) such that
R = D ∩ {|w|<1} (D = open disc bounded by Gamma) contains s' and no other critical point, D contains 1 and omega but
not omega^2, and the descending flow crosses Gamma ∩ {|w|<1} strictly into D.  Such R is a down-set and the Tube
Lemma 8.1 would give delta(s') = {1, omega} (theta).  Output: best margin = min over Gamma ∩ in of the cosine between
the field and the inward normal (positive = barrier found)."""
import sys
import numpy as np
from scipy.optimize import minimize
from n3lib import *
from check_fold import config_from_ball
from sample_omega import Xw, in_ch0, taustar, tau0

OM = np.exp(2j * np.pi / 3)

def _ist(z):
    n = np.abs(z) ** 2
    return np.stack([2 * z.real, 2 * z.imag, n - 1], axis=-1) / (n + 1)[..., None]

def _mob(M, w):
    return (M[0, 0] * w + M[0, 1]) / (M[1, 0] * w + M[1, 1])

def field_dirs(M, Minv, W):
    """unit direction (in the w-chart) of the descending field at the points W (vectorised)."""
    z = _mob(M, W); hz = _mob(M, 1 / W ** 2)
    x = _ist(z); y = _ist(hz)
    v = y - x * np.sum(x * y, axis=1)[:, None]
    v /= np.linalg.norm(v, axis=1)[:, None]
    dz = (v[:, 0] + 1j * v[:, 1]) / (1 - x[:, 2]) + (x[:, 0] + 1j * x[:, 1]) * v[:, 2] / (1 - x[:, 2]) ** 2
    a, b, c, d = Minv[0, 0], Minv[0, 1], Minv[1, 0], Minv[1, 1]
    dw = dz * (a * d - b * c) / (c * z + d) ** 2
    return dw / np.abs(dw)

def margin(params, M, Minv, crit, nt=240):
    x0, y0, lr = params
    z0 = x0 + 1j * y0; r = np.exp(lr)
    pen = 0.0
    # combinatorial constraints (soft penalties)
    def inside(w): return abs(w - z0) - r          # < 0 inside
    for w in (1, OM):
        pen += max(0, inside(w) + 1e-3) * 10
    pen += max(0, -inside(OM ** 2) + 1e-3) * 10
    sp = crit['sp']; pen += max(0, inside(sp) + 1e-3) * 10
    for w in crit['others']:
        pen += max(0, -inside(w) + 1e-3) * 10
    t = np.linspace(0, 2 * np.pi, nt, endpoint=False)
    W = z0 + r * np.exp(1j * t)
    W = W[np.abs(W) < 0.999]
    if len(W) == 0:
        return 1.0 + pen
    d = field_dirs(M, Minv, W)
    nin = -(W - z0) / r                               # inward normal
    cosang = (np.conj(nin) * d).real
    return -cosang.min() + pen

def crit_w(cb, rng):
    M = config_from_ball(cb); Minv = np.linalg.inv(M)
    A = np.array([istereo(mob(M, w)) for w in (1, OM, OM ** 2)])
    pts = [(mob(Minv, stereo(x)), rp) for x, rp in crit_points(A, rng)]
    return M, Minv, pts

def find_barrier(cb, rng, tries=40):
    M, Minv, pts = crit_w(cb, rng)
    if len(pts) != 5:
        return None
    ins0 = [(w, rp) for w, rp in pts if abs(w) < 1 and 0 < np.angle(w) < np.pi / 3]
    sp = [w for w, rp in ins0 if rp > 1]
    if len(sp) != 1:
        return None
    sp = sp[0]
    others = [w for w, rp in pts if abs(w - sp) > 1e-9 and abs(w) < 1]
    crit = {'sp': sp, 'others': others}
    best = (np.inf, None)
    for k in range(tries):
        # initial circle: through a point between s' and m'-ish towards the origin, large radius, centre beyond s'
        dirn = sp / abs(sp)
        rho = abs(sp) * rng.uniform(0.3, 0.98)
        R = np.exp(rng.uniform(-0.5, 2.5))
        ang = np.angle(dirn) + rng.normal(0, 0.4)
        z0 = rho * dirn + R * np.exp(1j * ang)
        p0 = np.array([z0.real, z0.imag, np.log(R)])
        res = minimize(margin, p0, args=(M, Minv, crit, 120), method='Nelder-Mead',
                       options={'maxiter': 300, 'xatol': 1e-4, 'fatol': 1e-5})
        if res.fun < best[0]:
            best = (res.fun, res.x)
        if best[0] < -0.02:
            break
    val = margin(best[1], M, Minv, crit, 720)
    return -val, best[1], crit

def run_circles(seed, n):
    rng = np.random.default_rng(seed)
    found = 0; tested = 0
    for it in range(10 * n):
        if tested >= n:
            break
        w = np.sqrt(rng.uniform(0, 1)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        if abs(w) < 0.05 or abs(w) > 0.97:
            continue
        ts = taustar(w); t0 = tau0(w)
        if t0 is None:
            continue
        tau = t0 + (ts - t0) * rng.uniform(0.05, 0.95)
        cb = Xw(w, tau)
        if not in_ch0(cb):
            continue
        out = find_barrier(cb, rng)
        if out is None:
            continue
        tested += 1
        m, par, crit = out
        found += m > 0
        print(f"w={w:.3f} frac={(tau - t0) / (ts - t0):.2f} margin={m:+.4f} circle centre={par[0]:+.3f}{par[1]:+.3f}i r={np.exp(par[2]):.3f}", flush=True)
    print("barrier circles found:", found, "of", tested)


def pencil_scan(cb, rng, ts=np.exp(np.linspace(-3, 5, 400)), nt=1500):
    """circles through 1 and omega: centre t e^{i pi/3}, radius |1 - t e^{i pi/3}|; R_t = disc ∩ unit disc.
    Returns the best margin over admissible t (s' in R_t; m', s2, s5 not in R_t) and the admissible t-range."""
    M, Minv, pts = crit_w(cb, rng)
    if len(pts) != 5:
        return None
    ins0 = [(w, rp) for w, rp in pts if abs(w) < 1 and 0 < np.angle(w) < np.pi / 3]
    sp = [w for w, rp in ins0 if rp > 1]
    if len(sp) != 1:
        return None
    sp = sp[0]
    others = [w for w, rp in pts if abs(w - sp) > 1e-9 and abs(w) < 1]
    e60 = np.exp(1j * np.pi / 3)
    best = (-np.inf, None); adm = []
    for t in ts:
        z0 = t * e60; r = abs(1 - z0)
        if not abs(sp - z0) < r or any(abs(w - z0) < r for w in others):
            continue
        adm.append(t)
        th = np.linspace(0, 2 * np.pi, nt, endpoint=False)
        W = z0 + r * np.exp(1j * th)
        W = W[(np.abs(W) < 0.999) & (np.abs(W - 1) > 1e-3) & (np.abs(W - OM) > 1e-3)]
        if len(W) == 0:
            continue
        d = field_dirs(M, Minv, W)
        cosang = (np.conj(-(W - z0) / r) * d).real
        if cosang.min() > best[0]:
            best = (cosang.min(), t)
    return best, (min(adm), max(adm)) if adm else None


def run_pencil(seed, n):
    rng = np.random.default_rng(seed)
    tested = found = 0
    for it in range(20 * n):
        if tested >= n:
            break
        w = np.sqrt(rng.uniform(0, 1)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        if abs(w) < 0.03 or abs(w) > 0.98:
            continue
        ts_ = taustar(w); t0 = tau0(w)
        if t0 is None:
            continue
        fr = rng.uniform(0.02, 0.98)
        cb = Xw(w, t0 + (ts_ - t0) * fr)
        if not in_ch0(cb):
            continue
        out = pencil_scan(cb, rng)
        if out is None:
            continue
        tested += 1
        (m, t), rngt = out
        found += m > 0
        print(f"w={w:.3f} frac={fr:.2f} best margin={m:+.4f} at t={t} admissible t-range={rngt}", flush=True)
    print("pencil barriers found:", found, "of", tested)


def line_scan(cb, rng, thetas=np.radians(np.linspace(30, 90, 61)), rs=np.linspace(-0.6, 0.6, 241), nt=1200):
    """lines {Re(w e^{-i theta}) = r}; R = {Re(w e^{-i theta}) > r} ∩ unit disc must contain s', 1, omega (on its
    arc) but not m', s2, s5, omega^2; margin = min cosine between field and the normal e^{i theta} on the chord."""
    M, Minv, pts = crit_w(cb, rng)
    if len(pts) != 5:
        return None
    ins0 = [(w, rp) for w, rp in pts if abs(w) < 1 and 0 < np.angle(w) < np.pi / 3]
    sp = [w for w, rp in ins0 if rp > 1]
    if len(sp) != 1:
        return None
    sp = sp[0]
    others = [w for w, rp in pts if abs(w - sp) > 1e-9 and abs(w) < 1]
    best = (-np.inf, None, None)
    for th in thetas:
        e = np.exp(1j * th)
        pr = lambda w: (w * np.conj(e)).real
        if not (pr(1) > -10 and pr(OM) > -10):
            pass
        for r in rs:
            if not (pr(sp) > r and pr(1) > r and pr(OM) > r and pr(OM ** 2) < r and all(pr(w) < r for w in others)):
                continue
            h = np.sqrt(max(0, 1 - r * r))
            W = r * e + 1j * e * np.linspace(-h, h, nt)[1:-1]
            d = field_dirs(M, Minv, W)
            cosang = (np.conj(e) * d).real
            if cosang.min() > best[0]:
                best = (cosang.min(), np.degrees(th), r)
    return best, sp, others


def run_lines(seed, n):
    rng = np.random.default_rng(seed)
    tested = found = 0
    for it in range(20 * n):
        if tested >= n:
            break
        w = np.sqrt(rng.uniform(0, 1)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        if abs(w) < 0.03 or abs(w) > 0.98:
            continue
        ts_ = taustar(w); t0 = tau0(w)
        if t0 is None:
            continue
        fr = rng.uniform(0.02, 0.98)
        cb = Xw(w, t0 + (ts_ - t0) * fr)
        if not in_ch0(cb):
            continue
        out = line_scan(cb, rng)
        if out is None:
            continue
        tested += 1
        (m, th, r), sp, others = out
        found += m > 0
        print(f"w={w:.3f} frac={fr:.2f} best margin={m:+.4f} theta={th} r={r}  s'={sp:.3f}", flush=True)
    print("line barriers found:", found, "of", tested)


def pencil_scan2(cb, rng, nt=1500):
    """full pencil of circles through 1 and omega (centre t e^{i pi/3}, t in R \\ {0}); R_t = the part of the unit disc
    on the side of the circle not containing omega^2.  These arcs foliate the unit disc minus {1, omega}."""
    M, Minv, pts = crit_w(cb, rng)
    if len(pts) != 5:
        return None
    ins0 = [(w, rp) for w, rp in pts if abs(w) < 1 and 0 < np.angle(w) < np.pi / 3]
    sp = [w for w, rp in ins0 if rp > 1]
    if len(sp) != 1:
        return None
    sp = sp[0]
    others = [w for w, rp in pts if abs(w - sp) > 1e-9 and abs(w) < 1]
    e60 = np.exp(1j * np.pi / 3)
    ts = np.concatenate([np.exp(np.linspace(-4, 6, 300)), -np.exp(np.linspace(-6, 6, 400))])
    best = (-np.inf, None); adm = []
    for t in ts:
        z0 = t * e60; r = abs(1 - z0)
        sgn = -1.0 if abs(OM ** 2 - z0) > r else 1.0      # -1: R inside the circle; +1: R outside
        inR = lambda w: sgn * (abs(w - z0) - r) > 0
        if not inR(sp) or any(inR(w) for w in others):
            continue
        adm.append(t)
        th = np.linspace(0, 2 * np.pi, nt, endpoint=False)
        W = z0 + r * np.exp(1j * th)
        W = W[(np.abs(W) < 0.999) & (np.abs(W - 1) > 1e-3) & (np.abs(W - OM) > 1e-3)]
        if len(W) == 0:
            continue
        d = field_dirs(M, Minv, W)
        cosang = (np.conj(sgn * (W - z0) / r) * d).real
        if cosang.min() > best[0]:
            best = (cosang.min(), t)
    return best, (len(adm), (min(adm), max(adm)) if adm else None)


def run_pencil2(seed, n):
    rng = np.random.default_rng(seed)
    tested = found = 0
    for it in range(20 * n):
        if tested >= n:
            break
        w = np.sqrt(rng.uniform(0, 1)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        if abs(w) < 0.03 or abs(w) > 0.98:
            continue
        ts_ = taustar(w); t0 = tau0(w)
        if t0 is None:
            continue
        fr = rng.uniform(0.02, 0.98)
        cb = Xw(w, t0 + (ts_ - t0) * fr)
        if not in_ch0(cb):
            continue
        out = pencil_scan2(cb, rng)
        if out is None:
            continue
        tested += 1
        (m, t), info = out
        found += m > 0
        print(f"w={w:.3f} frac={fr:.2f} best margin={m:+.4f} at t={t}  admissible {info}", flush=True)
    print("pencil barriers found:", found, "of", tested)


def circ3(a, b, c):
    """centre and radius of the circle through three points (None if collinear)."""
    d = 2 * (a.real * (b.imag - c.imag) + b.real * (c.imag - a.imag) + c.real * (a.imag - b.imag))
    if abs(d) < 1e-14:
        return None
    ux = ((abs(a) ** 2) * (b.imag - c.imag) + (abs(b) ** 2) * (c.imag - a.imag) + (abs(c) ** 2) * (a.imag - b.imag)) / d
    uy = ((abs(a) ** 2) * (c.real - b.real) + (abs(b) ** 2) * (a.real - c.real) + (abs(c) ** 2) * (b.real - a.real)) / d
    z0 = ux + 1j * uy
    return z0, abs(a - z0)


def arc_scan(cb, rng, alphas=np.radians(np.arange(-58, 0, 4)), betas=np.radians(np.arange(122, 180, 4)),
             lams=np.linspace(0.05, 0.95, 10), nt=900):
    """circles through e^{i alpha} (alpha in S_5), e^{i beta} (beta in S_2) and m' + lam (s' - m'); R = the part of
    the unit disc on the side containing s'. Requires 1, omega on the arc of R, m', s2, s5 outside R."""
    M, Minv, pts = crit_w(cb, rng)
    if len(pts) != 5:
        return None
    ins0 = [(w, rp) for w, rp in pts if abs(w) < 1 and 0 < np.angle(w) < np.pi / 3]
    sp = [w for w, rp in ins0 if rp > 1]; mp = [w for w, rp in ins0 if rp < 1]
    if len(sp) != 1 or len(mp) != 1:
        return None
    sp = sp[0]; mp = mp[0]
    others = [w for w, rp in pts if abs(w - sp) > 1e-9 and abs(w) < 1]
    best = (-np.inf, None)
    for al in alphas:
        for be in betas:
            pa, pb = np.exp(1j * al), np.exp(1j * be)
            for lam in lams:
                P = mp + lam * (sp - mp)
                cc = circ3(pa, pb, P)
                if cc is None:
                    continue
                z0, r = cc
                sgn = 1.0 if abs(sp - z0) > r else -1.0     # +1: R outside the circle
                inR = lambda w: sgn * (abs(w - z0) - r) > 0
                if not inR(sp) or any(inR(w) for w in others) or not (inR(1 + 0j) or True):
                    continue
                # 1 and omega must lie on the C0-arc of R: check midpoint-side test on C0
                if not (sgn * (abs(1 - z0) - r) > 0 and sgn * (abs(OM - z0) - r) > 0):
                    continue
                if sgn * (abs(OM ** 2 - z0) - r) > 0:
                    continue
                th = np.linspace(0, 2 * np.pi, nt, endpoint=False)
                W = z0 + r * np.exp(1j * th)
                W = W[np.abs(W) < 0.9995]
                if len(W) == 0:
                    continue
                d = field_dirs(M, Minv, W)
                cosang = (np.conj(-sgn * (W - z0) / r) * d).real
                if cosang.min() > best[0]:
                    best = (cosang.min(), (np.degrees(al), np.degrees(be), lam))
    return best, sp, mp


def run_arcs(seed, n, fr_lo=0.02, fr_hi=0.98):
    rng = np.random.default_rng(seed)
    tested = found = 0
    for it in range(20 * n):
        if tested >= n:
            break
        w = np.sqrt(rng.uniform(0, 1)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        if abs(w) < 0.03 or abs(w) > 0.98:
            continue
        ts_ = taustar(w); t0 = tau0(w)
        if t0 is None:
            continue
        fr = rng.uniform(fr_lo, fr_hi)
        cb = Xw(w, t0 + (ts_ - t0) * fr)
        if not in_ch0(cb):
            continue
        out = arc_scan(cb, rng)
        if out is None:
            continue
        tested += 1
        (m, par), sp, mp = out
        found += m > 0
        print(f"m'={mp:.3f} s'={sp:.3f} frac={fr:.2f} best margin={m:+.4f} (alpha, beta, lam)={par}", flush=True)
    print("arc barriers found:", found, "of", tested)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'lines'
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    {'circles': run_circles, 'pencil': run_pencil, 'pencil2': run_pencil2, 'lines': run_lines,
     'arcs': run_arcs}[mode](seed, n)
