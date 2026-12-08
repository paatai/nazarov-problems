"""Paper audit 2: independent numerical checks of the analytic core of
paper/reflectionless-products/main.tex.  Written from the statements only (the paper's code/ was not used).
Evidence only.

Field differences of periodic discrete measures are computed directly from
W(p)-W(q) = sum_tau w_tau [k(p-tau) - k(q-tau)],  k(t) = sign(t)|t|^{-beta}, k(0) = 0,
by a direct sum over |m| <= M periods plus exact Hurwitz-zeta tails, and cross-checked by mpmath.nsum.
"""
import mpmath as mp

mp.mp.dps = 30


def k(t, beta):
    if t == 0:
        return mp.mpf(0)
    return mp.sign(t) * abs(t) ** (-beta)


def S_pair(a, b, P, beta, M=200):
    """sum_{m in Z} [k(a - mP) - k(b - mP)], absolutely convergent."""
    a, b, P = mp.mpf(a), mp.mpf(b), mp.mpf(P)
    s = mp.mpf(0)
    for m in range(-M, M + 1):
        s += k(a - m * P, beta) - k(b - m * P, beta)
    # m > M: a - mP < 0 and b - mP < 0
    s += P ** (-beta) * (mp.zeta(beta, M + 1 - b / P) - mp.zeta(beta, M + 1 - a / P))
    # m < -M: a - mP = a + nP > 0, n = -m >= M+1
    s += P ** (-beta) * (mp.zeta(beta, M + 1 + a / P) - mp.zeta(beta, M + 1 + b / P))
    return s


def S_pair_nsum(a, b, P, beta):
    """same sum, tails by Levin-accelerated nsum instead of Hurwitz zeta"""
    a, b, P = mp.mpf(a), mp.mpf(b), mp.mpf(P)
    f = lambda m: k(a - m * P, beta) - k(b - m * P, beta)
    core = sum(f(m) for m in range(-5, 6))
    right = mp.nsum(lambda m: f(m), [6, mp.inf], method="levin")
    left = mp.nsum(lambda n: f(-n), [6, mp.inf], method="levin")
    return core + right + left


def field_diff(p, q, classes, P, beta, method="zeta"):
    fn = S_pair if method == "zeta" else S_pair_nsum
    return sum(c * fn(p - qs, q - qs, P, beta) for (qs, c) in classes)


def Phi(y, P, beta):
    """periodic kernel via Hurwitz zeta (paper Lemma 3.6(i)); used only as a cross-check."""
    y = mp.mpf(y)
    P = mp.mpf(P)
    y0 = y - P * mp.floor(y / P)
    if y0 == 0:
        return mp.mpf(0)
    return P ** (-beta) * (mp.zeta(beta, y0 / P) - mp.zeta(beta, 1 - y0 / P))


def dPhi(y, P, beta):
    y = mp.mpf(y)
    P = mp.mpf(P)
    y0 = y - P * mp.floor(y / P)
    return -beta * P ** (-1 - beta) * (mp.zeta(1 + beta, y0 / P) + mp.zeta(1 + beta, 1 - y0 / P))


def section(t):
    print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


# ---------------------------------------------------------------------------------------------------
section("(1) c_{d,s} = int_{R^{d-1}} (1+|y|^2)^{-(s+1)/2} dy = pi^{(d-1)/2} Gamma((beta+1)/2)/Gamma((s+1)/2)")
for (d, s) in [(2, 1.3), (2, 1.95), (3, 2.5), (4, 3.9), (5, 4.05)]:
    s = mp.mpf(s)
    n = d - 1
    beta = s - d + 1
    a = (s + 1) / 2
    area = 2 * mp.pi ** (mp.mpf(n) / 2) / mp.gamma(mp.mpf(n) / 2)
    direct = area * mp.quad(lambda r: r ** (n - 1) * (1 + r * r) ** (-a), [0, 1, mp.inf])
    closed = mp.pi ** (mp.mpf(n) / 2) * mp.gamma((beta + 1) / 2) / mp.gamma((s + 1) / 2)
    # (2.2): int_{R^{d-1}} u (|z|^2+u^2)^{-(s+1)/2} dz = c_{d,s} sign(u)|u|^{-beta}
    errs = []
    for u in [mp.mpf("0.37"), mp.mpf("-2.3")]:
        lhs = area * mp.quad(lambda r: r ** (n - 1) * u * (r * r + u * u) ** (-a), [0, abs(u), mp.inf])
        errs.append(abs(lhs - closed * k(u, beta)))
    print(f"d={d} s={float(s)}: direct={mp.nstr(direct,20)} closed={mp.nstr(closed,20)} "
          f"|diff|={mp.nstr(abs(direct-closed),3)}; (2.2) errors {[mp.nstr(e,3) for e in errs]}")

