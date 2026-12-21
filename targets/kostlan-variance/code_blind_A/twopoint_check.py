"""Two-point structure of Kostlan's ensemble on S^m (evidence only, not used in any proof).

Sphere of radius sqrt(n), covariance K(x,y) = cos^n(d(x,y)/sqrt(n)); U(x) = (f(x), grad f(x)) has Cov U(x) = I.
For p, q at distance rho (theta = rho/sqrt(n)), B = Cov(U(p), U(q)) and S = I - B^T B is the conditional covariance
of U(q) given U(p).

Part A: B computed independently by symbolic differentiation of (u.v)^n in R^{m+1}, compared with the closed form
        B = [[k, k', 0], [-k', -k'', 0], [0, 0, g I_{m-1}]],  k = cos^n(theta), g = cos^{n-1}(theta).
Part B: scans of lambda_2(S) / min(rho, pi sqrt(n) - rho, 1)^2, of T_N(sigma) / min(N sigma, 1) and of det S / rho^(2m+6).
Part C: the time integral I = int_0^1 det(Sigma_t)^(-1/2) dt, the lambda_2 bound and the Minkowski majorant.
Part D: near-diagonal integrals int_eps^rho0 rho^(m-1) (.) d rho of the true time integral and of the Minkowski majorant.
"""
import sys
import sympy as sp
import mpmath as mp

mp.mp.dps = 60


# ---------------------------------------------------------------- Part A
def B_symbolic(m, n, theta):
    u = sp.symbols('u0:%d' % (m + 1))
    v = sp.symbols('v0:%d' % (m + 1))
    K = sum(ui * vi for ui, vi in zip(u, v)) ** n
    th = sp.Float(str(theta), 60)
    p = [1] + [0] * m
    q = [sp.cos(th), sp.sin(th)] + [0] * (m - 1)
    # tangent frames: at p e_1..e_m ; at q tau, e_2..e_m
    Fp = [[0, 1] + [0] * (m - 1)] + [[0] * j + [1] + [0] * (m - j) for j in range(2, m + 1)]
    Fq = [[-sp.sin(th), sp.cos(th)] + [0] * (m - 1)] + [[0] * j + [1] + [0] * (m - j) for j in range(2, m + 1)]

    def dirder(expr, var, a):
        return sum(ai * sp.diff(expr, xi) for ai, xi in zip(a, var))

    subs = {**{u[i]: p[i] for i in range(m + 1)}, **{v[i]: q[i] for i in range(m + 1)}}
    rows = [K] + [dirder(K, u, a) for a in Fp]          # functionals at p (in u)
    B = sp.zeros(m + 1, m + 1)
    for i, r in enumerate(rows):
        cols = [r] + [dirder(r, v, b) for b in Fq]      # functionals at q (in v)
        for j, c in enumerate(cols):
            scale = sp.sqrt(n) ** ((i > 0) + (j > 0))
            B[i, j] = sp.N(c.subs(subs) / scale, 50)
    return B


def B_closed(m, n, theta):
    c, s = mp.cos(theta), mp.sin(theta)
    k = c ** n
    k1 = -mp.sqrt(n) * c ** (n - 1) * s
    k2 = (n - 1) * c ** (n - 2) * s ** 2 - c ** n
    g = c ** (n - 1)
    B = mp.zeros(m + 1, m + 1)
    B[0, 0], B[0, 1], B[1, 0], B[1, 1] = k, k1, -k1, -k2
    for j in range(2, m + 1):
        B[j, j] = g
    return B


def part_A():
    print("Part A: symbolic B versus closed form (max abs difference)")
    worst = 0
    for m in (2, 3, 4):
        for n in (3, 4, 7, 12):
            for theta in (0.05, 0.4, 1.3, 2.2, 3.0):
                Bs = B_symbolic(m, n, theta)
                Bc = B_closed(m, n, mp.mpf(str(theta)))
                d = max(abs(mp.mpf(str(Bs[i, j])) - Bc[i, j]) for i in range(m + 1) for j in range(m + 1))
                worst = max(worst, d)
    print("  m in {2,3,4}, n in {3,4,7,12}, 5 angles: max |B_sym - B_closed| = %s" % mp.nstr(worst, 5))


# ---------------------------------------------------------------- Part B
def S_eigs(m, n, rho):
    """eigenvalues of S = I - B^T B, ascending, computed from the 2x2 block and the transverse value."""
    theta = rho / mp.sqrt(n)
    B = B_closed(2, n, theta)
    B2 = mp.matrix([[B[0, 0], B[0, 1]], [B[1, 0], B[1, 1]]])
    S2 = mp.eye(2) - B2.T * B2
    ev2 = sorted(mp.eigsy(S2)[0])
    g = mp.cos(theta) ** (n - 1)
    tr = [1 - g ** 2] * (m - 1)
    return sorted(list(ev2) + tr)


def T_N(N, sigma):
    return 2 - 2 * (1 - sigma) ** N - N ** 2 * sigma ** 2 * (1 - sigma) ** (N - 1)


