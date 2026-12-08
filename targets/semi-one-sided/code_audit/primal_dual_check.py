"""Independent check of the head-problem numerics of constructor_A.md Sec. 8 (evidence only; single-threaded).

K_P(rho; F) = sup |W^(0)|, ||W||_2 <= 1, int_F |W|^2 <= rho^2, spec W in (-P) u [0, inf), F = half circle {|s| < 1/4}.

Method (different from code_A, which minimizes the dual over t by golden section):
  For t > 0 let O_t be outer with |O_t|^2 = 1 + t 1_F (half circle: O_t = (1+t)^{1/4} exp(beta arctan z),
  beta = log(1+t)/pi).  Let X = u_0 + sum_m w_m u_m be the minimal-norm combination of the Gram vectors
  (u_d(-s) = c_{d-s}); then W* = X / O_t is ADMISSIBLE (spec in (-P) u [0,inf), W*^(0) = 1) and
  |W*|^2 = |X|^2 / (1 + t 1_F) on T.  Hence, exactly (finite trigonometric sums over arcs):
      Q1(t) = int |W*|^2,  QF(t) = int_F |W*|^2,
  and the PRIMAL lower bound  K >= min(Q1^{-1/2}, rho QF^{-1/2})  holds for every t, while the DUAL upper bound
      K <= sqrt((1 + t rho^2) / I(t)),  I(t) = ||X||^2,
  holds for every t.  We root-find t with QF/Q1 = rho^2, where the two bounds coincide.
Output: -log K / n for rho = e^{-A n}, lower and upper bound, to compare with code_A/out_halfcircle.txt.
"""
import sys
import mpmath as mp


def outer_coeffs_half(t, K):
    beta = mp.log(1 + t) / mp.pi
    e = [mp.mpf(1), beta]
    for k in range(1, K):
        e.append((beta * e[k] - (k - 1) * e[k - 1]) / (k + 1))
    pref = (1 + t) ** mp.mpf(0.25)
    return [pref * x for x in e[: K + 1]]


def fhat_half(k):
    """int_F e^{-2 pi i k s} ds for F = (-1/4, 1/4)."""
    if k == 0:
        return mp.mpf(1) / 2
    return mp.sin(mp.pi * k / 2) / (mp.pi * k)


def solve(t, P):
    depths = [0] + sorted(P)
    D = max(depths)
    c = outer_coeffs_half(t, D)
    vecs = []
    for d in depths:
        v = [mp.mpf(0)] * (D + 1)  # index s <-> frequency -s
        for s in range(d + 1):
            v[s] = c[d - s]
        vecs.append(v)
    # minimize || u_0 + sum_m w_m u_m || : least squares
    n1 = len(depths)
    if n1 == 1:
        X = vecs[0]
    else:
        G = mp.matrix(n1 - 1, n1 - 1)
        b = mp.matrix(n1 - 1, 1)
        for i in range(1, n1):
            for j in range(1, n1):
                G[i - 1, j - 1] = mp.fsum(vecs[i][s] * vecs[j][s] for s in range(D + 1))
            b[i - 1] = -mp.fsum(vecs[i][s] * vecs[0][s] for s in range(D + 1))
        w = mp.lu_solve(G, b)
        X = [vecs[0][s] + mp.fsum(w[i - 1] * vecs[i][s] for i in range(1, n1)) for s in range(D + 1)]
    I = mp.fsum(x * x for x in X)
    # int_F |X|^2 with X = sum_s x_s zbar^s : sum_{s,s'} x_s x_s' fhat(s - s')  (real coefficients here)
    fh = {k: fhat_half(k) for k in range(-D, D + 1)}
    XF = mp.fsum(X[s] * X[sp] * fh[s - sp] for s in range(D + 1) for sp in range(D + 1))
    Xc = I - XF
    Q1 = Xc + XF / (1 + t)
    QF = XF / (1 + t)
    return I, Q1, QF


def K_bounds(rho, P):
    lam = -mp.log(rho)
    g = lambda u: mp.log(solve(mp.e ** u, P)[2]) - mp.log(solve(mp.e ** u, P)[1]) - 2 * mp.log(rho)
    lo, hi = mp.mpf(-5), 2 * lam + 30
    glo, ghi = g(lo), g(hi)
    if glo < 0:
        # constraint int_F <= rho^2 inactive even at t ~ 0: K = 1 trivially reachable? report bounds at lo
        u = lo
    else:
        for _ in range(80):
            mid = (lo + hi) / 2
            gm = g(mid)
            if gm > 0:
                lo = mid
            else:
                hi = mid
        u = (lo + hi) / 2
    t = mp.e ** u
    I, Q1, QF = solve(t, P)
    lower = min(1 / mp.sqrt(Q1), rho / mp.sqrt(QF))
    upper = mp.sqrt((1 + t * rho ** 2) / I)
    return lower, upper, t


PATTERNS = {
    "dense": lambda n: list(range(1, n + 1)),
    "lacunary": lambda n: [2 ** j for j in range(1, n + 1)],
    "onescale": lambda n: [2 ** (n + 1) - j for j in range(n)],
}

if __name__ == "__main__":
    mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    print(f"# half circle; dps={mp.mp.dps}; columns: pattern n A  -logK/n (from primal lower bound)  "
          f"-logK/n (from dual upper bound)  log10 t*")
    for name, pat in PATTERNS.items():
        for n in range(1, nmax + 1):
            for A in [2, 4, 8]:
                rho = mp.e ** (-A * n)
                lo, up, t = K_bounds(rho, pat(n))
                print(f"{name:9s} {n} A={A}  primal {float(-mp.log(lo) / n):.6f}  dual {float(-mp.log(up) / n):.6f}"
                      f"  log10t={float(mp.log10(t)):.2f}", flush=True)
    # n = 1 asymptotics (Prop. 2.3 / Sec. 8 check): K_{1}(rho) / (rho^{1/2} log(1/rho)) -> 2 sqrt2 / pi
    print("# P={1}: K/(rho^{1/2} log(1/rho)) at log(1/rho)=5,10,20,40,80; limit 2sqrt2/pi =",
          float(2 * mp.sqrt(2) / mp.pi))
    for L in [5, 10, 20, 40, 80]:
        rho = mp.e ** (-L)
        lo, up, t = K_bounds(rho, [1])
        print(f"  L={L}: primal {float(lo / (mp.sqrt(rho) * L)):.6f}  dual {float(up / (mp.sqrt(rho) * L)):.6f}")
