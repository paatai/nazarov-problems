"""Stress tests (numerical evidence only) for A5, A6, A6', A6s of constructor_A.md.
(1) HCIZ identity: Monte Carlo over Haar U vs prod p! det[e^{i lam_k x_j}]/(Delta(ix) Delta(lam)), complex data.
(2) A6: adversarial minimisation of |E e^{iY}| = |e^{-i n xbar lambar} Phi_Lam(x)| over x with RMS spread s(x) <= 0.26 and
    Lam in the closed unit disc (n = 2..5, exact determinant formula in mpmath); must stay >= 0.127.
    Also: smallest RMS spread of an n-point zero set found by minimising s(x) subject to Phi = 0 (context only).
(3) A6'/A6s: smallest zero of phi(u) = E e^{iu<t,lam>} for n = 64, 120, 200 and several spectra (Taylor series in mpmath)."""
import sys, math, itertools
import numpy as np
import mpmath as mp
from scipy.optimize import minimize

rng = np.random.default_rng(2026)


def haar(n):
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    return Q * (np.diag(R) / np.abs(np.diag(R)))


def vdm(x):
    v = mp.mpc(1)
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            v *= (x[j] - x[i])
    return v


def phi_exact(x, lam):
    """Phi_Lam(x) via HCIZ: prod_{p<n} p! det[e^{i lam_k x_j}] / (Delta(i x) Delta(lam))."""
    n = len(x)
    M = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            M[j, k] = mp.exp(1j * lam[k] * x[j])
    pf = mp.mpf(1)
    for p in range(1, n):
        pf *= mp.factorial(p)
    return pf * mp.det(M) / (vdm([1j * xx for xx in x]) * vdm(lam))


def test_hciz(n, samples=200000):
    lam = rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n)
    lam /= max(1, np.abs(lam).max())
    x = 0.8 * (rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n))
    acc = 0
    for _ in range(samples):
        U = haar(n)
        acc += np.exp(1j * np.dot(x, (np.abs(U) ** 2) @ lam))
    mp.mp.dps = 30
    ex = complex(phi_exact([mp.mpc(complex(a)) for a in x], [mp.mpc(complex(l)) for l in lam]))
    return acc / samples, ex


def unpack(v, n):
    x = v[:n] + 1j * v[n:2 * n]
    lam = v[2 * n:3 * n] + 1j * v[3 * n:4 * n]
    lam = lam / np.sqrt(1 + np.abs(lam) ** 2)          # into the open unit disc
    return x, lam


def rms(x):
    return np.sqrt(np.mean(np.abs(x - x.mean()) ** 2))


def a6_objective(v, n, s0):
    x, lam = unpack(v, n)
    x = x - x.mean()
    s = rms(x)
    if s < 1e-9:
        return 1.0
    x = x * (s0 / s)                                    # spread exactly s0
    if min(abs(a - b) for a, b in itertools.combinations(lam, 2)) < 1e-3:
        return 1.0
    if min(abs(a - b) for a, b in itertools.combinations(x, 2)) < 1e-3:
        return 1.0
    mp.mp.dps = 40
    val = phi_exact([mp.mpc(complex(a)) for a in x], [mp.mpc(complex(l)) for l in lam])
    lb = complex(np.mean(lam))
    return float(abs(val * mp.exp(-1j * n * 0 * lb)))  # x centred: xbar = 0


