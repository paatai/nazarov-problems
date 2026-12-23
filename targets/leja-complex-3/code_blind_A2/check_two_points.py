# Sanity checks for blind_reconstruction_A2.md (evidence only, not a proof).
# (1) Lemma 3: |x-P|^alpha |x-Q|^beta <= |x|, alpha = |Q|/(|P|+|Q|), beta = |P|/(|P|+|Q|), for points P, 0, Q, x of a convex arc of
#     turning <= theta (P left, Q right of 0), x right of 0 with |x| >= e^{-2/15}|Q|.  Printed: the largest value of the logarithm of the
#     quotient of the two sides.
# (2) The same quantity for turning > pi/4 (P, 0, Q collinear, P close to 0, x far away): it becomes positive.
# (3) I_tau for random sequences on random convex arcs (exact minimum by dynamic programming), compared with
#     4 tau^{-2} (D/Delta)^{7.52 + 15 log(1/tau)}.
import numpy as np
rng = np.random.default_rng(162)
LAM = 2 / 15


def two_point(theta, N=400000):
    """four points of a convex arc are determined by the directions psi_P <= psi_Q <= psi_x of successive chords and by lengths"""
    a = np.sort(rng.random((3, N)) * theta, axis=0)
    ext = rng.random((3, N)); a = np.where(ext < .25, 0, np.where(ext > .75, theta, a)); a = np.sort(a, axis=0)
    p = np.exp(rng.normal(0, 4, N)); P = -p * np.exp(1j * a[0])
    beyond = rng.random(N) < .5
    # x beyond Q:   Q = |Q| e^{i a1}, x = Q + d e^{i a2};   x between 0 and Q:   x = |x| e^{i a1}, Q = x + d e^{i a2}
    d = np.exp(rng.normal(0, 4, N))
    first = np.exp(1j * a[1]); second = first + d * np.exp(1j * a[2])
    k = -np.cos(a[2] - a[1]) + np.sqrt(np.exp(2 * LAM) - np.sin(a[2] - a[1]) ** 2)    # |second| = e^{LAM}
    dn = k * rng.random(N) ** .2; near = first + dn * np.exp(1j * a[2])
    x = np.where(beyond, second, first); Q = np.where(beyond, first, near)
    al = np.abs(Q) / (np.abs(P) + np.abs(Q))
    F = al * np.log(np.abs(x - P)) + (1 - al) * np.log(np.abs(x - Q)) - np.log(np.abs(x))
    # normalised by alpha*beta, because the inequality is trivial when one of the weights tends to 0
    return F.max(), F[beyond].max(), F[~beyond].max(), (F / (al * (1 - al)))[~beyond].max()


print('(1) turning, max log quotient: all, x beyond Q, x between 0 and Q; last column: the third one divided by alpha*beta')
for th in (0.0, np.arctan(1 / 6), np.pi / 8, np.pi / 4):
    print('  theta=%.4f  %.3e  %.3e  %.3e  %.3f' % ((th,) + two_point(th)))
print('(2) psi/pi, log quotient for P=-0.01, Q=1, x=1+d e^{i psi}, maximum over d')
for r in (.2, .25, .26, .3, .4, .5):
    d = np.exp(np.linspace(-3, 8, 4000)); x = 1 + d * np.exp(1j * np.pi * r); p = .01
    F = (np.log(np.abs(x + p)) + p * np.log(np.abs(x - 1))) / (1 + p) - np.log(np.abs(x))
    print('  %.2f  %.3e' % (r, F.max()))


def arc(theta, n):
    """n points of a random convex arc of turning <= theta, distances over several scales"""
    kind = rng.integers(3)
    t = np.sort(np.concatenate([[0], rng.choice([-1, 1], n) * np.exp(-rng.random(n) * 7)]))
    if kind == 0: s = np.where(t[1:] <= 0, 0, theta)                         # corner at 0
    elif kind == 1: s = np.sort(rng.random(n)) * theta
    else: s = np.where(np.arange(n) < rng.integers(n), 0, theta)            # corner somewhere
    z = np.concatenate([[0], np.cumsum(np.diff(t) * np.exp(1j * s))]); i0 = np.where(t == 0)[0][0]
    z = z - z[i0]; return np.delete(z, i0)


def logI(x, tau):
    """x[0] = x_0, ..., x[q]; exact minimum over all chains"""
    q = len(x) - 1; best = np.full(q + 1, np.inf); best[0] = 0
    with np.errstate(divide='ignore'):
        for b in range(1, q + 1):
            c = np.cumsum(np.log(np.abs(x[b] - x[:b]))[::-1])[::-1]         # sum_{a<=j<b} log|x_b-x_j|
            best[b] = np.min(best[:b] + c) + np.log(1 / tau)
    return best[q] - np.sum(np.log(np.abs(x[1:] - x[0])))


print('(3) turning, tau, q: largest value of (log I_tau - log 4 - 2 log(1/tau))/log(D/Delta) over random sequences and over alternating')
print('    sequences x_0 = 0, |x_j| = R^(j-1), j >= 1 (points on the two arms in turn); to be compared with 7.52 + 15 log(1/tau)')
for th in (np.arctan(1 / 6), np.pi / 4):
    for tau in (1.0, .5, .1):
        for q in (12, 60):
            m1 = m2 = -np.inf
            for _ in range(300):
                z = arc(th, q); mode = rng.integers(3)
                z = z[rng.permutation(q)] if mode == 0 else z[np.argsort(-np.abs(z))] if mode == 1 else z[np.argsort(-np.abs(z) * np.exp(rng.normal(0, .3, q)))]
                x = np.concatenate([[0], z]); D = np.abs(z).max(); De = np.abs(z[:-1]).min()
                m1 = max(m1, (logI(x, tau) - np.log(4) - 2 * np.log(1 / tau)) / np.log(D / De))
            for R in np.exp(np.linspace(.05, 2.5, 60)):
                a = th * rng.random(2)
                z = R ** np.arange(q) * np.where(np.arange(q) % 2 == 0, np.exp(1j * a.max()), -np.exp(1j * a.min()))
                x = np.concatenate([[0], z])
                m2 = max(m2, (logI(x, tau) - np.log(4) - 2 * np.log(1 / tau)) / ((q - 1) * np.log(R)))
            print('  theta=%.4f tau=%.1f q=%2d   random %.3f   alternating %.3f   (allowed %.2f)' % (th, tau, q, m1, m2, 7.52 + 15 * np.log(1 / tau)), flush=True)
