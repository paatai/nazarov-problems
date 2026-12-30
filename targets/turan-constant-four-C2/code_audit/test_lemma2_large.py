# Curated by Paata Ivanisvili
# Hostile audit of Lemma 2.2 for LARGE r=SX/m: exact mean of v over [x0,x0+X] through the Clausen/dilogarithm primitive, no sampling.
# log|F| = log|O'/O - iS|; F = -i sum 1/(1-zeta/beta_k) = -i R(zeta)/Q(zeta), Q = prod(1-zeta/beta_k), R = N Q - zeta Q' (degree <= N-1), zeros of R lie in |zeta|>=1.
# mean of log|1-e^{it}/b| over an interval = Re of -(1/i)[Li2(e^{it}/b)] differences / X.
import numpy as np, sys
from multiprocessing import Pool
from mpmath import mp, polylog, mpc
def li2(z):  # vectorised dilogarithm for |z|<=1 (series after the usual reductions)
    z = np.asarray(z, complex); out = np.zeros_like(z)
    far = abs(z - 1) < .5 ; w = np.where(far, 1 - z, z)
    def base(u):  # Li2(u) with Bernoulli series in x=-log(1-u), good for |x|<2pi/1.5
        x = -np.log(1 - u); s = x - x * x / 4; p = x.copy(); Bn = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330]
        f = 1.; k = 1
        for i, b in enumerate(Bn):
            n = 2 * (i + 1); f *= (n) * (n + 1); p = p * x * x; s = s + b * p / f
        return s
    a = base(w)
    with np.errstate(all='ignore'): refl = np.pi ** 2 / 6 - np.log(z) * np.log(1 - z) - a
    refl = np.where(abs(1 - z) < 1e-14, np.pi ** 2 / 6, refl)
    return np.where(far, refl, a)
def meanlog(b, x0, X):  # mean over [x0,x0+X] of log|1-e^{it}/b|, |b|>=1
    f = lambda t: (1j * li2(np.exp(1j * t) / b)).real   # d/dt of i*Li2(u), u=e^{it}/b: i * (-log(1-u)/u) * i u = log(1-u)
    return (f(x0 + X) - f(x0)) / X
def job(seed):
    rng = np.random.default_rng(seed); out = []; ctl = 0
    for _ in range(4):
        m = int(rng.integers(1, 7)); N = int(rng.integers(100, 420)); kind = int(rng.integers(0, 3))
        if kind == 0: ks = np.sort(rng.choice(np.arange(1, N), m - 1, replace=False)) if m > 1 else np.array([], int)
        elif kind == 1: k = int(rng.integers(0, m)); ks = np.unique(np.concatenate([np.arange(1, k + 1), N - np.arange(1, m - k)])).astype(int)
        else: ks = np.unique((N ** rng.random(max(m - 1, 0))).astype(int)); ks = ks[(ks > 0) & (ks < N)]
        ks = np.concatenate([[0], ks, [N]]).astype(int); mm = len(ks) - 1
        c = (rng.normal(size=mm + 1) + 1j * rng.normal(size=mm + 1)) * 10 ** (rng.uniform(-3, 3, mm + 1) * (rng.random() < .5))
        co = np.zeros(N + 1, complex); co[ks] = c; al = np.roots(co[::-1]); be = np.where(abs(al) >= 1, al, 1 / al.conj())
        # polynomial with zeros be, normalised value 1 at 0 (via values on the circle and FFT)
        L = 2 ** 13; zt = np.exp(2j * np.pi * np.arange(L) / L) * .999
        T = np.sum(1 / (1 - zt[:, None] / be[None, :]), axis=1); lq = np.sum(np.log(1 - zt[:, None] / be[None, :]), axis=1)
        Rv = T * np.exp(lq); rc = np.fft.fft(Rv) / L / .999 ** np.arange(L); rc = rc[:N]  # coefficients of R = N Q - zeta Q'
        rt = np.roots(rc[::-1]); ctl = max(ctl, np.max(1 / abs(rt)))
        for X in np.geomspace(1.5, 6.2, 6):
            x0 = rng.random() * 6.283; mv = np.log(2) + np.sum(meanlog(rt, x0, X)) - np.sum(meanlog(be, x0, X))
            out.append((N * X / mm, mv, kind, mm, N))
    return out, ctl
if __name__ == "__main__":
    assert abs(li2(np.array([.3 + .4j]))[0] - complex(polylog(2, mpc(.3, .4)))) < 1e-9 and abs(li2(np.array([.9 + .3j]))[0] - complex(polylog(2, mpc(.9, .3)))) < 1e-9
    with Pool(8) as P: R = P.map(job, range(int(sys.argv[1])))
    O = np.array([x for r in R for x in r[0]]); print("zeros of F lie outside the disc: max 1/|root| = %.9f" % max(r[1] for r in R))
    for a, b in ((30, 60), (60, 100), (100, 200), (200, 400), (400, 800), (800, 3000)):
        S = O[(O[:, 0] >= a) & (O[:, 0] < b)]
        if len(S): i = S[:, 1].argmax(); print("r in [%d,%d): max mean v - log 2 = %.4f, min = %.4f, (max)*r = %.2f, %d samples; at" % (a, b, S[:, 1].max() - np.log(2), S[:, 1].min() - np.log(2), (S[i, 1] - np.log(2)) * S[i, 0], len(S)), S[i])
