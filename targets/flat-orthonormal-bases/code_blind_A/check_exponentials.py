"""Theorem 3, analytic part, in high precision (mpmath), for small N.

For a multiset Xi in [-KN/2, KN/2] (N points with multiplicity) and H = span{x^r e^{i eta x}} in L^2(-1,2):
  (E1) interpolation:  f(z) = sum_j q_j f(x0 + j h), h = 1/(2KN), |z-x0| <= 1/2; print log(sum|q_j|)/(KN)  (proved <= 6);
  (E2) growth: largest eigenvalue g(t) of  int_{x1-1/4}^{x1+1/4} |f(x+it)|^2 dx  against int_{-1}^{2}|f|^2;
       print  max log g(t) / (KN|t|)  (proved <= 32);
  (E3) Bessel constant of  phi_{y,r}(f) = N^{-1/2} (rho/2)^r f^{(r)}(y)/r!,  rho = 1/(16KN), y in (rho/2)Z, 0<=y<=1+rho/2;
       print it divided by K (proved <= 512 e^2/pi = 1204.3);
  (E4) max_{0<=x<=1} k(x,x)/N, k = reproducing kernel of H in L^2(-1,2)  (proved <= 1).
"""
import sys
import mpmath as mp
import numpy as np

mp.mp.dps = 70


def expand(points):
    """list of (eta, multiplicity) -> list of (eta, r)"""
    return [(mp.mpf(e), r) for e, m in points for r in range(m)]


def gl_nodes(n=60):
    x, w = np.polynomial.legendre.leggauss(n)
    # refine the nodes in high precision by Newton steps
    X, W = [], []
    for x0 in x:
        t = mp.mpf(float(x0))
        for _ in range(4):
            p0, p1 = mp.mpf(1), t
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * t * p1 - (k - 1) * p0) / k
            dp = n * (t * p1 - p0) / (t * t - 1)
            t -= p1 / dp
        p0, p1 = mp.mpf(1), t
        for k in range(2, n + 1):
            p0, p1 = p1, ((2 * k - 1) * t * p1 - (k - 1) * p0) / k
        dp = n * (t * p1 - p0) / (t * t - 1)
        X.append(t); W.append(2 / ((1 - t * t) * dp * dp))
    return X, W


GX, GW = gl_nodes()


def values(basis, z):
    return [z ** r * mp.exp(1j * e * z) for e, r in basis]


def gram(basis, a, b, t, panels):
    """Gram matrix  int_a^b f_m(x+it) conj(f_n(x+it)) dx, composite Gauss-Legendre."""
    N = len(basis)
    G = mp.matrix(N, N)
    L = (mp.mpf(b) - a) / panels
    for p in range(panels):
        c = a + (p + mp.mpf(1) / 2) * L
        for x, w in zip(GX, GW):
            v = values(basis, c + x * L / 2 + 1j * t)
            for m in range(N):
                vm = v[m] * w * L / 2
                for n in range(m + 1):
                    G[m, n] += vm * mp.conj(v[n])
    for m in range(N):
        for n in range(m):
            G[n, m] = mp.conj(G[m, n])
    return G


def lower_inverse(L):
    N = L.rows
    M = mp.matrix(N, N)
    for i in range(N):
        M[i, i] = 1 / L[i, i]
        for j in range(i):
            s = mp.mpf(0)
            for k in range(j, i):
                s += L[i, k] * M[k, j]
            M[i, j] = -s / L[i, i]
    return M


def cholesky(G):
    N = G.rows
    L = mp.matrix(N, N)
    for i in range(N):
        for j in range(i + 1):
            s = G[i, j]
            for k in range(j):
                s -= L[i, k] * mp.conj(L[j, k])
            if i == j:
                assert mp.re(s) > 0
                L[i, i] = mp.sqrt(mp.re(s))
            else:
                L[i, j] = s / L[j, j]
    return L


def to_np(M):
    return np.array([[complex(M[i, j]) for j in range(M.cols)] for i in range(M.rows)])


