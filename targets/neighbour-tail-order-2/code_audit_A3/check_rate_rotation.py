# Curated by Paata Ivanisvili
# Hostile audit of N066 A3: consistency of the rate e^{-T/2} with lower bounds. By rotation invariance the expected number of pairs (s,gamma), s in D(0,1), with
# L(gamma) >= T (L = last time with |gamma(r)-end| >= 1/2 and U >= -4, clock at 0.1) is E|{theta in [0,pi/2]: ...}|/(pi/2) along F_theta = cos f + sin g.
# Near theta_* L = -(1/lambda_1) log|theta-theta_*| + const, lambda_1 = 1+|F(s_1)|; this is used below the width 1e-14. With the second argument "level" L is
# replaced by the largest level rho=r-log|X| reached while the end is still >= 1/2 away (the levels of Proposition 34). We scan theta, detect a jump of the final zero of a separatrix, bisect to the connection theta_*, and integrate the measured width of {L >= T} on both sides.
import numpy as np, numba as nb, math, sys
from multiprocessing import Pool
N = 36; sq = np.sqrt(np.array([float(math.factorial(k)) for k in range(N + 1)])); TS = np.arange(2., 13.01, .5)
@ nb.njit(fastmath=True)
def ev(c, z):
    p = c[-1]; d = 0j; e = 0j
    for k in range(len(c) - 2, -1, -1): e = e * z + d; d = d * z + p; p = p * z + c[k]
    return p, d, 2 * e
@ nb.njit
def newton(c, z):
    for it in range(40):
        p, d, e = ev(c, z); q = d / p; F = e / p - q * q; x = np.conj(q) - z; den = 1 - abs(F) ** 2; v = (x + np.conj(F) * np.conj(x)) / den
        if abs(v) > .3: v *= .3 / abs(v)
        z = z + v
        if abs(z) > 3: return z, 0., False
        if abs(v) < 3e-16 * 4: break
    p, d, e = ev(c, z); q = d / p; F = e / p - q * q
    return z, F, abs(z - np.conj(q)) < 1e-9
@ nb.njit
def run(c, s, F, sgn, refdir, mode):
    eb = np.exp(1j * (np.pi - np.angle(F)) / 2)
    if (eb * np.conj(refdir)).real < 0: eb = -eb
    z = s + sgn * 1e-4 * eb; r = 0.; t0 = -1.; n = 0; R = np.empty(6000); Z = np.empty(6000, np.complex128); H = np.empty(6000); XX = np.empty(6000)
    while n < 6000:
        p, d, e = ev(c, z); q = d / p; X = z - np.conj(q); FF = e / p - q * q
        if t0 < 0 and abs(z - s) >= .1: t0 = r
        R[n] = r; Z[n] = z; H[n] = math.log(abs(p)) - abs(z) ** 2 / 2; XX[n] = abs(X); n += 1
        if abs(q) > 60: break
        if abs(z) > 4.2: return eb, z, -1., False
        dt = .06 / (1 + abs(X) ** 2 + .3 * abs(FF)); k1 = X
        zz = z + dt / 2 * k1; p, d, e = ev(c, zz); k2 = zz - np.conj(d / p); zz = z + dt / 2 * k2; p, d, e = ev(c, zz); k3 = zz - np.conj(d / p); zz = z + dt * k3; p, d, e = ev(c, zz); k4 = zz - np.conj(d / p)
        z = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); r += dt
        if r > 60: return eb, z, -1., False
    for _ in range(30): p, d, e = ev(c, z); z = z - p / d
    L = 0.; last = -1
    for i in range(n - 1, -1, -1):
        if abs(Z[i] - z) >= .5 and H[i] >= -4: L = R[i] - t0; last = i; break
    if mode == 1:
        L = 0.
        for i in range(last + 1):
            if R[i] >= t0: L = max(L, R[i] - t0 - math.log(XX[i]))
    return eb, z, max(L, 0.), True
@ nb.njit
def saddles(c, out):
    m = 0
    for ix in range(-6, 7):
        for iy in range(-6, 7):
            z = .19 * ix + 1j * .19 * iy
            if abs(z) > 1.2: continue
            s, F, ok = newton(c, z)
            if not ok or abs(s) > 1.1 or abs(F) <= 1: continue
            new = True
            for j in range(m):
                if abs(out[j] - s) < 1e-7: new = False
            if new and m < 20: out[m] = s; m += 1
    return m
