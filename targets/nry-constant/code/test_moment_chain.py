"""Numerical test (evidence) of the chain of Lemmas R1-R3 on random admissible polygons Q:
   c_p - c_a = J0(W,h*) <= Psi(n') <= Psi(n*) <= kappa,
where n' and n* are built exactly as in the proofs (atoms of -dw and dh at the breakpoints)."""
import random
import mpmath as mp
from geom import polygon_from_profiles, value_polygon, check_admissible
from test_reduction import random_Q

mp.mp.dps = 30
KAPPA = mp.mpf('0.0902865829580702808890140910479573487991')


def Psi(m0, m1, m2, m3):
    A = 1 - m2 / 2
    Ma = -mp.mpf(1) / 2 + (3 * m2 - m3) / 6
    H = m0 - m1
    X = -(m0 - 2 * m1 + m2) / 2
    return (-A + 2 * X) / (2 + 2 * H) - Ma / A


def chain(xs, up, lo):
    ell = up[-1] - lo[-1]
    eps = 1 / ell
    N = len(xs) - 1
    w, h = [], []
    for i in range(N):
        du = (up[i + 1] - up[i]) / (xs[i + 1] - xs[i]) / ell
        dl = (lo[i + 1] - lo[i]) / (xs[i + 1] - xs[i]) / ell
        w.append(du - dl)
        h.append(((mp.sqrt(eps ** 2 + du ** 2) - du) + (mp.sqrt(eps ** 2 + dl ** 2) + dl)) / 2)
    # class C conditions
    assert all(x >= -1e-25 for x in w) and all(x > 0 for x in h)
    assert all(h[i + 1] >= h[i] - 1e-25 for i in range(N - 1))
    assert all(w[i + 1] + h[i + 1] <= w[i] + h[i] + 1e-25 for i in range(N - 1))
    # measures in r = 1 + x
    mw = {}  # r -> mass
    mh = {}
    mh[mp.mpf(0)] = h[0]
    for i in range(1, N):
        r = 1 + xs[i]
        mw[r] = mw.get(r, 0) + (w[i - 1] - w[i])
        mh[r] = mh.get(r, 0) + (h[i] - h[i - 1])
        assert w[i - 1] - w[i] >= h[i] - h[i - 1] - 1e-25  # domination
    mw[mp.mpf(1)] = mw.get(mp.mpf(1), 0) + w[-1]
    mom = lambda meas, f: sum(v * f(r) for r, v in meas.items())
    # J0 directly from moments of (m_w, m_h)
    A = 1 - mom(mw, lambda r: r ** 2) / 2
    Ma = -mp.mpf(1) / 2 + mom(mw, lambda r: r ** 2 * (3 - r)) / 6
    H = mom(mh, lambda r: 1 - r)
    X = -mom(mh, lambda r: (1 - r) ** 2) / 2
    J0 = (-A + 2 * X) / (2 + 2 * H) - Ma / A
    # n' = m_h + beta delta_1, beta = int r^2 d(m_w - m_h|(0,1))
    mf = dict(mw)
    for r, v in mh.items():
        if 0 < r < 1:
            mf[r] = mf.get(r, 0) - v
    beta = mom(mf, lambda r: r ** 2)
    npr = dict(mh)
    npr[mp.mpf(1)] = npr.get(mp.mpf(1), 0) + beta
    M = [mom(npr, lambda r, k=k: r ** k) for k in range(4)]
    assert M[1] <= 1 + 1e-25
    Psi1 = Psi(*M)
    # n*: upper principal representation
    m0, m1, m2, m3 = M
    if m0 - 2 * m1 + m2 <= 1e-28:
        Ms = M
    else:
        r0 = (m1 - m2) / (m0 - m1)
        al = (m0 - m1) ** 2 / (m0 - 2 * m1 + m2)
        be = m0 - al
        assert -1e-25 <= r0 < 1 and be >= -1e-25
        Ms = [al + be, al * r0 + be, al * r0 ** 2 + be, al * r0 ** 3 + be]
        assert all(abs(Ms[k] - M[k]) < 1e-20 for k in range(3)) and Ms[3] >= m3 - 1e-25
    Psi2 = Psi(*Ms)
    return J0, Psi1, Psi2


if __name__ == "__main__":
    random.seed(11)
    cnt = 0
    worst = [0, 0, 0]
    best = -1
    while cnt < 2000:
        r = random_Q(random.randint(0, 7))
        if r is None:
            continue
        xs, up, lo = r
        if not check_admissible(xs, up, lo):
            continue
        cnt += 1
        v = value_polygon(polygon_from_profiles(xs, up, lo))
        J0, P1, P2 = chain(xs, up, lo)
        worst[0] = max(worst[0], abs(v - J0))
        worst[1] = max(worst[1], J0 - P1)
        worst[2] = max(worst[2], P1 - P2)
        best = max(best, P2)
        assert P2 <= KAPPA
    print("tested", cnt, "| max |value - J0| =", mp.nstr(worst[0], 3), "| max (J0 - Psi(n')) =", mp.nstr(worst[1], 3),
          "| max (Psi(n') - Psi(n*)) =", mp.nstr(worst[2], 3), "| max Psi(n*) =", mp.nstr(best, 12), "<= kappa")
