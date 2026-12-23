# Curated by Paata Ivanisvili
# Faster variant: Taylor coefficients of g(t)=Phi(t*xi,lam) from values on one circle (FFT), roots of the truncated series.
# Local random search (hill climbing) on (xi, lam) to minimize the smallest zero modulus.
import sys, random, math
import numpy as np
import mpmath as mp

mp.mp.dps = 30

def phi_vals(xi, lam, R, M):
    n = len(xi)
    f = mp.mpf(1)
    for i in range(1, n):
        f *= mp.factorial(i)
    dl = mp.mpf(1)
    for i in range(n):
        for j in range(i + 1, n):
            dl *= (lam[j] - lam[i])
    out = []
    for k in range(M):
        t = R * mp.expj(2 * mp.pi * k / M)
        x = [t * v for v in xi]
        A = mp.matrix(n, n)
        for j in range(n):
            for l in range(n):
                A[j, l] = mp.exp(lam[l] * x[j])
        dx = mp.mpf(1)
        for i in range(n):
            for j in range(i + 1, n):
                dx *= (x[j] - x[i])
        out.append(complex(mp.det(A) / (dx * dl) * f))
    return np.array(out)

def smallest_root(xi, lam, R, M=64):
    v = phi_vals(xi, lam, R, M)
    c = np.fft.fft(v) / M            # c[d] ~ a_d R^d
    a = c / (R ** np.arange(M))
    # truncate where the coefficients are negligible
    p = a[: M // 2][::-1]
    roots = np.roots(p)
    roots = roots[np.abs(roots) < 0.9 * R]
    if len(roots) == 0:
        return np.inf
    return float(np.min(np.abs(roots)))

def unit_disc(z):
    return [w / max(1.0, abs(w)) for w in z]

def normalize(v):
    m = max(abs(w) for w in v)
    return [w / m for w in v]

if __name__ == "__main__":
    n = int(sys.argv[1]); starts = int(sys.argv[2]); steps = int(sys.argv[3]); seed = int(sys.argv[4])
    rng = random.Random(seed)
    R = 0.8 * n + 2.0
    overall = (np.inf, None)
    for s in range(starts):
        if s == 0:
            lam = [complex(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]
            xi = [complex(math.cos(2 * math.pi * k / n + 0.1), math.sin(2 * math.pi * k / n + 0.1)) for k in range(n)]
        else:
            lam = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
            xi = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
        lam = normalize(lam); xi = normalize(xi)
        cur = smallest_root([mp.mpc(w) for w in xi], [mp.mpc(w) for w in lam], R)
        step = 0.3
        for it in range(steps):
            lam2 = normalize([w + step * complex(rng.gauss(0, 1), rng.gauss(0, 1)) for w in lam])
            xi2 = normalize([w + step * complex(rng.gauss(0, 1), rng.gauss(0, 1)) for w in xi])
            val = smallest_root([mp.mpc(w) for w in xi2], [mp.mpc(w) for w in lam2], R)
            if val < cur:
                cur, lam, xi = val, lam2, xi2
            else:
                step *= 0.93
                step = max(step, 0.02)
        if cur < overall[0]:
            overall = (cur, (xi, lam))
        print(f"  start {s}: smallest radius {cur:.4f}", flush=True)
    print(f"n={n} best={overall[0]:.4f} (n!)^(1/n)={math.factorial(n)**(1/n):.4f} n/4={n/4:.3f}")