def job(a):
    seed, mode = a
    rng = np.random.default_rng(seed); G = lambda: (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / 2 ** .5 / sq; f, g = G(), G(); C = lambda th: np.cos(th) * f + np.sin(th) * g
    W = np.zeros(len(TS)); nc = 0; step = .02; grid = np.arange(0, np.pi / 2 + 1e-9, step); prev = None; buf = np.empty(20, np.complex128); lam = []
    for th in grid:
        c = C(th); m = saddles(c, buf); cur = []
        for j in range(m):
            s, F, ok = newton(c, buf[j]); eb = np.exp(1j * (np.pi - np.angle(F)) / 2); cur.append((s, F, eb, [run(c, s, F, sg, eb, mode) for sg in (1, -1)]))
        if prev is not None:
            for s, F, eb, br in prev:
                if not cur: continue
                k = min(range(len(cur)), key=lambda i: abs(cur[i][0] - s))
                if abs(cur[k][0] - s) > .12 or abs(s) >= 1: continue
                flip = 1 if (cur[k][2] * np.conj(eb)).real > 0 else -1
                for b, sg in enumerate((1, -1)):
                    A = br[b]; B = cur[k][3][b if flip == 1 else 1 - b]
                    if not (A[3] and B[3]) or abs(A[1] - B[1]) < .25: continue
                    lo, hi, zl, zh, sl = th - step, th, A[1], B[1], s; data = []; good = True
                    while hi - lo > 2e-15:
                        mid = (lo + hi) / 2; cm = C(mid); sm, Fm, ok = newton(cm, sl)
                        if not ok or abs(sm - s) > .15: good = False; break
                        R = run(cm, sm, Fm, sg, eb, mode)
                        if not R[3]: good = False; break
                        left = abs(R[1] - zl) < abs(R[1] - zh); data.append((mid, R[2]))
                        if left: lo, zl = mid, R[1]
                        else: hi, zh = mid, R[1]
                        sl = sm
                    if not good or len(data) < 30: continue
                    ts = (lo + hi) / 2; nc += 1
                    for side in (1, -1):
                        D = sorted([(abs(x - ts), L) for x, L in data if (x - ts) * side > 0 and abs(x - ts) > 1e-14] + [(abs((th if side == 1 else th - step) - ts), (B if side == 1 else A)[2])])
                        if len(D) < 3: continue
                        d = np.log([x for x, L in D]); L = np.array([L for x, L in D])
                        q = d < d[0] + 9; good = q.sum() >= 5 and L[q].std() > 0; sl1 = np.polyfit(L[q], d[q], 1) if good else (0., 0.)     # log width = -lambda_1 L + const
                        if good and -12 < sl1[0] < -1.9: lam.append(-sl1[0])
                        else: continue
                        for i, T in enumerate(TS):                                          # connected part of {L >= T} next to theta_*; beyond the data: the fit
                            if T >= L[0]: W[i] += np.exp(sl1[0] * T + sl1[1]); continue
                            idx = np.nonzero(L < T)[0]
                            if len(idx) == 0: W[i] += np.exp(d[-1])
                            elif idx[0] > 0: j = idx[0]; W[i] += np.exp(d[j - 1] + (L[j - 1] - T) / (L[j - 1] - L[j]) * (d[j] - d[j - 1]))
        prev = cur
    return W / (np.pi / 2), nc, lam
if __name__ == "__main__":
    n = int(sys.argv[1]); mode = 1 if len(sys.argv) > 2 and sys.argv[2] == "level" else 0; job((0, mode))
    with Pool(8) as P: R = P.map(job, [(k, mode) for k in range(1, n + 1)], chunksize=4)
    W = np.array([r[0] for r in R]); m = W.mean(0); se = W.std(0) / np.sqrt(n); print("lines %d, connections %d" % (n, sum(r[1] for r in R))); lam = np.array([x for r in R for x in r[2]])
    print("fitted rates at the connections: min %.3f, 5%% quantile %.3f, median %.3f, 95%% quantile %.3f (theory: %s)" % (lam.min(), np.quantile(lam, .05), np.median(lam), np.quantile(lam, .95), "2 for levels" if mode else "1+|F(s_1)| >= 2 for times"))
    for i, T in enumerate(TS):
        if i % 2 == 0: print(("Y" if mode else "T") + "=%4.1f  E#=%.3e +- %.1e   local rate %.2f   (2+2/T=%.2f)   e^{-T/2}/E# = %.1e" % (T, m[i], se[i], -np.log(m[min(i + 1, len(TS) - 1)] / m[max(i - 1, 0)]) / (TS[min(i + 1, len(TS) - 1)] - TS[max(i - 1, 0)]), 2 + 2 / T, np.exp(-T / 2) / m[i]))
