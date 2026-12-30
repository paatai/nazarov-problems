# Curated by Paata Ivanisvili
# Exact, degree-separated evaluation of the functionals H_m of constructor_A.md.
# Circle: H_W(alpha) = int W log|a|^2 dm.  Line: H_A(x) for two-sided Jacobi matrices.
# Everything is computed from the coefficient side (Taylor coefficients at z=0 of log a),
# as a truncated polynomial in the amplitude parameter t (x -> t x), with mpmath numbers.
from mpmath import mp, mpf, mpc, matrix
import mpmath as mpm


def trig_mul(A, B):
    """product of two Laurent polynomials given as dict power->coefficient"""
    C = {}
    for i, a in A.items():
        for j, b in B.items():
            C[i + j] = C.get(i + j, 0) + a * b
    return C


def trig_pow(A, n):
    R = {0: mpf(1)}
    for _ in range(n):
        R = trig_mul(R, A)
    return R


def weight_circle(points):
    """W = prod (1-cos(theta-theta_k))^{m_k}; points = list of (theta_k, m_k). dict j -> W_j, W=sum W_j e^{ij theta}"""
    W = {0: mpf(1)}
    for th, m in points:
        f = {0: mpf(1), 1: -mpm.expj(-th) / 2, -1: -mpm.expj(th) / 2}
        W = trig_mul(W, trig_pow(f, m))
    return W


def weight_line(Acoef):
    """W(phi) = 4 sin^2(phi) A(2cos phi), Acoef = list of coefficients of A in powers of y (low to high)"""
    y = {1: mpf(1), -1: mpf(1)}
    A = {}
    P = {0: mpf(1)}
    for c in Acoef:
        for j, v in P.items():
            A[j] = A.get(j, 0) + mpf(c) * v
        P = trig_mul(P, y)
    s = {0: mpf(2), 2: mpf(-1), -2: mpf(-1)}  # 4 sin^2 = 2 - z^2 - z^-2
    return trig_mul(A, s)


# --- truncated bivariate polynomials: list over t-degree r (0..R) of lists over z-degree (0..M)
def bz(R, M):
    return [[mpf(0)] * (M + 1) for _ in range(R + 1)]


def bmul(P, Q, R, M):
    S = bz(R, M)
    for r1 in range(R + 1):
        for j1 in range(M + 1):
            a = P[r1][j1]
            if a == 0:
                continue
            for r2 in range(R + 1 - r1):
                row = Q[r2]
                out = S[r1 + r2]
                for j2 in range(M + 1 - j1):
                    b = row[j2]
                    if b != 0:
                        out[j1 + j2] += a * b
    return S


def blog(P, R, M):
    """log(1+U), P=1+U with U of positive z-degree"""
    U = [row[:] for row in P]
    U[0][0] -= 1
    S = bz(R, M)
    V = [row[:] for row in U]
    k = 1
    kmax = min(R, M)
    while k <= kmax:
        s = mpf((-1) ** (k + 1)) / k
        for r in range(R + 1):
            for j in range(M + 1):
                S[r][j] += s * V[r][j]
        k += 1
        if k <= kmax:
            V = bmul(V, U, R, M)
    return S


def H_circle_deg(alpha, W, R):
    """list [H^{(0)},...,H^{(R)}] of the homogeneous parts of H_W at the finite sequence alpha"""
    M = max(abs(j) for j in W)
    b = bz(R, M)
    a = bz(R, M)
    a[0][0] = mpf(1)
    for al in reversed(alpha):
        alc = mpm.conj(al)
        nb = bz(R, M)
        na = [row[:] for row in a]
        for r in range(R + 1):
            br = b[r]
            nbr = nb[r]
            for j in range(M):
                nbr[j + 1] = br[j]
            if r >= 1:
                ar = a[r - 1]
                for j in range(M + 1):
                    nbr[j] = nbr[j] + al * ar[j]
                br1 = b[r - 1]
                nar = na[r]
                for j in range(M):
                    nar[j + 1] = nar[j + 1] + alc * br1[j]
        a, b = na, nb
    L = blog(a, R, M)
    H = [mpf(0)] * (R + 1)
    for r in range(R + 1):
        s = mpf(0)
        for j in range(1, M + 1):
            s += 2 * mpm.re(W.get(-j, 0) * L[r][j])
        if r >= 2 and r % 2 == 0:
            k = r // 2
            s += mpm.re(W[0]) * mpm.fsum(abs(al) ** (2 * k) for al in alpha) / k
        H[r] = s
    return H


