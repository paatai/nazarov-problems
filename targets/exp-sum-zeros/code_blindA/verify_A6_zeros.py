"""Independent confirmation of the nearest zeros found by check_A6.py part 3 (evidence only).

Second evaluator: Taylor series about 0 of psi(u) = E exp(iu<t,mu>), mu = lam - mean(lam):
  psi(u) = sum_j a_j u^j,  a_j = i^j (n-1)!/(n-1+j)! h_j(mu),  h_j complete homogeneous symmetric polynomials
  (Newton identities j h_j = sum_{i<=j} p_i h_{j-i}), |a_j| <= 2^j/j!.  phi(u) = e^{ium} psi(u).
For each zero z reported in check_A6_part3.out: Newton-refine with the series evaluator, then winding numbers of psi on
|u| = 0.98|z| (expected 0: no zero closer to the origin) and |u| = 1.02|z| (expected >= 1).
Spectra are regenerated with the same seed (call order identical to the part-3 run).
Run: python3 verify_A6_zeros.py [n ...]   (optional list of n to verify; default all)
"""
import re
import numpy as np
import mpmath as mp
from math import pi, e, log
import check_A6 as C


class Series:
    def __init__(self, lam, Rmax):
        self.n = n = len(lam)
        self.Rmax = Rmax
        self.dps = int(60 + 0.87 * 2 * Rmax / 2 + 0.25 * Rmax ** 2 / n + 20)
        self.J = int(2 * e * Rmax + 2.5 * self.dps + 20)
        with mp.workdps(self.dps):
            lamm = [mp.mpc(complex(l)) for l in lam]
            m = sum(lamm) / n
            mu = [l - m for l in lamm]
            self.m = m
            p = [None] + [mp.fsum(x ** i for x in mu) for i in range(1, self.J + 1)]
            h = [mp.mpc(1)]
            for j in range(1, self.J + 1):
                h.append(mp.fsum(p[i] * h[j - i] for i in range(1, j + 1)) / j)
            self.a = []
            ratio = mp.mpf(1)  # (n-1)!/(n-1+j)!
            for j in range(self.J + 1):
                if j > 0:
                    ratio /= (n - 1 + j)
                self.a.append((1j) ** j * ratio * h[j])
            self.da = [j * self.a[j] for j in range(1, self.J + 1)]

    def psi(self, u):
        with mp.workdps(self.dps):
            return mp.polyval(self.a[::-1], mp.mpc(u))

    def dpsi(self, u):
        with mp.workdps(self.dps):
            return mp.polyval(self.da[::-1], mp.mpc(u))


def winding(f, R, M):
    vals = np.array([complex(f(R * np.exp(2j * pi * k / M))) for k in range(M)] + [0j])
    vals[-1] = vals[0]
    ang = np.unwrap(np.angle(vals))
    return (ang[-1] - ang[0]) / (2 * pi), float(np.max(np.abs(np.diff(ang))))


def main(only=None):
    txt = open("check_A6_part3.out").read()
    pat = re.compile(r"n=\s*(\d+) (.+?)\s*: first zero in \(([\d.]+),([\d.]+)\], \|z\|=\s*([\d.]+) \(zero ([^)]+)\)")
    found = {}
    for mobj in pat.finditer(txt):
        n = int(mobj.group(1))
        found[(n, mobj.group(2).strip())] = complex(mobj.group(6).replace(" ", ""))
    for n in (8, 16, 32, 64):
        sp = C.spectra(n)  # always generated, so that the random spectra match the part-3 run
        if only is not None and n not in only:
            continue
        for name, lam in sp.items():
            if (n, name) not in found:
                continue
            z = found[(n, name)]
            if name == "equispaced [-1,1]":
                print(f"   n={n:3d} {name:24s}: exact zero pi(n-1) = {pi*(n-1):.3f} of order n-1 (closed form), skipped")
                continue
            S = Series(lam, Rmax=1.05 * abs(z) + 1)
            zz = mp.mpc(z)
            for _ in range(60):
                zz = zz - S.psi(zz) / S.dpsi(zz)
            res = abs(S.psi(zz))
            M = 2048
            w_in, s_in = winding(S.psi, 0.98 * abs(complex(zz)), M)
            w_out, s_out = winding(S.psi, 1.02 * abs(complex(zz)), M)
            print(f"   n={n:3d} {name:24s}: series-Newton zero {complex(zz):.4f} (|z|={abs(complex(zz)):.3f}; part-3 value "
                  f"{abs(z):.3f}), |psi| there {float(res):.1e}; winding at 0.98|z|: {w_in:.3f} (max step {s_in:.2f}), "
                  f"at 1.02|z|: {w_out:.3f}")


if __name__ == "__main__":
    import sys
    main([int(a) for a in sys.argv[1:]] or None)
