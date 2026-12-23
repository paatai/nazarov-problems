"""Search for a martingale model for step 1 (evidence only, no proof uses it).

A perfect dyadic operator on [0,1): node type i has a 2x2 matrix M_i and child types (l_i, r_i).
Input averages (m_L, m_R) on the children give the outputs (t_L, t_R) = M_i (m_L, m_R); T* uses M_i^T.
C_i(m, o) = min of E|f|^s + E|output error|^s over f on the node with mean m and T f = o (+ error); recursion
  C_i(m, o) = min_{m_L + m_R = 2m} (C_l(m_L, o - t_L) + C_r(m_R, o - t_R))/2,   C^0 = |m|^s + |o|^s.
Goal: C_i(1, 0) bounded in the depth for T and T* and all types, while E|T1|^2 or E|T*1|^2 grows.
usage: automaton_search.py s seed n_designs k depth
"""
import sys, time
import numpy as np

s = float(sys.argv[1]); seed = int(sys.argv[2]); ND = int(sys.argv[3]); k = int(sys.argv[4]); depth = int(sys.argv[5])
rng = np.random.default_rng(seed)
G = 240
ang = np.arange(G) * np.pi / G
m0 = np.cos(ang); o0 = np.sin(ang)          # state (m, o) on the unit circle, period pi
gr = (np.sqrt(5) - 1) / 2


def interp(psi, X, Y):                       # psi: (.., G), X, Y broadcastable to (.., G, ...)
    r2 = X * X + Y * Y
    a = np.mod(np.arctan2(Y, X), np.pi) / np.pi * G
    i0 = np.floor(a).astype(np.int64)
    f = a - i0
    i0 %= G
    i1 = (i0 + 1) % G
    rows = np.arange(psi.shape[0])[:, None]
    return r2 ** (s / 2) * ((1 - f) * psi[rows, i0] + f * psi[rows, i1])


def step(psi, Ms, L, R):
    # psi: (k, G) values on the circle; returns new psi
    m = m0[None, :]; o = o0[None, :]
    pl = psi[L]; pr = psi[R]
    a, b, c, d = Ms[:, 0, 0][:, None], Ms[:, 0, 1][:, None], Ms[:, 1, 0][:, None], Ms[:, 1, 1][:, None]

    def obj(t):
        mL = m + t; mR = m - t
        return 0.5 * (interp(pl, mL, o - a * mL - b * mR) + interp(pr, mR, o - c * mL - d * mR))
    lo = np.full((psi.shape[0], G), -30.0); hi = np.full((psi.shape[0], G), 30.0)
    x1 = hi - gr * (hi - lo); x2 = lo + gr * (hi - lo)
    f1 = obj(x1); f2 = obj(x2)
    for _ in range(30):
        left = f1 < f2
        hi = np.where(left, x2, hi); lo = np.where(left, lo, x1)
        y1 = hi - gr * (hi - lo); y2 = lo + gr * (hi - lo)
        f1, f2 = np.where(left, obj(y1), f2), np.where(left, f1, obj(y2))
        x1, x2 = y1, y2
    return np.minimum(f1, f2)


def moments(Ms, L, R, n):
    # E W and E W^2 for W = T1 from each type (T acts on the constant 1)
    rs = Ms.sum(axis=2)                      # outputs on children for input 1
    mu = np.zeros(len(L)); q = np.zeros(len(L))
    for _ in range(n):
        muL, muR = mu[L], mu[R]; qL, qR = q[L], q[R]
        q = 0.5 * (qL + 2 * rs[:, 0] * muL + rs[:, 0] ** 2 + qR + 2 * rs[:, 1] * muR + rs[:, 1] ** 2)
        mu = 0.5 * (rs[:, 0] + muL + rs[:, 1] + muR)
    return mu, q


i10 = 0                                      # angle 0: (m, o) = (1, 0)
t0 = time.time()
for it in range(ND):
    Ms = rng.choice([-1.0, -0.5, 0.0, 0.5, 1.0], size=(k, 2, 2))
    L = rng.integers(0, k, size=k); R = rng.integers(0, k, size=k)
    # type k-1 is a leaf: no activity, children leaf
    Ms[k - 1] = 0; L[k - 1] = k - 1; R[k - 1] = k - 1
    Mt = np.transpose(Ms, (0, 2, 1))
    _, q1 = moments(Ms, L, R, depth); _, q2 = moments(Mt, L, R, depth)
    _, h1 = moments(Ms, L, R, depth // 3); _, h2 = moments(Mt, L, R, depth // 3)
    Rn = np.sqrt(max(q1.max(), q2.max())); Rh = np.sqrt(max(h1.max(), h2.max()))
    if Rn < 1.3 * Rh or Rn < 3:              # norm proxy does not grow
        continue
    base = np.tile(np.abs(m0) ** s + np.abs(o0) ** s, (k, 1))
    psi = base.copy(); psit = base.copy(); vh = None
    for n in range(1, depth + 1):
        psi = step(psi, Ms, L, R); psit = step(psit, Mt, L, R)
        if n == depth // 3:
            vh = max(psi[:, i10].max(), psit[:, i10].max())
        if n % 5 == 0 and max(psi[:, i10].max(), psit[:, i10].max()) > 40:
            vh = 1e-9
            break
    v = max(psi[:, i10].max(), psit[:, i10].max())
    ratio = v / vh if vh else 99
    if ratio < 1.12:
        print(f'design {it} t={time.time()-t0:.0f}s V={v:.3f} V/V3={ratio:.3f} R={Rn:.2f} R3={Rh:.2f} L={L.tolist()} R={R.tolist()} M={Ms.tolist()}', flush=True)
print(f'done {ND} designs in {time.time()-t0:.0f}s')
