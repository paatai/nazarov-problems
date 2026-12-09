"""||R|| (= mean of |F_R| over a fine grid, FFT) for example sets related to R2-R4.
Evidence only; grid factor f=8 (relative error ~1e-3 in the paper's tests).

Run: nice -n 10 timeout 600 python3 norms_examples.py
"""
import numpy as np
import scipy.fft as sfft

rng = np.random.default_rng(7)


def norm_of(points, f=8):
    pts = np.asarray(points)
    lo = pts.min(axis=0)
    span = int((pts.max(axis=0) - lo).max()) + 1
    M = 1 << int(np.ceil(np.log2(f * span)))
    A = np.zeros((M, M))
    A[(pts[:, 0] - lo[0]) % M, (pts[:, 1] - lo[1]) % M] = 1.0
    return np.mean(np.abs(sfft.fft2(A, workers=2)))


def Q(N):
    k = np.arange(N)
    return {(x, y) for x in k for y in k}


print("R4: Q_N plus a random frame (density 1/2) in [-w,-1] x [-N/2, 3N/2)")
print("    ratio = ||R|| / (ln(N+1) ln((N+w+1)/(w+1)))")
for N in [32, 64, 128, 256]:
    for w in [0, 2, N // 8, N // 2, N]:
        S = Q(N)
        for x in range(-w, 0):
            for y in range(-N // 2, 3 * N // 2):
                if rng.random() < 0.5:
                    S.add((x, y))
        n = norm_of(list(S))
        den = np.log(N + 1) * np.log((N + w + 1) / (w + 1))
        print(f"  N={N:4d} w={w:4d}  ||R||={n:8.3f}  ratio={n/den:7.3f}")

print("R3: rectilinear sets (union of grid cells containing Q_N), ||R||/ln^2 N")
for N in [32, 64, 128, 256]:
    for trial in range(3):
        m = 6
        X = sorted(set([-0.5, N - 0.5] + list(-0.5 - rng.integers(1, N // 2, size=2))
                       + list(N - 0.5 + rng.integers(1, N // 2, size=2))))[:m]
        Y = sorted(set([-0.5, N - 0.5] + list(-0.5 - rng.integers(1, N // 2, size=2))
                       + list(N - 0.5 + rng.integers(1, N // 2, size=2))))[:m]
        if X[0] > -1 or X[-1] < N - 0.5 or Y[0] > -1 or Y[-1] < N - 0.5:
            continue
        S = set()
        for i in range(len(X) - 1):
            for j in range(len(Y) - 1):
                xs = range(int(X[i] + 0.5), int(X[i + 1] + 0.5))
                ys = range(int(Y[j] + 0.5), int(Y[j + 1] + 0.5))
                inside_Q = X[i] >= -0.5 and X[i + 1] <= N - 0.5 and Y[j] >= -0.5 and Y[j + 1] <= N - 0.5
                if inside_Q or rng.random() < 0.5:
                    S |= {(x, y) for x in xs for y in ys}
        n = norm_of(list(S))
        print(f"  N={N:4d} cuts X={X} Y={Y}  ||R||={n:8.3f}  ||R||/ln^2N={n/np.log(N)**2:.3f}")

print("R2: Q_N united with m-1 thin random needles (convex), ||R||/ln^2 N")
for N in [32, 64, 128, 256]:
    for m in [2, 4]:
        S = Q(N)
        for _ in range(m - 1):
            p = np.array([rng.uniform(0, N), rng.uniform(0, N)])
            ang = rng.uniform(0, 2 * np.pi)
            u = np.array([np.cos(ang), np.sin(ang)])
            L = rng.uniform(N / 2, 2 * N)
            width = 0.8
            xs = np.arange(-2 * N, 3 * N)
            X1, X2 = np.meshgrid(xs, xs, indexing="ij")
            d = np.stack([X1 - p[0], X2 - p[1]], axis=-1)
            t = d @ u
            perp = np.abs(d @ np.array([-u[1], u[0]]))
            mask = (t >= 0) & (t <= L) & (perp <= width / 2) & (np.abs(X1) <= 2 * N) & (np.abs(X2) <= 2 * N)
            S |= set(zip(X1[mask].tolist(), X2[mask].tolist()))
        n = norm_of(list(S))
        print(f"  N={N:4d} m={m}  |R|={len(S):6d}  ||R||={n:8.3f}  ||R||/ln^2N={n/np.log(N)**2:.3f}")
