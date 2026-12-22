# Curated by Paata Ivanisvili
# Smallest disc containing n zeros of an n-term exponential sum with frequencies in the closed unit disc.
# Phi(x, lam) = det[exp(lam_k x_j)] / (Delta(x) Delta(lam)) * prod (n-i)!  (=1 at x=0); zeros of Phi(t*xi, lam) in t.
# r(xi, lam) = min |t| over zeros, with max|xi_j| = max|lam_k| = 1.  r_n = inf r(xi, lam)  (hypothesis (H): r_n >= eps*n).
import sys, random, math
import mpmath as mp

mp.mp.dps = 40

def phi(t, xi, lam):
    n = len(xi)
    x = [t * v for v in xi]
    M = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            M[j, k] = mp.exp(lam[k] * x[j])
    num = mp.det(M)
    dx = mp.mpf(1)
    dl = mp.mpf(1)
    for i in range(n):
        for j in range(i + 1, n):
            dx *= (x[j] - x[i])
            dl *= (lam[j] - lam[i])
    f = mp.mpf(1)
    for i in range(1, n):
        f *= mp.factorial(i)
    return num / (dx * dl) * f

def count_zeros(R, xi, lam, M=96):
    # argument principle on |t| = R
    vals = [phi(R * mp.expj(2 * mp.pi * k / M), xi, lam) for k in range(M + 1)]
    tot = mp.mpf(0)
    for k in range(M):
        tot += mp.arg(vals[k + 1] / vals[k])
    return int(mp.nint(tot / (2 * mp.pi)))

def smallest_zero(xi, lam, Rmax):
    # bisection on R with the argument principle, then Newton refinement
    if count_zeros(Rmax, xi, lam) == 0:
        return None
    lo, hi = mp.mpf(0), mp.mpf(Rmax)
    for _ in range(18):
        mid = (lo + hi) / 2
        if count_zeros(mid, xi, lam) >= 1:
            hi = mid
        else:
            lo = mid
    return hi

def normalize(v):
    m = max(abs(z) for z in v)
    return [z / m for z in v]

def rand_disc(n, rng):
    out = []
    for _ in range(n):
        r = math.sqrt(rng.random()); th = 2 * math.pi * rng.random()
        out.append(mp.mpc(r * math.cos(th), r * math.sin(th)))
    return out

if __name__ == "__main__":
    n = int(sys.argv[1]); trials = int(sys.argv[2]); seed = int(sys.argv[3])
    rng = random.Random(seed)
    best = None
    Rmax = 1.5 * n + 2
    for tr in range(trials):
        kind = tr % 4
        if kind == 0:
            lam = rand_disc(n, rng); xi = rand_disc(n, rng)
        elif kind == 1:
            lam = [mp.expj(2 * mp.pi * k / n) for k in range(n)]; xi = rand_disc(n, rng)
        elif kind == 2:
            lam = [mp.expj(2 * mp.pi * k / n) for k in range(n)]
            xi = [mp.expj(2 * mp.pi * k / n + rng.random() * 0.3) for k in range(n)]
        else:
            lam = rand_disc(n, rng)
            xi = [mp.mpc(rng.gauss(0, 1), rng.gauss(0, 1)) * 0.2 for _ in range(n - 1)] + [mp.mpc(1, 0)]
        lam = normalize(lam); xi = normalize(xi)
        r = smallest_zero(xi, lam, Rmax)
        if r is not None and (best is None or r < best[0]):
            best = (r, kind, xi, lam)
    print(f"n={n} trials={trials} best radius={mp.nstr(best[0], 6) if best else None} kind={best[1] if best else None} ratio r/n={mp.nstr(best[0]/n, 4) if best else None}")