# ---------------------------------------------------------------------------------------------------
section("(2) Theorem C: A1>0>A2 on a grid; equilibrium of nu_delta by direct field differences")


def em_series(a, b, beta, M=2000):
    """sum_{n>=0} [(3n+a)^-beta - (3n+b)^-beta]: partial sum to M-1 plus an Euler-Maclaurin tail
    (independent of the Hurwitz-zeta form; mpmath's default nsum acceleration is unreliable here)."""
    f = lambda n: (3 * n + a) ** (-beta) - (3 * n + b) ** (-beta)
    ps = mp.fsum(f(n) for n in range(M))
    integral = -((3 * M + a) ** (1 - beta) - (3 * M + b) ** (1 - beta)) / (3 * (1 - beta))
    return ps + integral + f(M) / 2 - mp.diff(f, M, 1) / 12 + mp.diff(f, M, 3) / 720


def A1(d_, beta):
    d_ = mp.mpf(d_)
    return em_series(1 + d_, 2 - d_, beta)


def A2(d_, beta):
    d_ = mp.mpf(d_)
    return em_series(2 + 2 * d_, 1 - 2 * d_, beta)


bad = 0
cnt = 0
for beta in [0.05, 0.2, 0.4, 0.6, 0.8, 0.95]:
    for dl in [-0.2499, -0.2, -0.1, 0.0001, 0.1, 0.25, 0.4, 0.4999]:
        b_ = mp.mpf(beta)
        a1, a2 = A1(dl, b_), A2(dl, b_)
        # cross-check with the Hurwitz kernel Phi_3
        e1 = abs(a1 - Phi(1 + mp.mpf(dl), 3, b_))
        e2 = abs(a2 - Phi(2 + 2 * mp.mpf(dl), 3, b_))
        cnt += 1
        if not (a1 > 0 > a2) or e1 > 1e-20 or e2 > 1e-20:
            bad += 1
            print("FAIL", beta, dl, a1, a2, e1, e2)
print(f"sign check A1>0>A2 and series = Phi_3 at {cnt} grid points: failures = {bad}")
b_ = mp.mpf("0.5")
print("beta=0.5, delta=-0.26: A2 =", mp.nstr(A2(-0.26, b_), 12), "(positive => no positive solution, Remark 4.1(a))")

for (beta, dl) in [(0.3, 0.25), (0.5, -0.1), (0.7, 0.4), (0.9, 0.45), (0.2, -0.2)]:
    b_ = mp.mpf(beta)
    dl = mp.mpf(dl)
    a, b = -A2(dl, b_), A1(dl, b_)
    cl = [(mp.mpf(0), a), (1 + dl, b), (2 - dl, b)]
    D1 = field_diff(1 + dl, mp.mpf(0), cl, 3, b_)
    D2 = field_diff(2 - dl, mp.mpf(0), cl, 3, b_)
    D3 = field_diff(mp.mpf(3), mp.mpf(0), cl, 3, b_)
    D1n = field_diff(1 + dl, mp.mpf(0), cl, 3, b_, method="nsum")
    clw = [(mp.mpf(0), 1.3 * a), (1 + dl, b), (2 - dl, b)]
    D1w = field_diff(1 + dl, mp.mpf(0), clw, 3, b_)
    print(f"beta={beta} delta={float(dl)}: a/b={mp.nstr(a/b,11)}  W(q1)-W(q0)={mp.nstr(D1,3)} "
          f"W(q2)-W(q0)={mp.nstr(D2,3)} W(3)-W(0)={mp.nstr(D3,3)} (nsum: {mp.nstr(D1n,3)}); "
          f"with a*1.3: {mp.nstr(D1w,6)}")

