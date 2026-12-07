"""(Q-b) test: Neumann potential with boundary outlet a0 and k interior sinks b_j (flux 2*pi each), |D| = pi/2 + k*pi.
A loop around the sinks needs the boundary maximum s of U to be saddle-type (U increasing along the inward normal at s).
Records d = U(s - 2h n) - U(s - h n) at the boundary-layer maximum; d > 0 would flag a saddle-type boundary maximum.
usage: neumann_bie_sink.py seed ntrials kmax"""
import numpy as np, sys
from neumann_bie import fourier_curve, is_simple, inside, DESIGNS, smooth_polygon


def prepare_area(z, dz, d2z, target):
    area = 0.5 * np.sum((z.conjugate() * dz).imag) * 2 * np.pi / z.size
    if area < 0:
        z, dz, d2z = z[::-1].copy(), -dz[::-1].copy(), d2z[::-1].copy(); area = -area
    lam = np.sqrt(target / area)
    return lam * z, lam * dz, lam * d2z, lam


def solve_sinks(z, dz, d2z, j0, bs):
    N = z.size
    sp = np.abs(dz); tau = dz / sp; n = -1j * tau
    kap = (dz.conjugate() * d2z).imag / sp ** 3
    w = sp * 2 * np.pi / N
    a0 = z[j0]; d = z - a0
    with np.errstate(divide='ignore', invalid='ignore'):
        dnlog = (n.conjugate() * d).real / np.abs(d) ** 2
    dnlog[j0] = kap[j0] / 2
    dn = dnlog - (n.conjugate() * z).real
    for b in bs:
        dn = dn + (n.conjugate() * (z - b)).real / np.abs(z - b) ** 2
    g = -dn
    Z = z[:, None] - z[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        K = (n.conjugate()[:, None] * Z).real / np.abs(Z) ** 2
    K[np.arange(N), np.arange(N)] = kap / 2
    A = -np.pi * np.eye(N) + K * w[None, :]
    sig = np.linalg.lstsq(A, g, rcond=None)[0]
    return dict(z=z, n=n, w=w, sig=sig, a0=a0, bs=bs, sp=sp, fluxerr=abs(np.sum(g * w)))


def U_at(S, X):
    X = np.asarray(X)
    h = np.sum(np.log(np.abs(X[..., None] - S['z'])) * (S['sig'] * S['w']), axis=-1)
    U = np.log(np.abs(X - S['a0'])) - np.abs(X) ** 2 / 2 + h
    for b in S['bs']:
        U = U + np.log(np.abs(X - b))
    return U


if __name__ == "__main__":
    seed = int(sys.argv[1]); ntr = int(sys.argv[2]); kmax = int(sys.argv[3])
    rng = np.random.default_rng(seed)
    N = 512
    best = -np.inf; done = 0; flagged = 0
    shapes = [(nm, *smooth_polygon([complex(*v) for v in V], N, keep=40)) for nm, V in DESIGNS.items()]
    for it in range(ntr):
        K = rng.integers(2, 7); amp = rng.uniform(0.05, 0.35)
        c = {1: 1.0}
        for k in range(2, K + 1):
            c[k] = amp * (rng.normal() + 1j * rng.normal()) / k
        shapes.append(("rnd%d" % it, *fourier_curve(c, N)))
    for name, z0, dz0, d2z0 in shapes:
        if np.min(np.abs(dz0)) < 1e-3 or not is_simple(z0):
            continue
        for k in range(1, kmax + 1):
            z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2 + k * np.pi)
            hs = np.max(np.abs(dz)) * 2 * np.pi / N
            # interior sink positions: random interior points at distance > 0.3 from the boundary
            P = []
            box = (z.real.min(), z.real.max(), z.imag.min(), z.imag.max())
            while len(P) < k:
                q = rng.uniform(box[0], box[1]) + 1j * rng.uniform(box[2], box[3])
                if inside(z, np.array([q]))[0] and np.min(np.abs(z - q)) > 0.3 and all(abs(q - p) > 0.5 for p in P):
                    P.append(q)
            for j0 in range(0, N, N // 4):
                S = solve_sinks(z, dz, d2z, j0, P)
                lay1 = z - 6 * hs * S['n']; lay2 = z - 12 * hs * S['n']
                U1 = U_at(S, lay1)
                js = int(np.argmax(U1))
                U2 = U_at(S, lay2[js:js + 1])[0]
                dlt = U2 - U1[js]
                done += 1; best = max(best, dlt)
                if dlt > 0:
                    flagged += 1
                    print("%s k=%d a0 %d: boundary max saddle-type? dU_inward=%.3e" % (name, k, j0, dlt), flush=True)
    print("done %d cases; max inward increment at boundary max = %.3e; flagged %d" % (done, best, flagged))