def part_B():
    print("Part B1: min over sigma in (0,1] of T_N(sigma)/min(N sigma,1)  (proof uses >= 0.38)")
    for N in (2, 3, 4, 5, 10, 30, 100, 1000, 10 ** 5):
        sig = [mp.mpf(10) ** (-mp.mpf(j) / 40) for j in range(0, 8 * 40 + 1)]   # 1 .. 1e-8
        r = min(T_N(N, s) / min(N * s, 1) for s in sig)
        print("  N=%-7d min = %s" % (N, mp.nstr(r, 6)))
    print("Part B2: min over rho in (0, pi sqrt(n)/2] of lambda_2(S)/min(rho,1)^2 (m=2; m>2 only repeats the transverse value)")
    for n in (3, 4, 5, 6, 8, 10, 20, 50, 100, 1000, 10 ** 4):
        R = mp.pi * mp.sqrt(n) / 2
        grid = [mp.mpf(10) ** (-mp.mpf(j) / 20) for j in range(1, 81)] + [R * mp.mpf(j) / 400 for j in range(1, 401)]
        best = mp.inf
        arg = None
        for rho in grid:
            if rho > R:
                continue
            ev = S_eigs(2, n, rho)
            val = ev[1] / min(rho, 1) ** 2
            if val < best:
                best, arg = val, rho
        print("  n=%-6d min lambda_2/min(rho,1)^2 = %s at rho = %s" % (n, mp.nstr(best, 6), mp.nstr(arg, 4)))
    print("Part B3: det S / rho^(2m+6) for small rho (two-sided bound expected), m = 2,3,4")
    for m in (2, 3, 4):
        for n in (3, 10, 100, 10 ** 4):
            vals = []
            for rho in (mp.mpf('0.2'), mp.mpf('0.05'), mp.mpf('0.01'), mp.mpf('0.002')):
                ev = S_eigs(m, n, rho)
                d = mp.fprod(ev)
                vals.append(d / rho ** (2 * m + 6))
            print("  m=%d n=%-6d det S/rho^(2m+6) at rho=.2,.05,.01,.002: %s" % (m, n, ", ".join(mp.nstr(x, 5) for x in vals)))
    print("Part B4: smallest eigenvalue lambda_1/rho^6 and lambda_2/rho^2 for small rho (m=3)")
    for n in (3, 10, 100, 10 ** 4):
        out = []
        for rho in (mp.mpf('0.1'), mp.mpf('0.01'), mp.mpf('0.001')):
            ev = S_eigs(3, n, rho)
            out.append("rho=%s: l1/rho^6=%s l2/rho^2=%s" % (mp.nstr(rho, 2), mp.nstr(ev[0] / rho ** 6, 5), mp.nstr(ev[1] / rho ** 2, 5)))
        print("  n=%-6d " % n + "; ".join(out))


# ---------------------------------------------------------------- Part C, D
def time_integral(ev):
    f = lambda t: mp.fprod([(1 - t * t + t * t * l) ** mp.mpf(-0.5) for l in ev])
    # substitution t = 1 - u^2 removes the (1-t)^(-1/2) behaviour at t = 1
    g = lambda u: f(1 - u * u) * 2 * u
    lam = [l for l in ev if l > 0]
    pts = sorted(set([mp.mpf(0)] + [mp.sqrt(min(l, 1)) for l in lam] + [mp.mpf(1)]))
    return mp.quad(g, pts)


def minkowski_majorant(ev):
    m1 = len(ev)
    beta = mp.fprod(ev) ** (mp.mpf(1) / m1)
    f = lambda t: (1 - t * t + t * t * beta) ** (-mp.mpf(m1) / 2)
    g = lambda u: f(1 - u * u) * 2 * u
    return mp.quad(g, [0, mp.sqrt(beta), mp.sqrt(mp.sqrt(beta)), 1])


def part_C():
    print("Part C: I(rho) = int_0^1 det(Sigma_t)^(-1/2) dt, lambda_2 bound shape, Minkowski majorant (n = 100)")
    n = 100
    for m in (2, 3, 4):
        for rho in (mp.mpf('0.3'), mp.mpf('0.1'), mp.mpf('0.03'), mp.mpf('0.01')):
            ev = S_eigs(m, n, rho)
            I = time_integral(ev)
            l2b = 1 + ev[1] ** (-mp.mpf(m - 1) / 2)
            M = minkowski_majorant(ev)
            print("  m=%d rho=%-5s I=%-12s I*rho^(m-1)=%-10s I/(1+l2^-(m-1)/2)=%-9s Mink=%-12s Mink*rho^(m-1)=%s" % (
                m, mp.nstr(rho, 3), mp.nstr(I, 5), mp.nstr(I * rho ** (m - 1), 5), mp.nstr(I / l2b, 4),
                mp.nstr(M, 5), mp.nstr(M * rho ** (m - 1), 5)))


def part_D():
    print("Part D: int_eps^0.5 rho^(m-1) X(rho) d rho for X = true time integral / Minkowski majorant (n = 100)")
    n = 100
    for m in (2, 3, 4):
        for eps in (mp.mpf('1e-2'), mp.mpf('1e-3'), mp.mpf('1e-4')):
            nodes = [eps * (mp.mpf('0.5') / eps) ** (mp.mpf(j) / 40) for j in range(41)]
            true_int, mink_int = 0, 0
            for a, b in zip(nodes[:-1], nodes[1:]):
                # midpoint rule in log rho
                r = mp.sqrt(a * b)
                ev = S_eigs(m, n, r)
                w = r ** m * mp.log(b / a)        # rho^(m-1) d rho = rho^m d log rho
                true_int += w * time_integral(ev)
                mink_int += w * minkowski_majorant(ev)
            print("  m=%d eps=%-6s true=%-10s Minkowski=%s" % (m, mp.nstr(eps, 1), mp.nstr(true_int, 5), mp.nstr(mink_int, 5)))


if __name__ == "__main__":
    which = sys.argv[1:] or ["A", "B", "C", "D"]
    if "A" in which:
        part_A()
    if "B" in which:
        part_B()
    if "C" in which:
        part_C()
    if "D" in which:
        part_D()
