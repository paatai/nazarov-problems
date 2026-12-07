"""Blind reconstruction A, sanity checks (evidence only) for A6' (an (n-1)-fold zero).

phi(u) = E exp(iu<t,lam>), t uniform on the simplex, computed exactly (high precision) as
phi(u) = (n-1)! (iu)^(1-n) sum_k exp(iu lam_k)/omega'(lam_k)   (Hermite-Genocchi), phi(0) = 1.
(1) constants of the proof of (iii): exact B_n vs (pi/2)e^{1/(12(n-1))}; the final bound F(n,c) for c = 0.29; the largest c
    allowed at n = 64; the smallest n for which the argument gives 0.29 sqrt(n).
(2) max_{|u| = 0.29 sqrt n} |phi(u) e^{-ium} - 1| for several spectra (max principle: = sup over the closed disc), vs 0.0755.
(3) the nearest zero of phi (argument principle on circles + secant refinement) for several spectra; compare 1/e, 0.29 sqrt n, n.
(4) Hermite-Genocchi check: Monte Carlo over the simplex vs the exact formula at one point.
Run: python3 check_A6.py
"""
import sys
import numpy as np
import mpmath as mp
from math import factorial, pi, e, sqrt, log, exp

rng = np.random.default_rng(7)


def B_exact(n):
    return float(mp.factorial(n - 1) * mp.mpf(n - 1) ** (1 - n) * mp.besseli(0, n - 1))


def B_bound(n):
    return (pi / 2) * exp(1 / (12 * (n - 1)))


def F(n, c, exactB=False):
    r = c * sqrt(n)
    if 2 * r / (n - 1) >= 1:
        return float("inf")
    H = n * r * r / (2 * (n - 1) ** 2 * (1 - 2 * r / (n - 1)))
    B = B_exact(n) if exactB else B_bound(n)
    return B * (exp(H) - 1)


class Phi:
    """Exact phi via the divided-difference formula; the working precision is chosen from |u| so that the cancellation in
    sum_k w_k e^{iu lam_k} (terms ~ |w_k| e^{|u|}, result ~ |u|^{n-1}|phi|/(n-1)!) is covered with >= 30 spare digits."""

    PREC_W = 900

    def __init__(self, lam):
        self.n = len(lam)
        with mp.workdps(self.PREC_W):
            self.lam = [mp.mpc(complex(l)) for l in lam]  # exact binary values of the doubles
            self.w = []
            for k, lk in enumerate(self.lam):
                pr = mp.mpc(1)
                for j, lj in enumerate(self.lam):
                    if j != k:
                        pr *= lk - lj
                self.w.append(1 / pr)
            self.m = sum(self.lam) / self.n
            self.fac = mp.factorial(self.n - 1)
            self.L = float(max(mp.log10(abs(wk)) for wk in self.w))
        self.lf = float(mp.log10(self.fac))

    def dps_for(self, R):
        R = max(R, 1e-3)
        loss = self.L + R / log(10) + max(0.0, self.lf - (self.n - 1) * log(R, 10)) + 0.25 * R * R / self.n
        d = int(40 + loss)
        assert d < self.PREC_W - 20, "precision budget exceeded"
        return d

    def __call__(self, u):
        u = complex(u) if not isinstance(u, mp.mpc) else u
        with mp.workdps(self.dps_for(abs(complex(u)))):
            u = mp.mpc(u)
            if abs(u) < mp.mpf(10) ** (-30):
                return mp.mpc(1)
            S = mp.fsum(wk * mp.exp(1j * u * lk) for wk, lk in zip(self.w, self.lam))
            return self.fac * (1j * u) ** (1 - self.n) * S

    def psi(self, u):
        with mp.workdps(self.dps_for(abs(complex(u)))):
            return self(u) * mp.exp(-1j * mp.mpc(u) * self.m)


def winding(f, R, M):
    vals = [complex(f(R * np.exp(2j * pi * k / M))) for k in range(M)]
    vals.append(vals[0])
    args = np.unwrap(np.angle(vals))
    steps = np.abs(np.diff(args))
    return (args[-1] - args[0]) / (2 * pi), float(steps.max()), vals


def wind(f, R):
    M = int(max(256, 6 * R + 64))
    wn, step, vals = winding(f, R, M)
    while step > 1.0 and M < 20000:  # refine sampling if the argument jumps too much between samples
        M *= 2
        wn, step, vals = winding(f, R, M)
    return round(wn), vals, M


def first_zero(f, n, Rmax):
    """Smallest |zero| of f in D(0,Rmax): coarse scan of winding numbers on R = 0.25*1.1^k, then bisection of the first
    bracket [R_lo, R_hi] with winding 0 -> >= 1, then a secant step from the sample of least modulus.
    Returns (R_lo, R_hi, zero, winding(R_hi)) or None."""
    R_lo = 0.25
    w0, _, _ = wind(f, R_lo)
    assert w0 == 0
    R = R_lo
    while R < Rmax:
        R_hi = R * 1.1
        wn, vals, M = wind(f, R_hi)
        if wn >= 1:
            lo, hi = R, R_hi
            for _ in range(7):
                mid = sqrt(lo * hi)
                wm, vm, Mm = wind(f, mid)
                if wm >= 1:
                    hi, vals, M, wn = mid, vm, Mm, wm
                else:
                    lo = mid
            k = int(np.argmin(np.abs(vals[:-1])))
            z0 = hi * np.exp(2j * pi * k / M)
            try:
                with mp.workdps(60):
                    z = mp.findroot(f, mp.mpc(z0), solver="secant", tol=1e-40, maxsteps=200)
            except Exception:
                z = None
            return lo, hi, z, wn
        R = R_hi
    return None


