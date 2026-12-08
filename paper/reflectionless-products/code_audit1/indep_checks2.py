"""Independent numerical checks for paper audit 1, part 2 (evidence only)."""
import mpmath as mp

mp.mp.dps = 30


def k(t, beta):
    if t == 0:
        return mp.mpf(0)
    return mp.sign(t) * abs(t) ** (-beta)


def Phi(y, P, beta):
    y0 = mp.fmod(y, P)
    if y0 < 0:
        y0 += P
    if y0 == 0:
        return mp.mpf(0)
    return P ** (-beta) * (mp.zeta(beta, y0 / P) - mp.zeta(beta, 1 - y0 / P))


# 3'. Theorem C by direct symmetric lattice sums, Euler-Maclaurin summation (no Hurwitz zeta in the sums)
print("3'. Theorem C, field differences by direct sums (Euler-Maclaurin)")
for beta, delta in [('0.4', '0.3'), ('0.7', '-0.2'), ('0.2', '0.45')]:
    beta = mp.mpf(beta); delta = mp.mpf(delta)
    A1 = Phi(1 + delta, 3, beta); A2 = Phi(2 + 2 * delta, 3, beta)
    a, b = -A2, A1
    q = [mp.mpf(0), 1 + delta, 2 - delta]

    def diff(p, r, c):
        tot = mp.mpf(0)
        for sig in range(3):
            f = lambda m, sig=sig: c[sig] * (k(p - q[sig] - 3 * m, beta) - k(r - q[sig] - 3 * m, beta))
            # central block exactly, tails with Euler-Maclaurin (summand smooth for |m| >= 3)
            tot += mp.fsum(f(m) for m in range(-2, 3))
            tot += mp.nsum(f, [3, mp.inf], method='e')
            tot += mp.nsum(lambda m: f(-m), [3, mp.inf], method='e')
        return tot
    c = [a, b, b]
    d1 = diff(q[1], q[0], c); d2 = diff(q[2], q[0], c)
    c2 = [1.3 * a, b, b]
    print("   beta=%s delta=%s: W(q1)-W(q0)=%.1e W(q2)-W(q0)=%.1e ; control a*1.3: %s" % (
        beta, delta, abs(d1), abs(d2), mp.nstr(diff(q[1], q[0], c2), 5)))

# 4'. Lemma 4.2 for beta = 0.05 with the substitution u = v^{1/beta}
print("4'. Lemma 4.2, beta=0.05 with u = v^(1/beta)")
beta = mp.mpf('0.05')
worst = 0
for th in [mp.mpf(i) / 10 * mp.pi for i in range(1, 10)]:
    S1 = mp.im(mp.polylog(beta, mp.exp(1j * th)))
    g = lambda v: mp.exp(-v ** (1 / beta)) / (1 - 2 * mp.exp(-v ** (1 / beta)) * mp.cos(th) + mp.exp(-2 * v ** (1 / beta)))
    S2 = mp.sin(th) / mp.gamma(beta) / beta * mp.quad(g, [0, mp.mpf('0.5'), mp.mpf('0.9'), 1, mp.mpf('1.1'), mp.inf])
    worst = max(worst, abs(S1 - S2))
print("   max |polylog - integral| = %.1e" % worst)

# 8. Lemma 8.2 and Remark 8.3: F_j(x) = int_{-1}^1 k(x-v)(1-v^2)^{beta/2} v^{2j} dv
print("8. Lemma 8.2 / Remark 8.3")


def Fj(x, beta, j):
    f = lambda v: k(x - v, beta) * (1 - v * v) ** (beta / 2) * v ** (2 * j)
    return mp.quad(f, [-1, x, 1])


for beta in [mp.mpf('0.3'), mp.mpf('0.8')]:
    Cb = mp.pi * beta / mp.sin(mp.pi * beta / 2)
    dev = max(abs(Fj(x, beta, 0) - Cb * x) for x in [mp.mpf('-0.7'), mp.mpf('0.1'), mp.mpf('0.55'), mp.mpf('0.93')])
    print("   beta=%s Lemma 8.2: max|F(x) - C_beta x| = %.1e" % (beta, dev))
    for j in [1, 2]:
        deg = 2 * j + 1
        xs = [mp.mpf(i) / (deg + 3) for i in range(1, deg + 3)]  # deg+2 points in (0,1)
        ys = [Fj(x, beta, j) for x in xs]
        # fit odd polynomial of degree deg through first (j+1) points, test on the rest
        npar = j + 1
        A = mp.matrix([[xs[i] ** (2 * r + 1) for r in range(npar)] for i in range(npar)])
        coef = mp.lu_solve(A, mp.matrix(ys[:npar]))
        res = max(abs(sum(coef[r] * x ** (2 * r + 1) for r in range(npar)) - y) for x, y in zip(xs[npar:], ys[npar:]))
        print("      j=%d odd poly deg %d: residual at extra points %.1e, leading coeff %s" % (j, deg, res, mp.nstr(coef[npar - 1], 7)))

# 9. Theorem D: Jacobian eigenvalues at the lattice and a Newton solve (beta=0.3, N=3, w=(1,1.1,0.95))
print("9. Theorem D")
beta = mp.mpf('0.3')
for N in [3, 4]:
    dPhi = lambda u: -beta * (mp.zeta(1 + beta, mp.mpf(u) / N) + mp.zeta(1 + beta, 1 - mp.mpf(u) / N)) * N ** (-1 - beta)
    lam = [sum(dPhi(u) * (1 - mp.cos(2 * mp.pi * j * u / N)) for u in range(1, N)) for j in range(N)]
    print("   N=%d eigenvalues lambda_j = %s" % (N, [mp.nstr(l, 6) for l in lam]))
N = 3
w = [mp.mpf(1), mp.mpf('1.1'), mp.mpf('0.95')]


def E(xv):
    return [sum(w[s] * Phi(r - s + xv[r] - xv[s], N, beta) for s in range(N)) for r in range(N)]


x = [mp.mpf(0), mp.mpf(0), mp.mpf(0)]
for it in range(30):
    Ev = E(x)
    G = [Ev[1] - Ev[0], Ev[2] - Ev[0]]
    if max(abs(g) for g in G) < mp.mpf('1e-25'):
        break
    h = mp.mpf('1e-12')
    Jm = mp.matrix(2, 2)
    for col, idx in enumerate([1, 2]):
        xp = list(x); xp[idx] += h
        Ep = E(xp)
        Gp = [Ep[1] - Ep[0], Ep[2] - Ep[0]]
        for row in range(2):
            Jm[row, col] = (Gp[row] - G[row]) / h
    dx = mp.lu_solve(Jm, mp.matrix([-G[0], -G[1]]))
    x[1] += dx[0]; x[2] += dx[1]
p = [0 + x[0], 1 + x[1], 2 + x[2], 3 + x[0]]
print("   N=3, w=(1,1.1,0.95): |G|=%.1e gaps=%s" % (max(abs(g) for g in G), [mp.nstr(p[i + 1] - p[i], 7) for i in range(3)]))
print("   common value of E at atoms (Remark 4.4(b) says 0):", [mp.nstr(v, 3) for v in E(x)])