# ---------------------------------------------------------------------------------------------------
section("(3) Theorem D: circulant Jacobian, eigenvalues, invertible block; Newton point of Z (N=3)")


def G_vec(x, w, N, beta):
    cl = [(r + x[r], w[r]) for r in range(N)]
    return [field_diff(r + x[r], x[0], cl, N, beta) for r in range(1, N)]


for beta in [mp.mpf("0.3"), mp.mpf("0.7")]:
    for N in [2, 3, 4, 5]:
        w = [mp.mpf(1)] * N
        J = mp.matrix(N, N)
        for r in range(N):
            for rho in range(N):
                if r == rho:
                    J[r, rho] = sum(dPhi(u, N, beta) for u in range(1, N))
                else:
                    J[r, rho] = -dPhi(r - rho, N, beta)
        # finite-difference derivative of G = (W(p_r)-W(p_0))_{r>=1} at 0
        h = mp.mpf("1e-10")
        FD = mp.matrix(N - 1, N)
        for rho in range(N):
            xp = [mp.mpf(0)] * N
            xm = [mp.mpf(0)] * N
            xp[rho] += h
            xm[rho] -= h
            gp, gm = G_vec(xp, w, N, beta), G_vec(xm, w, N, beta)
            for r in range(N - 1):
                FD[r, rho] = (gp[r] - gm[r]) / (2 * h)
        PiJ = mp.matrix(N - 1, N)
        for r in range(1, N):
            for rho in range(N):
                PiJ[r - 1, rho] = J[r, rho] - J[0, rho]
        err = max(abs(FD[i, j] - PiJ[i, j]) for i in range(N - 1) for j in range(N))
        lam_formula = [sum(dPhi(u, N, beta) * (1 - mp.cos(2 * mp.pi * j * u / N)) for u in range(1, N)) for j in range(N)]
        ev = sorted([mp.re(e) for e in mp.eig(J)[0]])
        block = mp.matrix([[FD[i, j] for j in range(1, N)] for i in range(N - 1)])
        print(f"beta={float(beta)} N={N}: |FD - Pi J|={mp.nstr(err,3)}; eig(J)={[mp.nstr(e,8) for e in ev]}; "
              f"formula={[mp.nstr(e,8) for e in sorted(lam_formula)]}; det(block)={mp.nstr(mp.det(block),6)}")

beta = mp.mpf("0.3")
N = 3
w = [mp.mpf(1), mp.mpf("1.1"), mp.mpf("0.95")]
sol = mp.findroot(lambda x1, x2: G_vec([mp.mpf(0), x1, x2], w, N, beta), (mp.mpf("0.01"), mp.mpf("-0.01")))
x = [mp.mpf(0), sol[0], sol[1]]
gaps = [1 + x[1] - x[0], 1 + x[2] - x[1], 1 + x[0] - x[2]]
res = G_vec(x, w, N, beta)
resn = [field_diff(r + x[r], x[0], [(q + x[q], w[q]) for q in range(N)], N, beta, method="nsum") for r in range(1, N)]
print("N=3, beta=0.3, w=(1,1.1,0.95): x =", [mp.nstr(v, 12) for v in x], " gaps =", [mp.nstr(g, 7) for g in gaps])
print("   residual (zeta tails):", [mp.nstr(v, 3) for v in res], " residual (nsum):", [mp.nstr(v, 3) for v in resn])
# N=2: Z = {x0 = x1} globally in U (Phi_2 vanishes exactly on Z)
w2 = [mp.mpf(1), mp.mpf("1.4")]
for x1 in [mp.mpf("0.1"), mp.mpf("-0.2")]:
    print(f"N=2, w=(1,1.4), x=(0,{float(x1)}): G = {mp.nstr(G_vec([mp.mpf(0), x1], w2, 2, beta)[0], 8)}; "
          f"x=(0.1,0.1): G = {mp.nstr(G_vec([mp.mpf('0.1'), mp.mpf('0.1')], w2, 2, beta)[0], 3)}")