def taylor(e, r, y, R):
    """Taylor coefficients c_0..c_R at y of x^r e^{iex}."""
    ey = mp.exp(1j * e * y)
    ex = [ey]
    for k in range(1, R + 1):
        ex.append(ex[-1] * 1j * e / k)
    po = [mp.binomial(r, k) * y ** (r - k) if k <= r else mp.mpf(0) for k in range(R + 1)]
    return [sum(po[i] * ex[k - i] for i in range(min(k, r) + 1)) for k in range(R + 1)]


def interpolation(basis, N, K, z):
    """q with f(z) = sum q_j f(j h) for f in H; solved from the N equations given by the basis (x0 = 0)."""
    h = 1 / (2 * mp.mpf(K) * N)
    A = mp.matrix(N, N)
    b = mp.matrix(N, 1)
    for i, (e, r) in enumerate(basis):
        for j in range(N):
            A[i, j] = (j * h) ** r * mp.exp(1j * e * j * h)
        b[i] = z ** r * mp.exp(1j * e * z)
    q = mp.lu_solve(A, b)
    return sum(abs(q[j]) for j in range(N))


def run(name, points, K):
    basis = expand(points)
    N = len(basis)
    KN = mp.mpf(K) * N
    assert max(abs(e) for e, _ in basis) <= KN / 2 + mp.mpf(10) ** -30
    panels = max(3, int(KN / 12) + 1)
    G = gram(basis, mp.mpf(-1), mp.mpf(2), mp.mpf(0), panels)
    Li = lower_inverse(cholesky(G))            # orthonormal functions: e_i = sum_j Li[i,j] f_j

    # E1
    e1 = max(mp.log(interpolation(basis, N, K, mp.mpf(1) / 2 * mp.exp(1j * a))) / KN
             for a in (0, mp.pi / 3, mp.pi / 2, mp.pi, -mp.pi / 2))
    # E2
    e2 = -np.inf
    for x1 in (mp.mpf(-1) / 4, mp.mpf(1) / 2, mp.mpf(5) / 4):
        for t in (1 / (16 * KN), 4 / (16 * KN), -1 / (4 * KN), mp.mpf(1) / 4):
            Gt = gram(basis, x1 - mp.mpf(1) / 4, x1 + mp.mpf(1) / 4, t, max(1, panels // 3))
            M = to_np(Li * Gt * Li.H)
            g = np.linalg.eigvalsh((M + M.conj().T) / 2)[-1]
            e2 = max(e2, np.log(g) / float(KN * abs(t)))
    # E3
    rho = 1 / (16 * KN)
    R = max(4, int(np.ceil(np.log2(N))) + 3)
    ny = int(mp.ceil(2 / rho))
    step = max(1, ny // 400)                   # a sub-net is used when the net is large (sum is rescaled)
    rows = []
    for l in range(0, ny + 1, step):
        y = l * rho / 2
        cols = [taylor(e, r, y, R) for e, r in basis]
        for k in range(R + 1):
            fac = (rho / 2) ** k / mp.sqrt(N)
            rows.append([complex(fac * sum(Li[i, j] * cols[j][k] for j in range(i + 1))) for i in range(N)])
    F = np.array(rows)
    e3 = np.linalg.eigvalsh(F.conj().T @ F)[-1] * step / K
    # E4
    e4 = 0.0
    for l in range(0, 41):
        v = values(basis, mp.mpf(l) / 40)
        e4 = max(e4, float(sum(abs(sum(Li[i, j] * v[j] for j in range(i + 1))) ** 2 for i in range(N))) / N)
    print(f"{name:34s} N={N:3d} K={K:3d}  E1={float(e1):6.2f} (<=6)  E2={e2:7.2f} (<=32)"
          f"  E3={e3:8.2f} (<=1204.3)  E4={e4:5.2f} (<=1)", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    for N in (4, 8, 12):
        for K in (1, 3):
            h = K * N / 2
            run("one point, multiplicity N", [(0, N)], K)
            run("two clusters at the ends", [(-h, N // 2), (h, N - N // 2)], K)
            run("unbalanced clusters", [(-h, 1), (h, N - 1)], K)
            run("equally spaced", [(-h + 2 * h * j / (N - 1), 1) for j in range(N)], K)
            run("random", [(float(x), 1) for x in np.sort(rng.uniform(-h, h, N))], K)