def first_zero_phi(lam, Rmax):
    """Smallest zero of phi(u) = sum_m (iu)^m h_m(lam) (n-1)!/(m+n-1)! in |u| < Rmax (Taylor + polishing).
    Terms reach ~e^{Rmax} while |phi| can be ~e^{-(n-1)} on the circle (real spectra), hence the working precision."""
    n = len(lam)
    mp.mp.dps = max(80, int(0.4343 * (Rmax + n)) + 60)
    D = int(3 * Rmax + 80)
    lamm = [mp.mpc(complex(l)) for l in lam]
    h = [mp.mpc(1)] + [mp.mpc(0)] * D
    for l in lamm:
        for m in range(1, D + 1):
            h[m] += l * h[m - 1]
    co = [(mp.mpc(0, 1) ** m) * h[m] * mp.factorial(n - 1) / mp.factorial(m + n - 1) for m in range(D + 1)]
    f = lambda u: mp.polyval(co[::-1], u)
    # scan |phi| minimum on circles via argument principle: count zeros in |u| < R
    def count(R, M=2048):
        th = [2 * mp.pi * k / M for k in range(M + 1)]
        vals = [f(R * mp.e ** (1j * t)) for t in th]
        w = 0
        for a, b in zip(vals[:-1], vals[1:]):
            w += mp.im(mp.log(b / a))
        return int(mp.nint(w / (2 * mp.pi)))
    lo, hi = mp.mpf(0), mp.mpf(Rmax)
    if count(hi) == 0:
        return None
    for _ in range(30):
        mid = (lo + hi) / 2
        if count(mid) > 0:
            hi = mid
        else:
            lo = mid
    return float(hi)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("hciz", "all"):
        for n in (3, 4):
            mc, ex = test_hciz(n)
            print("HCIZ n=%d MC=%s exact=%s |diff|=%.2e" % (n, np.round(mc, 4), np.round(ex, 4), abs(mc - ex)), flush=True)
    if what in ("a6", "all"):
        for n in (2, 3, 4, 5):
            best = (9, None)
            for st in range(12 if n <= 3 else 6):
                v0 = rng.standard_normal(4 * n) * 1.5
                res = minimize(a6_objective, v0, args=(n, 0.26), method="Nelder-Mead",
                               options=dict(maxiter=3000, xatol=1e-8, fatol=1e-10))
                if res.fun < best[0]:
                    best = (res.fun, res.x)
            x, lam = unpack(best[1], n)
            print("A6 n=%d: min |E e^{iY}| over s(x)=0.26 found = %.5f (claimed lower bound 0.1274); |lam| = %s"
                  % (n, best[0], np.round(np.abs(lam), 3)), flush=True)
    if what in ("first", "all"):
        for n in (64, 120, 200):
            specs = {
                "two-point +-1": np.concatenate([np.ones(n // 2), -np.ones(n - n // 2)]) + 1e-6 * rng.standard_normal(n),
                "unit circle": np.exp(2j * np.pi * np.arange(n) / n),
                "random disc": None,
                "real equisp.": np.linspace(-1, 1, n) + 0j,
            }
            z = rng.uniform(-1, 1, 8 * n) + 1j * rng.uniform(-1, 1, 8 * n)
            specs["random disc"] = z[np.abs(z) <= 1][:n]
            out = []
            for name, lam in specs.items():
                fz = first_zero_phi(lam, Rmax=1.6 * n)
                out.append((name, None if fz is None else round(fz, 3)))
            print("A6'/A6s n=%d: n/40=%.2f 0.29sqrt(n)=%.2f first zeros:" % (n, n / 40, 0.29 * math.sqrt(n)), out,
                  flush=True)
    if what == "equisp":
        # closed form for equispaced real nodes: phi(u) = e^{iu lam_1} ((e^{iuh}-1)/(iuh))^{n-1}, first zero pi(n-1)
        for n in (120, 200):
            fz = first_zero_phi(np.linspace(-1, 1, n) + 0j, Rmax=1.6 * n)
            print("equisp n=%d: first zero found in |u| < %.0f: %s; exact first zero pi(n-1) = %.3f"
                  % (n, 1.6 * n, fz, math.pi * (n - 1)), flush=True)
    if what == "disc":
        # same draws, in the same order, as a fresh `first` run, so the random-disc spectra coincide
        for n in (64, 120, 200):
            rng.standard_normal(n)
            z = rng.uniform(-1, 1, 8 * n) + 1j * rng.uniform(-1, 1, 8 * n)
            fz = first_zero_phi(z[np.abs(z) <= 1][:n], Rmax=1.6 * n)
            print("random disc n=%d (adaptive precision): first zero %s" % (n, None if fz is None else round(fz, 3)),
                  flush=True)