# ---------------------------------------------------------------------------------------------------
section("(4) Lemma 4.2 / Prop. 4.3: S(theta) = sum n^-beta sin(n theta) > 0 on (0,pi); weighted lattices")
for beta in [mp.mpf("0.05"), mp.mpf("0.3"), mp.mpf("0.7"), mp.mpf("0.99")]:
    vals = [mp.im(mp.polylog(beta, mp.exp(1j * mp.pi * i / 60))) for i in range(1, 60)]
    th = mp.mpf(1)
    integ = mp.sin(th) / mp.gamma(beta) * mp.quad(
        lambda u: u ** (beta - 1) * mp.exp(-u) / (1 - 2 * mp.exp(-u) * mp.cos(th) + mp.exp(-2 * u)), [0, 1, mp.inf])
    print(f"beta={float(beta)}: min S on grid = {mp.nstr(min(vals),6)}; S(1): polylog {mp.nstr(mp.im(mp.polylog(beta, mp.exp(1j))),15)}, "
          f"integral {mp.nstr(integ,15)}")
beta = mp.mpf("0.4")
for w in [[1, 2, 1], [1, 2, 1, 2], [1, 2, 3, 2], [2, 1, 1, 2, 1, 1]]:
    N = len(w)
    cl = [(mp.mpf(r), mp.mpf(w[r])) for r in range(N)]
    Gs = [field_diff(mp.mpf(r), mp.mpf(0), cl, N, beta) for r in range(1, N)]
    print(f"equally spaced, weights {w}: W(r)-W(0) = {[mp.nstr(g, 6) for g in Gs]}")

# ---------------------------------------------------------------------------------------------------
section("(5) Proposition G: zero field, Theta = pi cot(pi beta/2) B(beta/2, 1-beta)")
for beta in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")]:
    lam = beta / 2 - 1
    Theta = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
    t = mp.mpf("1.7")
    V = mp.quad(lambda tau: (t - tau) ** (-beta) * tau ** lam, [0, t]) - mp.quad(
        lambda tau: (tau - t) ** (-beta) * tau ** lam, [t, 2 * t, mp.inf])

    def e(xx):
        xx = mp.mpf(xx)
        lo = max(mp.mpf(0), xx - 1)
        pts = [lo, xx, xx + 1] if lo < xx else [xx, xx + 1]
        left = mp.quad(lambda y: (xx - y) ** (-beta) * y ** lam, [lo, xx]) if lo < xx else 0
        right = mp.quad(lambda y: (y - xx) ** (-beta) * y ** lam, [xx, xx + 1])
        return left - right

    mp.mp.dps = 20
    Th_num = mp.quad(lambda xx: e(xx) * xx ** lam, [0, 1, 2, 10, mp.inf])
    mp.mp.dps = 30
    logint = mp.quad(lambda u: (1 - u) ** (-beta) * u ** lam * mp.log(1 / u), [0, mp.mpf(1) / 2, 1])
    print(f"beta={float(beta)}: field V(1.7)={mp.nstr(V,3)}; Theta closed={mp.nstr(Theta,15)}; "
          f"int e(x)x^lam={mp.nstr(Th_num,12)}; log-integral={mp.nstr(logint,15)}")

