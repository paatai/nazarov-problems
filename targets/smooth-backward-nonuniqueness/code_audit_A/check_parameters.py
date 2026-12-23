# Curated by Paata Ivanisvili
"""Hostile audit A, check 4: elementary inequalities of constructor_A.md on wide parameter ranges.

(a) (3.1), (3.2), ordering of the switching windows, for c in (0,1/8], alpha in (0,1), all k up to mu_k = 1e9;
(b) Lemma E(a) (both inequalities for D_k') at the end points of [sigma_k - theta_k, sigma_k + theta_k] (D_k' is affine),
    the bound for D_k'', and the exponent in Lemma E(b);
(c) Lemma C: |Q_i(s)| <= (|s|/L + sqrt(i/L))^i for complex s, i <= d (exact recursion, 200 bits);
(d) the amplitude bound a_k l_k <= lambda_{k-2} on supp chi_k (logarithms);
(e) the cut-off Theta(u) = beta(|u|^2) u: Lambda = sup |D Theta| and the growth of its derivatives.
"""
import math, random
import numpy as np
from flint import arb, acb, arb_series, ctx, fmpq
from block_model import Model

random.seed(1)


def params(c, al, kmax_mu=1e9):
    q = 1 + c / 8
    K = int(math.log(kmax_mu) / math.log(q)) + 3
    k = np.arange(0, K)
    mu = np.exp(k * math.log(q))
    d = np.ceil(mu ** al - 1e-12)
    T = 64 * d / (c * mu)
    th = np.minimum(T[:-1], T[1:]) / 8
    return q, k, mu, d, T, th


def part_ab():
    worst = {}
    for c in [0.125, 0.1, 0.05, 0.01, 0.002]:
        for al in [0.02, 0.1, 0.3, 0.5, 2 / 3, 0.8, 0.9, 0.99]:
            q, k, mu, d, T, th = params(c, al)
            N = mu ** (1 - al)
            n = len(th)
            i = np.arange(1, n - 1)
            tol = 1 + 1e-9
            assert np.all(8 / T[i] <= N[i] * tol) and np.all(8 / T[i + 1] <= N[i] * tol)
            assert np.all(1 / th[i - 1] <= N[i] * tol) and np.all(1 / th[i] <= N[i] * tol)
            assert np.all(th * 8 * q >= T[:-1] / tol)
            assert np.all(c * mu[:-1] * th >= 8 * d[:-1] / q / tol)
            assert np.all(mu[:-1] * th >= 4)
            # (3.2) and disjointness, in units relative to tau_k: sigma_{k-1} = -3T/8, sigma_k = 3T/8
            assert np.all(3 / 8 * T[i] + th[i] <= T[i] / 2 * tol) and np.all(3 / 8 * T[i] + th[i - 1] <= T[i] / 2 * tol)
            assert np.all(th[i - 1] + th[i] <= T[i] / 4 * tol)
            # Lemma E(a): D' = mu_k(1+c x) - mu_{k+1}(1 + c y), affine in t; evaluate at both ends
            for sg in (-1, 1):
                x = 3 / 8 + sg * th / T[:-1]
                y = -3 / 8 + sg * th / T[1:]
                Dp = mu[:-1] * (1 + c * x) - mu[1:] * (1 + c * y)
                r = Dp / (c * mu[:-1])
                worst["min D'/(c mu)"] = min(worst.get("min D'/(c mu)", 9), r.min())
                worst["max D'/(c mu)"] = max(worst.get("max D'/(c mu)", 0), r.max())
                assert np.all(r >= 3 / 8 - 1e-9) and np.all(r <= 1 + 1e-9)
            D2 = c * mu[:-1] / T[:-1] - c * mu[1:] / T[1:]
            assert np.all(np.abs(D2) <= 2 * c * mu[:-1] / T[:-1] * tol)
            assert np.all(c * mu[:-1] * th / 16 >= d[:-1] / 3)
            # sum of T_k
            tail = T.sum()
            assert tail <= 128 / c * (1 / (1 - q ** (-(1 - al)))) * tol
    print("(a),(b): all inequalities hold;", {a: round(float(b), 4) for a, b in worst.items()})


