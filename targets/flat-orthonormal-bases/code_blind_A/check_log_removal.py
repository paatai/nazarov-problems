"""Does the smooth cut-off remove log N?  (illustration, real scalars)

Vectors are removed one after another from R^N.  At dimension k, tau = max_y |P_E a_y|^2.
  (G) v is a standard Gaussian vector of E (no cut-off);
  (T) v is sampled from exp(-|v|^2/2) prod_y theta(<v,b_y>/T), T^2 = alpha tau (1+log(B/tau)), alpha small,
      by Gibbs sampling along an orthonormal basis of E with exact slice sampling on every line.
Printed: S = sum_j sup_y <u_j,a_y>^2, the largest value of k sup_y<u,a_y>^2/(tau(1+log(B/tau))),
the decay exponent of max_y|P_E a_y|^2, and sqrt(N) max |<v_i,a_y>| after the absorption matrix.
In (T) the first two numbers should stay bounded when N grows; in (G) they grow like log N.
"""
import sys
import time
import numpy as np
from check_absorption import absorption_matrix


def gibbs(rng, AE, T, sweeps):
    """AE: (|Y|, k) coordinates of b_y in an orthonormal basis of E; returns the coordinates of v."""
    m, k = AE.shape
    c = np.zeros(k)
    z = np.zeros(m)
    W = AE / T
    for _ in range(sweeps):
        for i in range(k):
            a = W[:, i]
            z0 = z - c[i] * a                      # <v,b_y>/T without the i-th coordinate
            act = np.abs(a) > 1e-14
            aa, zz = a[act], z0[act]
            e1, e2 = (-2 - zz) / aa, (2 - zz) / aa
            lo = max(np.minimum(e1, e2).max(), -9.0)
            hi = min(np.maximum(e1, e2).min(), 9.0)

            def logf(s):
                r = np.abs(zz + s * aa) - 1
                r = r[r > 0]
                if len(r) and r.max() >= 1:
                    return -np.inf
                return -s * s / 2 + 3 * np.log1p(-r * r).sum()

            lev = logf(c[i]) + np.log(rng.random())
            while True:
                s = lo + (hi - lo) * rng.random()
                if logf(s) >= lev:
                    break
                if s < c[i]:
                    lo = s
                else:
                    hi = s
            z = z0 + s * a
            c[i] = s
    return c


def run(rng, N, blocks, cut, alpha=0.5, sweeps=12):
    t0 = time.time()
    A = np.vstack([np.eye(N)] + [np.linalg.qr(rng.normal(size=(N, N)))[0] for _ in range(blocks - 1)])
    B = float(blocks)
    Q = np.eye(N)
    AE = A.copy()
    U, taus, normalized = [], [], []
    for k in range(N, 0, -1):
        w = (AE ** 2).sum(1)
        tau = w.max()
        taus.append(tau)
        if cut:
            T = np.sqrt(alpha * tau * (1 + np.log(B / tau)))
            c = gibbs(rng, AE, T, sweeps)
        else:
            c = rng.normal(size=k)
        c = c / np.linalg.norm(c)
        normalized.append(k * ((AE @ c) ** 2).max() / (tau * (1 + np.log(B / tau))))
        U.append(Q @ c)
        h = c.copy(); h[0] += 1.0 if c[0] >= 0 else -1.0
        h /= np.linalg.norm(h)
        Q = (Q - 2 * np.outer(Q @ h, h))[:, 1:]
        AE = (AE - 2 * np.outer(AE @ h, h))[:, 1:]
    U = np.array(U).T
    assert np.abs(U.T @ U - np.eye(N)).max() < 1e-9
    M = np.abs(A @ U).max(0)
    O, _ = absorption_matrix(M)
    V = U @ O.T
    ks = np.arange(N, 3, -1)
    slope = np.polyfit(np.log(ks / N), np.log(np.array(taus)[: len(ks)]), 1)[0]
    big = max(normalized[: N - max(8, N // 16)])
    print(f"N={N:4d} B={blocks}  {'cut-off ' if cut else 'Gaussian'}  S={(M ** 2).sum():6.2f}"
          f"  max normalized sup^2={big:6.2f}  decay exponent={slope:5.2f}"
          f"  after absorption={np.sqrt(N) * np.abs(A @ V).max():5.2f}   ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(17)
    for N in [int(a) for a in sys.argv[1:]] or [32, 64, 128, 256]:
        for blocks in (1, 2):
            for cut in (False, True):
                run(rng, N, blocks, cut)
