# Curated by Paata Ivanisvili
# Independent check of the dyadic statements (Theorem 2, Theorem 5(b)), dimension 1.
# Nazarov-Treil-Volberg (JAMS 1999, Theorem 0.2): all martingale transforms are bounded uniformly
# L^2(sigma)->L^2(w) iff (1) sup sigma_I w_I, (2),(3) the two square function (Carleson) conditions,
# (4) the positive operator T_0 with alpha_I=|D_I sigma||D_I w|/(sigma_I w_I) are bounded.
# All these quantities, and the testing constants of the sparse operator A_{S_N}, are computed by an
# exact recursion over all K=2^N levels of the tree of Section 4 (nothing is truncated).
import numpy as np, sys

a = 4.0


def combine(L, R, lenI, insparse):
    # L,R: dict of arrays for the two halves; returns the parent
    s = L['s'] + R['s']; w = L['w'] + R['w']
    sI, wI = s / lenI, w / lenI
    ds = np.abs(L['s'] - R['s']) / (lenI / 2); dw = np.abs(L['w'] - R['w']) / (lenI / 2)
    with np.errstate(divide='ignore', invalid='ignore'):
        al = np.where((s > 0) & (w > 0), ds * dw / (sI * wI), 0.0)
    P = {'s': s, 'w': w,
         'B1': L['B1'] + R['B1'] + ds**2 * w, 'B2': L['B2'] + R['B2'] + dw**2 * s}
    for k, c, m in (('t', al * sI, 'w'), ('td', al * wI, 's'),
                    ('q', np.where(insparse, sI, 0.0), 'w'), ('qd', np.where(insparse, wI, 0.0), 's')):
        m1 = L[k + '1'] + R[k + '1']; m2 = L[k + '2'] + R[k + '2']
        P[k + '1'] = m1 + c * P[m]; P[k + '2'] = m2 + 2 * c * m1 + c**2 * P[m]
    return P


def sup(P, lenI, M):
    with np.errstate(divide='ignore', invalid='ignore'):
        r = lambda x, y: float(np.max(np.where(y > 0, x / np.where(y > 0, y, 1), 0.0)))
        for name, v in (('A2', float(np.max(P['s'] * P['w'])) / lenI**2), ('sq1', r(P['B1'], P['s'])), ('sq2', r(P['B2'], P['w'])),
                        ('T0', r(P['t2'], P['s'])), ('T0d', r(P['td2'], P['w'])),
                        ('sparse', r(P['q2'], P['s'])), ('sparsed', r(P['qd2'], P['w']))):
            M[name] = max(M.get(name, 0.0), v)


KEYS = ['s', 'w', 'B1', 'B2'] + [k + i for k in ('t', 'td', 'q', 'qd') for i in '12']


def const(sig, w, ln, shape=()):
    P = {k: np.zeros(shape) for k in KEYS}
    P['s'] = np.full(shape, sig * ln); P['w'] = np.full(shape, w * ln)
    return P


def run(N, one_weight):
    K = 2**N; s = 1.0 / K; M = {}
    if one_weight: core, plus, shell, last = (1.0, 1.0), (K**-2.0, K**2.0), (1.0 / K, float(K)), (1.0, 1.0)
    else: core, plus, shell, last = (1.0, 0.0), (1.0, 1.0), (0.0, 0.0), (1.0, 0.0)
    child = const(last[0], last[1], 1.0)           # normalized cube of level K (length 1)
    pN = K // 4                                      # index of the cell P_N; the core is pN-1,pN,pN+1
    idx = np.arange(K)
    for m in range(1, K + 1):
        # child of a cell: length s/4, sigma multiplied by a, w by 1/a
        q = s / 4
        ch = {'s': child['s'] * a * q, 'w': child['w'] / a * q, 'B1': child['B1'] * a * q, 'B2': child['B2'] / a * q,
              't1': child['t1'] * q, 't2': child['t2'] * a * q, 'td1': child['td1'] * q, 'td2': child['td2'] / a * q,
              'q1': child['q1'] * q, 'q2': child['q2'] * a * q, 'qd1': child['qd1'] * q, 'qd2': child['qd2'] / a * q}
        left = combine(const(shell[0], shell[1], s / 4), ch, s / 2, False); sup(left, s / 2, M)
        G = combine(left, const(shell[0], shell[1], s / 2), s, False); sup(G, s, M)
        cc = const(core[0], core[1], s)
        PN = combine(const(core[0], core[1], s / 2), const(plus[0], plus[1], s / 2), s, True) if one_weight else const(plus[0], plus[1], s)
        if not one_weight:                           # P_N itself belongs to the sparse family
            PN['q1'] = PN['s'] / s * PN['w']; PN['q2'] = (PN['s'] / s)**2 * PN['w']
            PN['qd1'] = PN['w'] / s * PN['s']; PN['qd2'] = (PN['w'] / s)**2 * PN['s']
        sup(PN, s, M)
        lev = {k: np.where(np.abs(idx - pN) <= 1, cc[k], G[k]) for k in KEYS}
        for k in KEYS: lev[k][pN] = PN[k]
        ln = s
        for i in range(N - 1, -1, -1):               # parents of side 2^-i
            L = {k: v[0::2] for k, v in lev.items()}; R = {k: v[1::2] for k, v in lev.items()}
            ln *= 2; ins = np.zeros(2**i, bool)
            ins[0 if i <= 1 else 2**i // 4] = True   # P_0, P_1 start at 0; P_i starts at 1/4 for i>=2
            lev = combine(L, R, ln, ins); sup(lev, ln, M)
        child = {k: v[0] for k, v in lev.items()}
    return M


if __name__ == '__main__':
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    print("Two weights (sigma_N, w_N): all entries are constants for norm^2; the last two are the sparse operator")
    for N in range(3, top + 1):
        M = run(N, False)
        print("N=%2d  A2 %.3f | square functions %.3f %.3f | T0 testing %.3f %.3f || sparse testing %.2f (dual %.2f), /(N+1)^2: %.3f"
              % (N, M['A2'], M['sq1'], M['sq2'], M['T0'], M['T0d'], M['sparse'], M['sparsed'], M['sparse'] / (N + 1)**2))
    print("One weight (Section 8.3), w=1/sigma: everything divided by K^2=4^N (the size of [w]_{A_2})")
    for N in range(3, top + 1):
        M = run(N, True); K2 = 4.0**N
        print("N=%2d  A2 %.3f | square functions %.3f %.3f | T0 testing %.3f %.3f || sparse testing %.2f (dual %.2f), /(N+1)^2: %.3f"
              % (N, M['A2'] / K2, M['sq1'] / K2, M['sq2'] / K2, M['T0'] / K2, M['T0d'] / K2, M['sparse'] / K2, M['sparsed'] / K2, M['sparse'] / K2 / (N + 1)**2))
