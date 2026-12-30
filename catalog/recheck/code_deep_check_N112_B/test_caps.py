# Curated by Paata Ivanisvili
"""Numerical test (Monte Carlo) of the own inequalities of caps.py and avgtail.py on l_p balls of R^n (balanced position, S=Id by symmetry).
These steps do not use the section equation, if z is replaced by zz=c/h_K with <zz>=1.  Tested, "actual value <= bound":
 (1) sigma(t>=r) against Caps.sigma;  (2) mu(t>=r)/a and E_mu (1-1/f)^2/(1+eta/f)/a against Caps.radial;
 (3) E phi(t)(t-1)^2, E t(t^2-1)^2 against RadLP;  (4) |T_4| against the bound with the fourth cumulant;
 (5) mean and standard deviation over xi of the fourth moment M(xi) of the tilted law against m_stats;  (6) E E B_k(X.xi/sqrt n) against avg_tails."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
from hi_ind import *
import caps, avgtail as AT
from math import lgamma, log, exp, pi, sqrt
rng = np.random.default_rng(11)


def cone_sample(p, n, N):
    if p == np.inf:
        Y = rng.uniform(-1, 1, (N, n)); return Y / np.abs(Y).max(1)[:, None]
    Y = rng.gamma(1 / p, 1, (N, n)) ** (1 / p) * rng.choice([-1, 1], (N, n))
    return Y / (np.abs(Y) ** p).sum(1)[:, None] ** (1 / p)


def logvol(p, n):
    if p == np.inf:
        return n * log(2)
    return n * log(2) + n * lgamma(1 + 1 / p) - lgamma(1 + n / p)


def run(p, n, N=16000):
    Y = cone_sample(p, n, N); R2 = (Y ** 2).sum(1); s = 1 / sqrt(R2.mean())             # scale: E_nu t^2=1
    t = np.sqrt(R2) * s; th = Y / np.sqrt(R2)[:, None]
    lA = logvol(p, n) + n * log(s) - (n / 2 * log(pi) - lgamma(1 + n / 2)); a = -lA
    w = 1 / t; b = w.mean(); w = w / w.sum()                                            # nu=b t mu : weights of mu
    lI = lA + log(b); lf = (n - 1) * np.log(t) - lI; f = np.exp(lf)
    X = th * sqrt(n)
    U = rng.standard_normal((N, n)); U /= np.sqrt((U ** 2).sum(1))[:, None]
    q = 1 if p == np.inf else np.inf if p == 1 else p / (p - 1)
    h = s * (np.abs(U).max(1) if q == np.inf else (np.abs(U) ** q).sum(1) ** (1 / q))
    c = 1 / (1 / h).mean(); z = c / h; V = z.var(); pK = n / 2 * log((h ** 2).mean()) - lA
    r = a / n; C = caps.Caps(n); L = Q(Fraction(exp(-r - 1e-9)))
    out = ["p=%s n=%d a=%.3f p/a=%.3f V0=%.4f" % (p, n, a, pK / a, V * n * n / a)]
    # (1)
    sig = C.sigma(c * (1 + 1e-3), V * 1.02)
    act = np.array([np.sum(w[t >= x] / f[t >= x]) for x in C.r])
    k = act > 0
    print("   ", out[0], "| sigma ratio %.2e" % (act[k] / sig[k]).max(), flush=True); assert np.all(act[k] <= sig[k]), (p, n); out.append("sigma: max actual/bound %.2e" % (act[k] / sig[k]).max())
    # (2)
    rad = C.radial(None, Fraction(r - 1e-6), Fraction(r), Fraction(1), L, Q(Fraction(V * 1.02 * n * n / a)), Q(Fraction(pK / a + 1e-3)))
    act = np.array([w[t >= x].sum() / a for x in C.r]); k = act > 3e-4
    assert np.all(act[k] <= rad["Ma"][k] * 1.02); g = (act[k] / rad["Ma"][k]).max()
    m = 0
    for eta, J in rad["J"]:
        v = float(np.sum(w * (1 - 1 / f) ** 2 / (1 + float(eta.mid()) / f))) / a; m = max(m, v / up(J))
    assert m <= 1.02; out.append("mu-tail %.2f, J %.2f" % (g, m))
    # (3),(4)
    vq = float(((t ** 2 * n * (n + 4) ** 0 / n) ** 2).mean())
    E4 = (t ** 4).mean() * n * (n + 2) ** 0 / n                                             # E_nu t^4
    VQ = (n + 2) ** 2 / (n * (n + 4)) * E4 - 1                                            # Var Q for the uniform law on sqrt(n+2) K
    Vt = float(np.sum(w * t * (t * t - 1) ** 2)); ds = float(np.sum(w * ((t + 2) / 2 + 3 / (4 * t + 2)) * (t - 1) ** 2))
    RL = caps.RadLP(n, L, Q(Fraction(Vt * 1.05 + 1e-9)), Q(Fraction(ds * 1.05 + 1e-9)), C.r, rad["M"])
    m4 = float(np.sum(w * (X ** 4).mean(1)))                                               # E X_i^4; T_4 has the components of kappa=m4-3n/(n+2) on the diagonal
    k4 = m4 - 3 * n / (n + 2); T4 = sqrt(n * k4 ** 2 * (n - 1) / (n + 4)) if True else 0    # |STF|^2 of sum e_i^4: n(n-1)/(n+4)
    A2 = 9.0; A4 = 2520.0 * 3
    best = 9e9
    for (w2, q2, U0, J4) in caps.t4_data(RL, L):
        Br = n * (n + 1) / ((n + 2) * (n + 3)) * (up(w2) ** 2 * sqrt(28.223 * n) + 3 * A2 * up(q2)) / lo(U0)
        for eta, J in J4:
            best = min(best, Br + sqrt(up(J) * (A4 + up(eta) * 24)))
    assert T4 <= best; out.append("|T4| %.2f <= %.2f" % (T4, best))
    # (5) tilted law of Y=uniform on sqrt(n+2)K
    W = rng.uniform(0, 1, N) ** (1 / n); Yu = th * (t * W * sqrt(n + 2))[:, None]; Q2 = (Yu ** 2).sum(1) / n; om = np.exp(1.5 * (1 - Q2)); om /= om.sum()
    # directions xi ~ mu from an INDEPENDENT sample (a direction taken from the same sample counts itself: bias n^2/N)
    Z2 = cone_sample(p, n, 4000); r2 = np.sqrt((Z2 ** 2).sum(1)); w2_ = 1 / r2; w2_ /= w2_.sum(); M = []
    for i in rng.choice(4000, 80, p=w2_):
        y = Yu @ (Z2[i] / r2[i]); M.append(np.sum(om * y ** 4) / np.sum(om * y ** 2) ** 2)
    M = np.array(M); rt = AT.rho_table(n, RL); mean, sd, inf = AT.m_stats(n, RL, rt, A2, A4, max(T4, 1.0))
    out.append("M(xi): mean %.3f<=%.3f, sd %.3f<=%.3f" % (M.mean(), mean, M.std(), sd)); print("   ", "; ".join(out), flush=True)
    assert M.mean() <= mean and M.std() <= sd
    # (6)
    t_ = AT.avg_tails(n, L, Q(Fraction(max(VQ, 1e-6) * 1.05)), Q("2.27"), mean, sd)
    i1, i2 = rng.choice(N, 1500, p=w), rng.choice(N, 1500, p=w)
    G = np.abs(th[i1] @ th[i2].T); G = G[G < .999]
    for k, v in t_.items():
        wp = k * k * comb(k, k // 2) / 2 ** k
        val = float(np.mean((n - 4) * (n - 6) * wp * G ** k * (1 - .75 * G * G) / (1 - G * G) ** 2.5))
        out.append("S_%d %.3f<=%.3f" % (k, val, v[0])); print("   ", out[-1], flush=True); assert val <= v[0]
    print("; ".join(out), flush=True)


if __name__ == "__main__":
    for p, n in ((2.3, 100), (1, 95), (1.3, 110), (4, 95), (np.inf, 95)):
        run(p, n)
    print("all inequalities hold on the test bodies")
