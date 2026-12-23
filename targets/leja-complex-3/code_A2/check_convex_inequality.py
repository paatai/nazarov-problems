# Curated by Paata Ivanisvili
# Numerical checks for N162, constructor A2 (evidence only; the proofs do not use them).
#  (1) Lemma 2(i): two balanced references on a flat convex arc give Phi <= 0 outside the switching interval.
#  (2) Lemma 2(ii): inside the switching interval, Phi <= C [log(b/t) + log(min(a,b)/min(a,t))] (0 < t < e^{-kap} b).
# Base point 0, supporting line = real axis; the arc is the graph of a convex h >= 0, h(0) = 0, chord slopes in [-T,T].
# Phi = alpha log|z-Y_-| + beta log|z-Y_+| - log|z|, alpha = b/(a+b), beta = a/(a+b), Y_- = -a+ih(-a), Y_+ = b+ih(b).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
KAP = 0.2

def convex_heights(P, T):
    """P (N,m): increasing abscissas, one of them 0. Random convex h with h(0)=0 and h>=0:
    interval slopes nondecreasing, in [-T,0] left of 0 and in [0,T] right of 0 (extreme values with positive probability)."""
    N, m = P.shape
    right = (P[:, :-1] + P[:, 1:]) / 2 > 0
    R = rng.uniform(0, T, (N, m - 1)); e = rng.random((N, m - 1))
    R = np.where(e < 0.25, 0.0, np.where(e > 0.75, T, R))
    R = np.sort(R, axis=1)                       # nondecreasing in [0,T]
    L = np.sort(-T + R, axis=1)                  # nondecreasing in [-T,0]
    S = np.where(right, R, L)                    # left intervals come first, so S is nondecreasing
    H = np.concatenate([np.zeros((N, 1)), np.cumsum(S * np.diff(P, axis=1), axis=1)], axis=1)
    i0 = np.argmin(np.abs(P), axis=1)
    H = H - H[np.arange(N), i0][:, None]
    assert (np.diff(S, axis=1) >= -1e-15).all() and (H >= -1e-9 * np.abs(P).max(axis=1)[:, None]).all()
    return H

def phi(T, a, b, t):
    N = len(a)
    P = np.sort(np.stack([-a, np.zeros(N), b, t], axis=1), axis=1)
    H = convex_heights(P, T)
    h = lambda x: H[np.arange(N), np.argmin(np.abs(P - x[:, None]), axis=1)]
    z, Ym, Yp = t + 1j * h(t), -a + 1j * h(-a), b + 1j * h(b)
    al, be = b / (a + b), a / (a + b)
    with np.errstate(divide='ignore'):
        return al * np.log(np.abs(z - Ym)) + be * np.log(np.abs(z - Yp)) - np.log(np.abs(z))

def outside(T, N=500000):
    a, b = 10 ** rng.uniform(-3, 3, N), 10 ** rng.uniform(-3, 3, N)
    side = rng.random(N) < 0.5
    u = np.exp(-KAP) * np.where(side, b, a) * np.where(rng.random(N) < 0.5, 1 + rng.exponential(0.3, N), 10 ** rng.uniform(0, 5, N))
    t = np.where(side, u, -u); P = phi(T, a, b, t); k = np.argmax(P)
    return P[k], a[k], b[k], t[k]

def inside(T, N=500000):
    a, b = 10 ** rng.uniform(-3, 3, N), 10 ** rng.uniform(-3, 3, N)
    t = np.exp(-KAP) * b * 10 ** (-rng.uniform(0, 4, N) * (rng.random(N) < 0.7))
    P = phi(T, a, b, t); Q = P / (np.log(b / t) + np.log(np.minimum(a, b) / np.minimum(a, t)))
    k = np.argmax(Q)
    return Q[k], a[k], b[k], t[k]

if __name__ == '__main__':
    for T in (1 / 7, 0.3, 0.5, 0.7, 0.9, 1.0):
        r = max((outside(T) for _ in range(4)), key=lambda r: r[0])
        q = max((inside(T) for _ in range(2)), key=lambda r: r[0])
        print('T=%.3f  outside: max Phi = %9.2e (a=%.2g b=%.2g t=%.3g)   inside: max Phi/[...] = %.3f (a=%.2g b=%.2g t=%.3g)'
              % ((T,) + r + q), flush=True)