# direct evaluation of ell_nu(g) from (2.7) for g = tent_0 - c * tent_2 (half-width 1), J = (-2, 4)
mp.mp.dps = 18
for beta in [mp.mpf("0.5"), mp.mpf("0.8")]:
    lam = beta / 2 - 1
    Theta = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
    m0 = 1 / ((lam + 1) * (lam + 2))
    m2 = mp.quad(lambda tt: (1 - abs(tt - 2)) * tt ** lam, [1, 2, 3])
    c = m0 / m2

    def g(tt):
        return max(0, 1 - abs(tt)) - c * max(0, 1 - abs(tt - 2))

    brk = [0, 1, 2, 3, 4]

    def inner(tt):
        pts = [p for p in brk if p < tt] + [tt]
        return mp.quad(lambda tau: (tt - tau) ** (-beta) * (g(tau) - g(tt)) * tau ** lam, pts)

    near = mp.quad(lambda tt: inner(tt) * tt ** lam, brk)

    def kg(tt):
        return mp.quad(lambda tau: (tt - tau) ** (-beta) * g(tau) * tau ** lam, [0, 1, 2, 3])

    far = mp.quad(lambda tt: kg(tt) * tt ** lam, [4, 8, 30, mp.inf])
    print(f"beta={float(beta)}: ell_nu(g) from (2.7) = {mp.nstr(near+far,10)} (near {mp.nstr(near,10)}, far {mp.nstr(far,6)}); "
          f"Theta*g(0) = {mp.nstr(Theta,10)}")
mp.mp.dps = 30

# Remark 6.1(a)
for beta in [mp.mpf("0.3"), mp.mpf("0.7")]:
    lam = beta / 2 - 1
    I = mp.quad(lambda u: abs(1 - u) ** (-beta) * u ** lam, [0, 1, 2, mp.inf])
    print(f"Remark 6.1(a), beta={float(beta)}: int_0^inf |1-u|^-beta u^lam du = {mp.nstr(I,15)}, 2B = {mp.nstr(2*mp.beta(beta/2,1-beta),15)}")

# ---------------------------------------------------------------------------------------------------
section("(6) Proposition H: Fourier coefficients of Phi_1")
for beta in [mp.mpf("0.3"), mp.mpf("0.7")]:
    for m in [1, 2, -3]:
        f_re = mp.quad(lambda y: Phi(y, 1, beta) * mp.cos(2 * mp.pi * m * y), [0, mp.mpf(1) / 2, 1])
        f_im = mp.quad(lambda y: -Phi(y, 1, beta) * mp.sin(2 * mp.pi * m * y), [0, mp.mpf(1) / 2, 1])
        formula = -2 * mp.sign(m) * mp.gamma(1 - beta) * mp.cos(mp.pi * beta / 2) * (2 * mp.pi * abs(m)) ** (beta - 1)
        print(f"beta={float(beta)} m={m}: hat Phi_1 = {mp.nstr(f_re,6)} + i*{mp.nstr(f_im,15)}; formula i*{mp.nstr(formula,15)}")

# ---------------------------------------------------------------------------------------------------
section("(7) Lemma 8.2 (free field) and the singular-integral identity used from Dyda")
for beta in [mp.mpf("0.2"), mp.mpf("0.5"), mp.mpf("0.9")]:
    Cb = mp.pi * beta / mp.sin(mp.pi * beta / 2)
    errs = []
    for x0 in [mp.mpf("-0.6"), mp.mpf("0.3"), mp.mpf("0.85")]:
        F = mp.quad(lambda v: (x0 - v) ** (-beta) * (1 - v * v) ** (beta / 2), [-1, x0]) - mp.quad(
            lambda v: (v - x0) ** (-beta) * (1 - v * v) ** (beta / 2), [x0, 1])
        errs.append(abs(F - Cb * x0))
    y0 = mp.mpf("0.4")
    rho = lambda v: (1 - v * v) ** (beta / 2) if abs(v) < 1 else mp.mpf(0)
    # int (rho(v)-rho(y))|y-v|^{-1-beta} dv, symmetric second difference near y
    near = mp.quad(lambda u: (rho(y0 + u) + rho(y0 - u) - 2 * rho(y0)) * u ** (-1 - beta), [0, 1 - y0, 1 + y0])
    far = -2 * rho(y0) * (1 + y0) ** (-beta) / beta  # u > 1+y0: both rho vanish
    print(f"beta={float(beta)}: max|F-C_beta x|={mp.nstr(max(errs),3)}; singular integral at y=0.4: "
          f"{mp.nstr(near+far,12)} vs B(-b/2,1+b/2)={mp.nstr(mp.beta(-beta/2,1+beta/2),12)} vs -pi/sin={mp.nstr(-mp.pi/mp.sin(mp.pi*beta/2),12)}")