def part_c():
    ctx.prec = 200
    worst = 0.0
    for d in [1, 2, 3, 5, 8, 13, 25, 60, 150]:
        L = 64 * d
        for _ in range(40):
            r = random.choice([0, 0.01, 0.1, 0.5, 0.625, 1, 3]) * L * random.random()
            ph = random.random() * 2 * math.pi
            s = acb(r * math.cos(ph), r * math.sin(ph))
            Q = [acb(1), -s / L]
            for i in range(1, d):
                Q.append(-(s * Q[i] + i * Q[i - 1]) / L)
            for i in range(1, d + 1):
                b = (abs(s) / L + (arb(i) / L).sqrt()) ** i
                ratio = abs(Q[i]) / b
                assert ratio <= 1 or ratio.overlaps(arb(1)), (d, i)
                worst = max(worst, float(ratio.upper()) ** (1.0 / i))
    print("(c): Lemma C holds at all sampled points; max (|Q_i|/bound)^(1/i) = %.4f" % worst)


def part_d():
    for (s, dm) in [(fmpq(2), 1), (fmpq(2), 12), (fmpq(3), 5), (fmpq(6, 5), 3)]:
        M = Model(gamma=fmpq(1, 4), s=s, dmin=dm, nblocks=7, order=1, prec=300)
        B = M.B
        lam = {M.k0 - 1: arb(0)}
        for k in M.ks:
            lam[k] = B[k].loga + M.logell(k, B[k].sigma)
        for k in M.ks[1:]:
            assert lam[k] <= lam[k - 1] - B[k].d
            lo = B[k - 1].sigma - B[k - 1].theta / 2
            v = B[k].loga + M.logell(k, lo)        # a_k l_k is decreasing on J_k, so the sup is at the left end
            assert v <= lam[k - 2] if k - 2 >= M.k0 - 1 else True
            if k >= M.k0 + 3:
                assert v <= -B[k - 2].d
    print("(d): amplitude bound (3.4) holds in all test cases")


def part_e():
    M = Model(gamma=fmpq(1, 4), s=fmpq(2), dmin=5, nblocks=2, order=30, prec=300)
    # D Theta(u) w = beta(|u|^2) w + 2 beta'(|u|^2) <u,w> u:  norm = max(|beta|, |beta + 2 rho^2 beta'|), rho = |u|
    lam = 0.0
    for i in range(1, 400):
        rho2 = 1 + 3 * i / 400.0
        S = arb_series([(4 - arb(rho2)) / 3, -arb(1) / 3])
        H = M.h(S)
        b, bp = float(H[0]), float(H[1])
        lam = max(lam, abs(b), abs(b + 2 * rho2 * bp))
    print("(e): Lambda = sup |D Theta| ~ %.4f for h of order s'=3/2" % lam)
    g = [float('-inf')] * 31
    for _ in range(120):
        rho = 1 + random.random() * 0.999
        cs = random.choice([-1, 1, 0, random.uniform(-1, 1)])
        # u = rho e1, w = cs e1 + sn e2
        sn = math.sqrt(1 - cs * cs)
        tau = arb_series([0, 1])
        n2 = rho * rho + 2 * rho * arb(cs) * tau + tau * tau
        S = (4 - n2) / 3
        H = M.h(S)
        X, Y = H * (rho + arb(cs) * tau), H * (arb(sn) * tau)
        for m in range(31):
            nn = float(((X[m] * X[m] + Y[m] * Y[m]).abs_upper()).sqrt())
            if nn > 0:
                g[m] = max(g[m], (math.log(nn) - math.lgamma(m + 1) * (float(M.s) - 1)) / (m + 1))
    print("     (sup |D^m Theta[w,..,w]| / (m!)^s)^(1/(m+1)), m=0..30:", " ".join("%.2f" % math.exp(x) for x in g))


if __name__ == "__main__":
    part_ab()
    part_c()
    part_d()
    part_e()