def cluster(center, size, k):
    return center + size * np.sqrt(rng.random(k)) * np.exp(2j * pi * rng.random(k))


def spectra(n, jit=0.03):
    out = {}
    out["uniform disc"] = np.sqrt(rng.random(n)) * np.exp(2j * pi * rng.random(n))
    out["uniform circle"] = np.exp(2j * pi * rng.random(n))
    h = n // 2
    out["two clusters +-1"] = np.concatenate([cluster(1.0, jit, h), cluster(-1.0, jit, n - h)])
    out["equispaced [-1,1]"] = np.linspace(-1, 1, n)
    out["roots of unity"] = np.exp(2j * pi * np.arange(n) / n)
    out["one at -1, rest near +1"] = np.concatenate([[-1.0], cluster(1.0, jit, n - 1)])
    t = n // 3
    cub = np.exp(2j * pi * np.array([0, 1, 2]) / 3)
    out["three clusters"] = np.concatenate([cluster(cub[0], jit, t), cluster(cub[1], jit, t), cluster(cub[2], jit, n - 2 * t)])
    # keep |lam| <= 1 by a uniform scaling (preserves distinctness)
    for k, v in out.items():
        v = np.asarray(v, dtype=complex)
        out[k] = v / max(1.0, float(np.max(np.abs(v))))
        assert len(set(out[k].tolist())) == n
    return out


def part1():
    print("(1) constants in the proof of (iii)")
    for n in (2, 3, 8, 16, 64, 100, 1000):
        print(f"   n={n:5d}: B_n exact={B_exact(n):.5f}, bound (pi/2)e^(1/(12(n-1)))={B_bound(n):.5f}")
    print(f"   F(64,0.29) with bound B: {F(64, 0.29):.5f}  (proof: < 0.0755)")
    ns = sorted(set([64, 65, 70, 100, 200, 500, 1000, 10 ** 4, 10 ** 5, 10 ** 6]))
    Fs = [F(n, 0.29) for n in ns]
    print("   F(n,0.29), n in", ns, ":", ", ".join(f"{x:.4f}" for x in Fs), "(decreasing:", all(np.diff(Fs) < 0), ")")
    lo, hi = 0.29, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(64, mid) < 1 else (lo, mid)
    print(f"   largest c with F(64,c) < 1 (bound B): {lo:.4f}")
    lo, hi = 0.29, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(10 ** 7, mid) < 1 else (lo, mid)
    print(f"   largest c with F(1e7,c) < 1 (bound B): {lo:.4f}  [limit sqrt(2 log(1+2/pi)) = {sqrt(2*log(1+2/pi)):.4f}]")
    first_bound = next(n for n in range(2, 200) if all(F(m, 0.29) < 1 for m in range(n, 400)))
    first_exact = next(n for n in range(2, 200) if all(F(m, 0.29, exactB=True) < 1 for m in range(n, 400)))
    print(f"   smallest n0 with F(n,0.29) < 1 for all n0 <= n < 400: with B bound {first_bound}, with exact B_n {first_exact}")


def part2():
    print("(2) max over |u| = 0.29 sqrt(n) of |phi(u)e^{-ium} - 1|   (proof bound for n >= 64: 0.0755)")
    for n in (64, 128):
        for name, lam in spectra(n).items():
            P = Phi(lam)
            R = 0.29 * sqrt(n)
            M = 256
            vals = [abs(complex(P.psi(R * np.exp(2j * pi * k / M))) - 1) for k in range(M)]
            mu = lam - lam.mean()
            gauss = R * R * abs(np.sum(mu ** 2)) / (2 * n * (n + 1))
            print(f"   n={n:4d} {name:24s}: max|psi-1| = {max(vals):.4f}   (2nd-order prediction R^2|sum mu^2|/(2n(n+1)) = {gauss:.4f})")


def part3():
    print("(3) nearest zero of phi (i.e. nearest zero of p other than a, after translation)")
    for n in (8, 16, 32, 64):
        for name, lam in spectra(n).items():
            P = Phi(lam)
            res = first_zero(P, n, Rmax=2.0 * n + 10)
            if res is None:
                print(f"   n={n:3d} {name:24s}: no zero with |u| < {2*n+10}")
                continue
            Rlo, Rhi, z, wn = res
            zz = complex(z) if z is not None else None
            extra = ""
            if name == "two clusters +-1" and n % 2 == 0:
                extra = f"  [Bessel j_(nu,1), nu=(n-1)/2: {float(mp.besseljzero((n-1)/2, 1)):.3f}]"
            zs = f"{abs(zz):8.3f} (zero {zz:.3f})" if zz is not None else "n/a"
            print(f"   n={n:3d} {name:24s}: first zero in ({Rlo:.3f},{Rhi:.3f}], |z|={zs}, "
                  f"|z|/n={abs(zz)/n if zz else float('nan'):.3f}, 0.29sqrt(n)={0.29*sqrt(n):.3f}{extra}")
            sys.stdout.flush()


def part4():
    print("(4) Hermite-Genocchi sanity: Monte Carlo over the simplex vs exact phi")
    n = 6
    lam = np.sqrt(rng.random(n)) * np.exp(2j * pi * rng.random(n))
    P = Phi(lam)
    u = 1.7 - 0.9j
    T = rng.dirichlet(np.ones(n), size=400000)
    v = np.exp(1j * u * (T @ lam))
    print(f"   n=6, u={u}: MC={v.mean():.5f} (s.e. {v.std()/np.sqrt(v.size):.1e}), exact={complex(P(u)):.5f}")


if __name__ == "__main__":
    parts = sys.argv[1:] or ["1", "2", "3", "4"]
    if "1" in parts:
        part1()
    if "4" in parts:
        part4()
    if "2" in parts:
        part2()
    if "3" in parts:
        part3()
