"""
Curated by Paata Ivanisvili

Sanity checks for Section 9 of blind_reconstruction_A.md (2x2 blocks; evidence only).

Part 1: residual of (A e)' = -(I - P(t)) e for three consecutive blocks, high precision.
Part 2: Lemma 4: D_k >= (1/8) mu_k tau_k^{1/2} and Re(+-E_k) <= -g_k on the complex discs.
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 50
K0 = 40


def h(x):
    if x <= 0:
        return mp.mpf(0)
    if x >= 1:
        return mp.mpf(1)
    f = mp.exp(-1 / x)
    g = mp.exp(-1 / (1 - x))
    return f / (f + g)


def part1():
    eps = mp.mpf(1) / 16
    nb = 4
    tau = [mp.mpf(k + K0) ** (-mp.mpf(4) / 3) for k in range(nb)]
    N = [mp.mpf(10) ** 5]
    for k in range(nb - 1):
        N.append(N[k] * (1 + eps / 5 * mp.sqrt(tau[k])))
    mu = [eps * x for x in N]
    t = [mp.mpf(0)]
    for k in range(nb):
        t.append(t[-1] + tau[k])
    w = [x / 80 for x in tau]
    dl = [t[k] + 2 * tau[k] for k in range(nb)]

    psi = lambda k, s: mp.sqrt(dl[k] - s)
    G = lambda k, s: -N[k] * (s - t[k]) - mu[k] * mp.mpf(2) / 3 * (dl[k] - s) ** (mp.mpf(3) / 2)

    lc = [mp.mpf(0)]                      # log c_k
    for k in range(nb - 1):
        lc.append(lc[k] + G(k, t[k + 1]) - G(k + 1, t[k + 1]))

    def chi(k, s):
        v = mp.mpf(1)
        if k >= 1:
            v *= h((s - t[k] + 2 * w[k - 1]) / w[k - 1])
        v *= 1 - h((s - t[k + 1] - w[k]) / w[k])
        return v

    worst = mp.mpf(0)
    maxQ = mp.mpf(0)
    for k in range(nb - 1):
        for x in (-1.9, -1.5, -1.1, -0.3, 0.6, 1.2, 1.5, 1.8, 2.7):
            s = t[k + 1] + mp.mpf(x) * w[k]
            ref = lc[k] + G(k, s)          # common factor removed to avoid tiny numbers
            comp = lambda j, r, i: chi(j, r) * mp.exp(lc[j] + G(j, r) - ref) * (1 if i == 0 else psi(j, r))
            blocks = (k, k + 1)
            v = {j: [comp(j, s, 0), comp(j, s, 1)] for j in blocks}
            e = {j: [N[j] * z for z in v[j]] for j in blocks}
            size = mp.sqrt(sum(abs(z) ** 2 for j in blocks for z in e[j]))
            # P_0 + Q_1 on the two blocks
            Pe = {}
            for j in blocks:
                m = dl[j] - s - 1 / (2 * mu[j] * psi(j, s))
                Pe[j] = [eps * e[j][1], eps * m * e[j][0]]
            # Q_2
            if -2 < x < -1:
                da = mp.diff(lambda r: chi(k + 1, r), s)
                fac = mp.exp(lc[k + 1] + G(k + 1, s) - lc[k] - G(k, s))
                Q = [da / N[k] * fac, da / N[k] * fac * psi(k + 1, s)]
                maxQ = max(maxQ, abs(Q[0]))
                for i in (0, 1):
                    Pe[k + 1][i] += Q[i] * e[k][0]
            if 1 < x < 2:
                db = mp.diff(lambda r: chi(k, r), s)
                fac = mp.exp(lc[k] + G(k, s) - lc[k + 1] - G(k + 1, s))
                Q = [db / N[k + 1] * fac, db / N[k + 1] * fac * psi(k, s)]
                maxQ = max(maxQ, abs(Q[0]))
                for i in (0, 1):
                    Pe[k][i] += Q[i] * e[k + 1][0]
            for j in blocks:
                for i in (0, 1):
                    dv = mp.diff(lambda r: comp(j, r, i), s)
                    worst = max(worst, abs(dv + e[j][i] - Pe[j][i]) / size)
    print("part 1: worst relative residual", mp.nstr(worst, 3), "  largest |Q_2| entry seen", mp.nstr(maxQ, 3))


def part2():
    for eps in (1 / 16, 0.01):
        kmax = 200000
        k = np.arange(kmax + 2)
        tau = (k + K0) ** (-4 / 3)
        logN = np.concatenate([[0.0], np.cumsum(np.log1p(eps / 5 * np.sqrt(tau[:-1])))])
        r = np.exp(logN[1:] - logN[:-1])                     # N_{k+1}/N_k
        # everything divided by mu_k
        D = -(r - 1) / eps + r[: kmax + 1] * np.sqrt(2 * tau[1:]) - np.sqrt(tau[:-1])
        print(f"part 2: eps={eps}: t_* ~ {tau.sum():.3f}+tail, min tau_(k+1)/tau_k={np.min(tau[1:]/tau[:-1]):.4f},"
              f" min D_k/(mu_k sqrt(tau_k)) = {np.min(D/np.sqrt(tau[:-1])):.4f} (claimed >= 0.125)")
        worst = -np.inf
        phi = np.linspace(0, 2 * np.pi, 33)
        for j in list(range(0, 50)) + [100, 1000, 10000, 100000]:
            tj, tn, w = tau[j], tau[j + 1], tau[j] / 80
            x = np.linspace(-2 * w, -w, 33)
            for rho in (0, 0.25, 0.5):
                z = (x[:, None] + rho * w * np.exp(1j * phi)[None, :]).ravel()
                for sgn, zz in ((1, z), (-1, -z)):
                    f1 = -2 / 3 * ((2 * tn - zz) ** 1.5 - (2 * tn) ** 1.5)
                    f0 = -2 / 3 * ((tj - zz) ** 1.5 - tj ** 1.5)
                    E = -(r[j] - 1) / eps * zz + r[j] * f1 - f0
                    worst = max(worst, np.max((sgn * E).real / (np.sqrt(tj) * w / 30)))
        print(f"        max of Re(+-E_k)/g_k over the discs = {worst:.3f} (must be <= -1)")


if __name__ == "__main__":
    part1()
    part2()
