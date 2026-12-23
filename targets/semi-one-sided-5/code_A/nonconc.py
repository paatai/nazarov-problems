# Curated by Paata Ivanisvili
# Non-concentration of the minimizer on E, for the measures mu = l*chi_E dm that matter for N134 (|E| = beta fixed, E a union of J arcs).
# d log cost^2/dl = 2(NC - beta), NC = int_E |v|^2 dm / |v|^2 (v the minimizer), so NC <= 1 - eps for l >= kappa*n would give
# cost <= exp(kappa*n + (1-beta-eps) l). Hill climbing of NC (kind N) or of log cost / l (kind A; the trivial bound is 1 - beta) over E, l in
# [kappa*n, Lmax] and K. Double precision; the best cases are recomputed with 300-bit balls (minimizer_arcs_hp).
# Usage: nonconc.py N|A seconds seed beta kappa Lmax nmax Qmax
import sys, time, math
import numpy as np
from adversary import delta_np
from s_up_climb import resid

def chi_hat(arcs, Q):                          # int_E zeta^{-q} dm, q = 0..Q; arcs = list of (centre, length) in units of the full circle
    q = np.arange(1, Q + 1); s = np.zeros(Q + 1, complex); s[0] = sum(L for _, L in arcs)
    for c, L in arcs: s[1:] += np.exp(-2j * np.pi * q * c) * np.sin(np.pi * q * L) / (np.pi * q)
    return s

def values(arcs, l, K):
    N = K[-1]; ch = chi_hat(arcs, N); r = resid(delta_np(l * ch, N), K); c = 1 / float((abs(r) ** 2).sum())
    idx = np.arange(N + 1)[:, None] - np.arange(N + 1)[None, :]; A = np.where(idx >= 0, ch[np.abs(idx)], np.conj(ch[np.abs(idx)]))   # A_kj = chi^(k-j)
    return c, float((np.conj(r) @ (A @ r)).real / (abs(r) ** 2).sum())

def minimizer_arcs_hp(arcs, l, K, prec=300):
    from flint import arb, acb, ctx
    from model import log_coeffs, delta_from_log, gram, Head, sq
    ctx.prec = prec; Q = max(K); ab = [(c - L / 2, c + L / 2) for c, L in arcs]
    d = delta_from_log(log_coeffs(Q, arcs=ab, depth=l), Q); G = gram(d, Q); H = Head(d, G)
    for k in K: H.add(k)
    y = H._y; v = [acb(0)] * (Q + 1); v[0] = acb(1)
    for i in range(len(H.K)):
        for m in range(1, H.K[i] + 1): v[m] = v[m] - y[i] * d[H.K[i] - m].conjugate()
    pi = arb.pi(); chi = [sum((arb(L) for _, L in arcs), arb(0))]
    for q in range(1, Q + 1):
        t = acb(0)
        for c, L in arcs: t += (acb(0, -2 * q) * pi * arb(c)).exp() * (arb(L) * q * pi).sin() / (pi * q)
        chi.append(t)
    I = acb(0)
    for j in range(Q + 1):
        for k in range(Q + 1):
            t = chi[k - j] if k >= j else chi[j - k].conjugate(); I += v[j] * v[k].conjugate() * t
    n2 = sum((sq(c) for c in v), arb(0)); return float(n2), float((I.real / n2))

if __name__ == "__main__":
    kind, T, seed, beta, kappa, Lmax, nmax, Qmax = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), *map(float, sys.argv[4:7]), int(sys.argv[7]), int(sys.argv[8])
    rng = np.random.default_rng(seed); t0 = time.time(); res = []
    def norm(ls): ls = np.maximum(ls, 1e-4); return ls * beta / ls.sum()
    def obj(cs, ls, l, K):
        try: c, nc = values(list(zip(cs, ls)), l, K)
        except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError): return -1
        if not np.isfinite(c) or c > 1e12 or c < 1 - 1e-6: return -1
        return nc if kind == "N" else 0.5 * math.log(c) / l
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); J = int(rng.integers(1, 9)); lo = kappa * n
        if lo >= Lmax: continue
        l = float(np.exp(rng.uniform(math.log(lo), math.log(Lmax)))); st = rng.integers(0, 3)
        if st == 0: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        elif st == 1: g = int(rng.integers(1, Qmax // n + 1)); K = [g * k for k in range(1, n + 1)]
        else: a = int(rng.integers(1, Qmax - n + 1)); K = list(range(a, a + n))
        cs = rng.uniform(0, 1, J); ls = norm(rng.exponential(1, J)); cur = obj(cs, ls, l, K); step = 0.2
        for it in range(200):
            cs2, ls2, l2, K2 = cs.copy(), ls.copy(), l, list(K); u = rng.random()
            if u < 0.35: cs2 = (cs + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: ls2 = norm(ls * np.exp(2 * step * rng.standard_normal(J)))
            elif u < 0.75: l2 = min(Lmax, max(lo, l * math.exp(step * rng.standard_normal())))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            v = obj(cs2, ls2, l2, K2)
            if v > cur: cs, ls, l, K, cur = cs2, ls2, l2, K2, v
            elif it % 25 == 24: step *= 0.7
        res.append((cur, l, K, [(round(float(a), 4), round(float(b), 4)) for a, b in zip(cs, ls) if b > 1e-3 * beta]))
    res.sort(key=lambda r: -r[0])
    print("%s: %d climbs (seed %d, %.0f s), beta = %g, l in [%g n, %g], n <= %d, positions <= %d. Trivial bound: %s. Largest values:" % (
        "NC = int_E|v|^2/|v|^2" if kind == "N" else "log cost / l", len(res), seed, time.time() - t0, beta, kappa, Lmax, nmax, Qmax,
        "1" if kind == "N" else "1 - beta = %g" % (1 - beta)))
    for v, l, K, arcs in res[:5]:
        n2, nc = minimizer_arcs_hp(arcs, l, K)
        print("  %.4f  (300 bits: NC = %.4f, log cost/l = %.4f)  l = %.3f  K = %s  arcs (centre, length) %s" % (v, nc, 0.5 * math.log(n2) / l, l, K, arcs), flush=True)