def H_line_deg(x, W, R):
    """x: dict j -> x_j (x_{2n}=2(p_n-1), x_{2n+1}=q_n). Returns homogeneous parts of H_A, W=weight_line(A)."""
    M = max(abs(j) for j in W)
    js = [j for j in x if x[j] != 0]
    n1 = min(js) // 2 - 1
    n2 = max(js) // 2 + 1
    g1 = bz(R, M)  # g_{n+1}
    g0 = bz(R, M)  # g_n
    g0[0][0] = mpf(1)
    g1[0][0] = mpf(1)
    for n in range(n2, n1 - M // 2 - 3, -1):
        q = x.get(2 * n + 1, 0)
        pp = x.get(2 * n + 2, 0)  # p_{n+1} = 1 + t pp/2 ; p^2 = 1 + t pp + t^2 pp^2/4
        new = [row[:] for row in g0]
        for r in range(R + 1):
            nr = new[r]
            gr = g0[r]
            g1r = g1[r]
            for j in range(M - 1):
                nr[j + 2] = nr[j + 2] + gr[j] - g1r[j]
            if r >= 1:
                if q != 0:
                    gg = g0[r - 1]
                    for j in range(M):
                        nr[j + 1] = nr[j + 1] - q * gg[j]
                if pp != 0:
                    gg = g1[r - 1]
                    for j in range(M - 1):
                        nr[j + 2] = nr[j + 2] - pp * gg[j]
            if r >= 2 and pp != 0:
                gg = g1[r - 2]
                c = pp * pp / 4
                for j in range(M - 1):
                    nr[j + 2] = nr[j + 2] - c * gg[j]
        g1, g0 = g0, new
    L = blog(g0, R, M)
    H = [mpf(0)] * (R + 1)
    for r in range(R + 1):
        s = mpf(0)
        for j in range(1, M + 1):
            s += W.get(j, 0) * L[r][j]
        if r >= 1:
            pw = mpm.fsum((x[j] / 2) ** r for j in x if j % 2 == 0)
            s -= W[0] * mpf((-1) ** (r + 1)) / r * pw
        H[r] = s
    return H


def poly_from_roots_pow(base, n):
    """coefficients of base(y)^n, base = list low->high"""
    P = [mpf(1)]
    for _ in range(n):
        Q = [mpf(0)] * (len(P) + len(base) - 1)
        for i, a in enumerate(P):
            for j, b in enumerate(base):
                Q[i + j] += a * b
        P = Q
    return P


def H_line_full(x, Acoef):
    """full H_A(x) (all degrees) from the coefficient side, via t=1: same recursion without t-grading"""
    W = weight_line(Acoef)
    M = max(abs(j) for j in W)
    js = [j for j in x if x[j] != 0]
    n1 = min(js) // 2 - 1
    n2 = max(js) // 2 + 1
    g1 = [mpf(0)] * (M + 1)
    g0 = [mpf(0)] * (M + 1)
    g0[0] = g1[0] = mpf(1)
    for n in range(n2, n1 - M // 2 - 3, -1):
        q = x.get(2 * n + 1, 0)
        p2 = (1 + mpf(x.get(2 * n + 2, 0)) / 2) ** 2
        new = g0[:]
        for j in range(M):
            new[j + 1] -= q * g0[j]
        for j in range(M - 1):
            new[j + 2] += g0[j] - p2 * g1[j]
        g1, g0 = g0, new
    # log series
    c = [mpf(0)] * (M + 1)
    for k in range(1, M + 1):
        s = k * g0[k]
        for i in range(1, k):
            s -= i * c[i] * g0[k - i]
        c[k] = s / k
    s = mpm.fsum(W.get(j, 0) * c[j] for j in range(1, M + 1))
    s -= W[0] * mpm.fsum(mpm.log(1 + mpf(x[j]) / 2) for j in x if j % 2 == 0)
    return s


def H_circle_full(alpha, W):
    M = max(abs(j) for j in W)
    b = [mpf(0)] * (M + 1)
    a = [mpf(0)] * (M + 1)
    a[0] = mpf(1)
    for al in reversed(alpha):
        alc = mpm.conj(al)
        nb = [al * a[j] + (b[j - 1] if j else 0) for j in range(M + 1)]
        na = [a[j] + (alc * b[j - 1] if j else 0) for j in range(M + 1)]
        a, b = na, nb
    c = [mpf(0)] * (M + 1)
    for k in range(1, M + 1):
        s = k * a[k]
        for i in range(1, k):
            s -= i * c[i] * a[k - i]
        c[k] = s / k
    s = 2 * mpm.re(mpm.fsum(W.get(-j, 0) * c[j] for j in range(1, M + 1)))
    s -= mpm.re(W[0]) * mpm.fsum(mpm.log(1 - abs(al) ** 2) for al in alpha)
    return s
