"""
Curated by Paata Ivanisvili

Sanity checks for blind_reconstruction_A.md (evidence only, the proof does not use them).

Part 1: closed formulas for the 2x2 model and for the two quotients (real and complex arguments).
Part 2: residual of (A e)' = -(I - P(t)) e for the explicit e and P, with all tensor factors
        written out as full matrices (small tensor powers), high precision differentiation.
"""
import itertools
import mpmath as mp

mp.mp.dps = 60


# ---------------------------------------------------------------- 2x2 model
def y(s):
    return mp.matrix([mp.cos(s), mp.sin(s) / 2])


def nrm(v):
    return mp.sqrt(sum(abs(c) ** 2 for c in v))


def Kmat(eps):
    return mp.matrix([[0, -2 * eps], [eps / 2, 0]])


def part1():
    eps = mp.mpf("0.07")
    K = Kmat(eps)
    assert mp.norm(K * K + eps ** 2 * mp.eye(2)) < 1e-50
    worst = mp.mpf(0)
    for s in [mp.mpf("0.3"), mp.mpc("-0.7", "0.2"), mp.mpc("0.9", "-0.4")]:
        # y' = K y / eps
        d = mp.matrix([mp.diff(lambda t: y(t)[i], s) for i in range(2)])
        worst = max(worst, mp.norm(d - K * y(s) / eps))
        a, b = mp.re(s), mp.im(s)
        worst = max(worst, abs(nrm(y(s)) ** 2 - (5 * mp.cosh(2 * b) + 3 * mp.cos(2 * a)) / 8))
    print("part 1: y' = K y/eps and |y|^2 formula, worst error", mp.nstr(worst, 3))

    worst = mp.mpf(0)
    for sgn in (1, -1):
        y0 = y(sgn * mp.pi / 4)
        q = y0 / nrm(y0)
        for xi in [mp.mpf("0.1"), mp.mpc("-0.03", "0.05"), mp.mpc("0.2", "0.1")]:
            Y = y(sgn * mp.pi / 4 + xi)
            r1 = (q[0] * Y[0] + q[1] * Y[1]) / nrm(y0)
            f1 = mp.cos(xi) - sgn * mp.mpf(3) / 5 * mp.sin(xi)
            r2 = (nrm(Y) / nrm(y0)) ** 2
            f2 = mp.cosh(2 * mp.im(xi)) - sgn * mp.mpf(3) / 5 * mp.sin(2 * mp.re(xi))
            worst = max(worst, abs(r1 - f1), abs(r2 - f2))
    print("part 1: quotient formulas at +-pi/4, worst error", mp.nstr(worst, 3))


# ---------------------------------------------------------------- full tensor model
def kron_vec(v, n):
    out = [mp.mpf(1)]
    for _ in range(n):
        out = [a * b for a in out for b in v]
    return mp.matrix(out)


def sum_K(eps, n):
    """sum_i K^(i) on (R^2)^{tensor n} as a full matrix"""
    K = Kmat(eps)
    dim = 2 ** n
    M = mp.zeros(dim)
    idx = list(itertools.product((0, 1), repeat=n))
    pos = {t: i for i, t in enumerate(idx)}
    for t in idx:
        for i in range(n):
            for a in (0, 1):
                if K[a, t[i]] != 0:
                    tt = t[:i] + (a,) + t[i + 1:]
                    M[pos[tt], pos[t]] += K[a, t[i]]
    return M


def h(x):
    """smooth step, 0 for x<=0, 1 for x>=1"""
    if x <= 0:
        return mp.mpf(0)
    if x >= 1:
        return mp.mpf(1)
    f = mp.exp(-1 / x)
    g = mp.exp(-1 / (1 - x))
    return f / (f + g)


def part2():
    eps = mp.mpf("0.1")
    theta = 3 * eps / 5
    ns = [2, 3, 4]
    c = mp.mpf("0.1")           # larger windows than in the text; only the identity is tested
    N0 = mp.mpf(3)
    N = [N0 * (1 + theta) ** k for k in range(3)]
    tau = [mp.pi * ns[k] / (2 * eps * N[k]) for k in range(3)]
    alpha = [mp.pi / (2 * tau[k]) for k in range(3)]
    t = [mp.mpf(0)]
    for k in range(3):
        t.append(t[-1] + tau[k])
    w = [c * min(tau[k], tau[k + 1]) for k in range(2)]

    def u(k, s):
        return mp.exp(-N[k] * (s - t[k])) * kron_vec(y(-mp.pi / 4 + alpha[k] * (s - t[k])), ns[k])

    cs = [mp.mpf(1)]
    for k in range(2):
        cs.append(cs[k] * nrm(u(k, t[k + 1])) / nrm(u(k + 1, t[k + 1])))

    def chi(k, s):
        val = mp.mpf(1)
        if k >= 1:
            val *= h((s - t[k] + 2 * w[k - 1]) / w[k - 1])
        if k <= 1:
            val *= 1 - h((s - t[k + 1] - w[k]) / w[k])
        return val

    P0 = [sum_K(eps, n) / n for n in ns]
    for k in range(3):
        sv = mp.svd_r(P0[k], compute_uv=False)
        print("part 2: block", k, " norm of P_0 block =", mp.nstr(max(sv), 8), " (bound 2 eps =", mp.nstr(2 * eps, 4), ")")

    qp = y(mp.pi / 4) / nrm(y(mp.pi / 4))
    qm = y(-mp.pi / 4) / nrm(y(-mp.pi / 4))

    def Q_apply(s, e):
        """Q(s) e with Q defined by its formula (rank one on the windows, else 0)"""
        out = [mp.zeros(2 ** n, 1) for n in ns]
        for k in range(2):
            if t[k + 1] - 2 * w[k] < s < t[k + 1] - w[k]:
                p = kron_vec(qp, ns[k])
                B = u(k + 1, s) * (cs[k + 1] / (cs[k] * (p.T * u(k, s))[0]))
                dchi = mp.diff(lambda r: chi(k + 1, r), s)
                out[k + 1] = B * (dchi / N[k] * (p.T * e[k])[0])
            if t[k + 1] + w[k] < s < t[k + 1] + 2 * w[k]:
                p = kron_vec(qm, ns[k + 1])
                B = u(k, s) * (cs[k] / (cs[k + 1] * (p.T * u(k + 1, s))[0]))
                dchi = mp.diff(lambda r: chi(k, r), s)
                out[k] = B * (dchi / N[k + 1] * (p.T * e[k + 1])[0])
        return out

    def e_of(s):
        return [u(k, s) * (chi(k, s) * cs[k] * N[k]) for k in range(3)]

    worst = mp.mpf(0)
    for k in range(2):
        for x in (-1.93, -1.5, -1.2, -0.5, 0.4, 1.1, 1.5, 1.9, 2.5):
            s = t[k + 1] + mp.mpf(x) * w[k]
            e = e_of(s)
            Qe = Q_apply(s, e)
            size = mp.sqrt(sum(nrm(b) ** 2 for b in e))
            for j in range(3):
                lhs = mp.matrix([mp.diff(lambda r: (u(j, r) * (chi(j, r) * cs[j]))[i], s) for i in range(2 ** ns[j])])
                rhs = -e[j] + P0[j] * e[j] + Qe[j]
                worst = max(worst, nrm(lhs - rhs) / size)
    print("part 2: worst relative residual of (A e)' = -(I - P) e :", mp.nstr(worst, 3))


if __name__ == "__main__":
    part1()
    part2()
