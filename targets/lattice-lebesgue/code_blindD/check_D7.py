"""Evidence for D7 (theta = 2^(1/3), alpha = (theta, theta^2)).

1. Estimate c_alpha = inf ||q.alpha|| |q|^2 over 0 < |q|_inf <= Q (an upper estimate of the true infimum).
2. For several N, T = Lambda (96N)^(1/3): find the successive minima of L = {(k, k.alpha - p)} w.r.t.
   C_T = {|x|_inf <= T, |y| <= T^-2} (LLL + enumeration of small combinations), pick the pair (u,u') with max |det|,
   and check |u|_inf, |u'|_inf <= Lambda T, |eps_i| <= Lambda T^-2, D >= T^2/(3 Lambda), and the phase variation
   max_{x in X} |x.eps| <= 1/4 computed exactly at the vertices of X.
"""
import itertools
import numpy as np
from mpmath import mp, mpf, cbrt, nint, floor

mp.dps = 60
theta = cbrt(mpf(2))
alpha = (theta, theta ** 2)


def c_alpha_estimate(Q=2000):
    th = float(theta)
    a1, a2 = th, th * th
    best = (np.inf, None)
    q1 = np.arange(-Q, Q + 1, dtype=np.float64)
    for q2 in range(0, Q + 1):
        x = q1 * a1 + q2 * a2
        d = np.abs(x - np.round(x))
        n2 = q1 ** 2 + q2 ** 2
        val = d * n2
        if q2 == 0:
            val[Q] = np.inf  # q = 0
            val[:Q] = np.inf  # use q2 = 0, q1 > 0 only (symmetry)
        i = int(np.argmin(val))
        if val[i] < best[0]:
            best = (val[i], (int(q1[i]), q2))
    q = best[1]
    x = q[0] * alpha[0] + q[1] * alpha[1]
    exact = abs(x - nint(x)) * (q[0] ** 2 + q[1] ** 2)
    return float(exact), q


def lam_of(v, T):
    k1, k2, p = v
    y = k1 * alpha[0] + k2 * alpha[1] - p
    return max(abs(mpf(k1)) / T, abs(mpf(k2)) / T, abs(y) * T ** 2)


def embed(v, T):
    k1, k2, p = v
    y = k1 * alpha[0] + k2 * alpha[1] - p
    return [mpf(k1) / T, mpf(k2) / T, y * T ** 2]


def lll(B, T, delta=mpf("0.99")):
    B = [list(b) for b in B]
    n = len(B)

    def gs(B):
        E = [embed(b, T) for b in B]
        Bs, mu = [], [[mpf(0)] * n for _ in range(n)]
        for i in range(n):
            v = E[i][:]
            for j in range(i):
                mu[i][j] = sum(E[i][t] * Bs[j][t] for t in range(3)) / sum(Bs[j][t] ** 2 for t in range(3))
                v = [v[t] - mu[i][j] * Bs[j][t] for t in range(3)]
            Bs.append(v)
        return Bs, mu

    k = 1
    while k < n:
        Bs, mu = gs(B)
        for j in range(k - 1, -1, -1):
            q = int(nint(mu[k][j]))
            if q:
                B[k] = [B[k][t] - q * B[j][t] for t in range(3)]
                Bs, mu = gs(B)
        nk = sum(x ** 2 for x in Bs[k])
        nk1 = sum(x ** 2 for x in Bs[k - 1])
        if nk >= (delta - mu[k][k - 1] ** 2) * nk1:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            k = max(k - 1, 1)
    return B


def successive_minima(T, R=6):
    B0 = [(1, 0, int(floor(alpha[0]))), (0, 1, int(floor(alpha[1]))), (0, 0, 1)]
    B = lll(B0, T)
    cands = []
    for c in itertools.product(range(-R, R + 1), repeat=3):
        if c == (0, 0, 0):
            continue
        v = tuple(sum(c[i] * B[i][t] for i in range(3)) for t in range(3))
        cands.append((lam_of(v, T), v))
    cands.sort(key=lambda z: z[0])
    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    def independent(vs):  # exact integer rank test (floats fail: the vectors are nearly coplanar)
        if len(vs) == 1:
            return any(vs[0])
        if len(vs) == 2:
            return any(cross(vs[0], vs[1]))
        cr = cross(vs[0], vs[1])
        return sum(cr[t] * vs[2][t] for t in range(3)) != 0

    chosen = []
    for lamv, v in cands:
        if independent([w for _, w in chosen] + [v]):
            chosen.append((lamv, v))
        if len(chosen) == 3:
            break
    return chosen


def check_N(N, c_al):
    Lam = max(1.0, (2.0 / c_al) ** (2.0 / 3.0))
    T = mpf(Lam) * cbrt(mpf(96) * N)
    mins = successive_minima(T)
    lams = [float(l) for l, _ in mins]
    ks = [v[:2] for _, v in mins]
    pairs = [(0, 1), (0, 2), (1, 2)]
    dets = [abs(ks[i][0] * ks[j][1] - ks[i][1] * ks[j][0]) for i, j in pairs]
    i, j = pairs[int(np.argmax(dets))]
    u, up = mins[i][1], mins[j][1]
    D = dets[int(np.argmax(dets))]
    eps = [u[0] * alpha[0] + u[1] * alpha[1] - u[2], up[0] * alpha[0] + up[1] * alpha[1] - up[2]]
    # phase variation over X = U^{-1}(Bbar_N - a'), a' in Q_N: vertices of U^{-1}(Bbar_N - a') - U^{-1}(Bbar_N - a')
    # = U^{-1}([-2N, 2N]^2) (difference set); max |x.eps| over it is attained at its vertices.
    U = [[u[0], up[0]], [u[1], up[1]]]
    det = U[0][0] * U[1][1] - U[0][1] * U[1][0]
    Uinv = [[mpf(U[1][1]) / det, -mpf(U[0][1]) / det], [-mpf(U[1][0]) / det, mpf(U[0][0]) / det]]
    V = mpf(0)
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            w = (2 * N * s1, 2 * N * s2)
            x = (Uinv[0][0] * w[0] + Uinv[0][1] * w[1], Uinv[1][0] * w[0] + Uinv[1][1] * w[1])
            V = max(V, abs(x[0] * eps[0] + x[1] * eps[1]))
    rho = (N - 1) / (2 * np.sqrt(2) * Lam * float(T))
    print(f"N=1e{int(round(np.log10(N)))}: Lambda={Lam:.3f}, T={float(T):.4g}, lambda_i={['%.3f' % l for l in lams]} "
          f"(prod={np.prod(lams):.3f}), max|u|_inf/(Lam T)={max(map(abs, u[:2] + up[:2]))/(Lam*float(T)):.3f}, "
          f"max|eps| T^2/Lam={float(max(abs(eps[0]), abs(eps[1])) * T**2)/Lam:.3f}, D/(T^2/(3Lam))={D/(float(T)**2/(3*Lam)):.2f}, "
          f"V={float(V):.4f} (<=1/4?), rho={rho:.3g}, guaranteed rho/R ~ {rho/(25*Lam**3):.3g}")


if __name__ == "__main__":
    c_est, q = c_alpha_estimate(2000)
    print(f"c_alpha estimate (|q|_inf <= 2000): {c_est:.5f} at q = {q}; proven lower bound a3^-6 B^-2 =",
          f"{1/(2*(float(cbrt(2))+float(cbrt(4)))+0.5)**2:.4f}")
    for N in [1e6, 1e9, 1e12, 1e15]:
        check_N(N, c_est)
