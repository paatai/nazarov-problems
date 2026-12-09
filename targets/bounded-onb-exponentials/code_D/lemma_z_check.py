"""Constructor D: numerical sanity check of the scaling (6.4) in Lemma Z (section 6.4).  Floating point (mpmath).

For integers k >= n: sigma_k(Lam) = k/Lam - J_{k+2}(Lam)/J_{k+1}(Lam), tau(k) = Lam sigma_k,
Ycal_j(k) = Lam^j Y_j(sigma_k, d sigma_k, ..., d^{j-1} sigma_k) (complete Bell polynomials, d = d/dLam),
zeta_j(k) = Ycal_j(k) - tau(k)^j.  Lemma Z predicts, uniformly in n and 0 < Lam <= theta (n+1):
  (a) |zeta_j(n)| <= C n^{j-1};
  (b) the m-th divided difference of zeta_j o nu over the nodes x_s = tau(n+s), s = 0..m, is O(n^{j-1-m}).
Printed: zeta_j(n)/(n+1)^{j-1} and DD_m[zeta_j] * (n+1)^{m+1-j} for j = 2..5, m = j..5 (columns), at
Lam = frac * 0.7254 (n+1)."""
import os
import mpmath as mp

mp.mp.dps = 60
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lemma_z_check.txt"), "w")


def say(s):
    print(s, flush=True)
    out.write(s + "\n")


def jets(k, Lam, J):
    """[d^i sigma_k / dLam^i for i < J] at Lam."""
    f = lambda L: k / L - mp.besselj(k + 2, L) / mp.besselj(k + 1, L)
    return [mp.diff(f, Lam, i) for i in range(J)]


def bell(x, J):
    """complete Bell polynomials Y_0..Y_J at (x_1, x_2, ...) = (x[0], x[1], ...)."""
    Y = [mp.mpf(1)]
    for j in range(J):
        Y.append(mp.fsum(mp.binomial(j, i) * x[i] * Y[j - i] for i in range(j + 1)))
    return Y


def divdiff(xs, ys):
    c = list(ys)
    for lvl in range(1, len(xs)):
        c = [(c[i + 1] - c[i]) / (xs[i + lvl] - xs[i]) for i in range(len(c) - 1)]
    return c[0]


JMAX, MMAX = 5, 5
say("# columns: n, frac, then for j=2..5: z_j = zeta_j(n)/(n+1)^(j-1); then DD_m[zeta_j]*(n+1)^(m+1-j) for (j,m)")
for frac in (mp.mpf(1), mp.mpf("0.4")):
    for n in ((20, 40, 80, 160, 320, 640, 1280, 2560, 5120) if frac == 1 else (20, 40, 80, 160, 320)):
        Lam = frac * mp.mpf("0.7254") * (n + 1)
        xs, zs = [], []
        for s in range(MMAX + 1):
            k = n + s
            d = jets(k, Lam, JMAX)
            Y = bell(d, JMAX)
            tau = Lam * d[0]
            xs.append(tau)
            zs.append([Lam ** j * Y[j] - tau ** j for j in range(JMAX + 1)])
        z = [zs[0][j] / (n + 1) ** (j - 1) for j in range(2, JMAX + 1)]
        dd = []
        for j in range(2, JMAX + 1):
            for m in range(j, MMAX + 1):
                v = divdiff(xs[:m + 1], [zs[s][j] for s in range(m + 1)])
                dd.append(f"({j},{m}):{mp.nstr(v * (n + 1) ** (m + 1 - j), 4)}")
        say(f"n={n:4d} frac={mp.nstr(frac, 2)}  z_j: " + " ".join(mp.nstr(t, 4) for t in z) + "   DD: " + " ".join(dd))
out.close()
