"""Hostile audit B (N064): independent end-to-end check of the model function g_* on a scaled-down spiral.

Evidence only. Written from the definitions of constructor_B.md section 1.2 (not from code_A / code_B).
U_*(z) = log|g_*^flat(z)|, g_*^flat(z) = int_0^Larm A(s) e^{E(s;z)} ds, E(s;z) = z conj p(s) - |p(s)|^2/2 + i psi(s) - |z|^2/2,
A(s) = e^{-v s} (untapered, B's design) or e^{-v s} chi(s) (A's erf taper chi = 1/4 (1+erf((s-6)/2)) (1+erf((Larm-6-s)/2))).
Cancellation-free form, base point s0 (any), theta0 = theta(s0), d = theta - theta0, w = z - p(s0):
  E(s;z) - E(s0;z) = -|p - p0|^2/2 + i b^2 [theta0 theta (d - sin d) + d^3/3] + w (conj p - conj p0),
  Re E(s0;z) = -|w|^2/2,   |p - p0|^2 = b^2 (d^2 + 4 theta theta0 sin^2(d/2)).
grad U by central differences in z (h = 1e-5). Only the s-windows within arclength 14 of the turns theta0 + 2 pi j (|j| <= 4)
are integrated (the rest is < e^{-90}); window endpoints are clipped to [0, Larm] (this is the truncation of the arm).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from scipy.special import erf


class Spiral:
    def __init__(self, g, rho_in, rho_out, v, taper=False):
        self.g, self.b, self.v, self.taper = g, g / (2 * np.pi), v, taper
        self.th_in, self.th_out = rho_in / self.b, rho_out / self.b
        self.Larm = self.Fp(self.th_out) - self.Fp(self.th_in)

    def Fp(self, u):
        return 0.5 * self.b * (u * np.sqrt(1 + u * u) + np.arcsinh(u))

    def theta(self, s):
        s = np.asarray(s, dtype=float)
        target = self.Fp(self.th_out) - s
        th = np.sqrt(np.maximum(2 * target / self.b, 0)) + 0.0
        th = np.clip(th, self.th_in * 0.9, self.th_out * 1.1)
        for _ in range(60):
            th = th - (self.Fp(th) - target) / (self.b * np.sqrt(1 + th * th))
        return th

    def p(self, th):
        return self.b * th * np.exp(1j * th)

    def tangent(self, th):
        return -(1 + 1j * th) * np.exp(1j * th) / np.sqrt(1 + th * th)

    def amp(self, s):
        A = np.exp(-self.v * s)
        if self.taper:
            A = A * 0.25 * (1 + erf((s - 6.0) / 2.0)) * (1 + erf((self.Larm - 6.0 - s) / 2.0))
        return A

    def grid(self, s0, th0):
        pieces = []
        for j in range(-4, 5):
            thj = th0 + 2 * np.pi * j
            if thj < self.th_in - 1 or thj > self.th_out + 1:
                continue
            thj = np.clip(thj, self.th_in, self.th_out)
            sj = self.Fp(self.th_out) - self.Fp(thj)
            lo, hi = max(0.0, sj - 14.0), min(self.Larm, sj + 14.0)
            if hi - lo < 1e-9:
                continue
            n = int(np.ceil((hi - lo) / 0.01)) + 1
            n += (n + 1) % 2  # odd number of nodes for Simpson
            pieces.append(np.linspace(lo, hi, n))
        return pieces

    def Ured(self, z, s0, th0, pieces):
        """U_*(z) + v s0 (the constant -v s0 is common to all z with the same base point)."""
        p0 = self.p(th0)
        w = z - p0
        tot = 0j
        for s in pieces:
            th = self.theta(s)
            d = th - th0
            dist2 = self.b ** 2 * (d * d + 4 * th * th0 * np.sin(d / 2) ** 2)
            dms = np.where(np.abs(d) < 1e-3, d ** 3 / 6 - d ** 5 / 120, d - np.sin(d))
            ph = self.b ** 2 * (th0 * th * dms + d ** 3 / 3)
            dpbar = self.b * np.exp(-1j * th0) * (th * np.exp(-1j * d) - th0)  # = conj p(s) - conj p(s0)
            integrand = self.amp(s) * np.exp(self.v * s0) * np.exp(-dist2 / 2 + 1j * ph + w * dpbar)
            h = s[1] - s[0]
            wts = np.ones_like(s)
            wts[1:-1:2], wts[2:-1:2] = 4, 2
            tot += h / 3 * np.sum(wts * integrand)
        return -abs(w) ** 2 / 2 + np.log(abs(tot))

    def field(self, s0, y, h=1e-5):
        th0 = float(self.theta(s0))
        p0, t0 = self.p(th0), self.tangent(th0)
        z = p0 + 1j * y * t0
        pieces = self.grid(s0, th0)
        Ux = (self.Ured(z + h, s0, th0, pieces) - self.Ured(z - h, s0, th0, pieces)) / (2 * h)
        Uy = (self.Ured(z + 1j * h, s0, th0, pieces) - self.Ured(z - 1j * h, s0, th0, pieces)) / (2 * h)
        gradU = Ux + 1j * Uy
        drift = (-gradU * np.conj(t0)).real        # <-grad U, t>
        normal = (-gradU * np.conj(1j * t0)).real  # <-grad U, n>
        return drift, normal, abs(gradU)


def run(label, sp, s_list, ys=(-0.5, 0.0, 0.5)):
    print(f"\n{label}: g={sp.g}, b={sp.b:.4f}, rho_in={sp.b * sp.th_in:.1f}, rho_out={sp.b * sp.th_out:.1f}, v={sp.v:.5f}, "
          f"Larm={sp.Larm:.2f}, 2g={2 * sp.g}")
    print(f"  {'s0':>10s} " + " ".join(f"{'drift/v y=' + format(y, '+.1f'):>16s}" for y in ys) +
          f" {'<-gradU,-n>(y=-.5)':>19s} {'<-gradU,n>(y=+.5)':>18s}")
    for s0 in s_list:
        vals = [sp.field(s0, y) for y in ys]
        row = " ".join(f"{d / sp.v:16.4f}" for d, _, _ in vals)
        nm = -vals[0][1] if ys[0] == -0.5 else np.nan
        npl = vals[-1][1] if ys[-1] == 0.5 else np.nan
        print(f"  {s0:10.3f} {row} {nm:19.5f} {npl:18.5f}")


if __name__ == "__main__":
    g, rin, rout = 6.0, 30.0, 140.0
    v = 0.004
    sp = Spiral(g, rin, rout, v)
    La = sp.Larm
    run("B's design (untapered); (ii') needs drift/v in [0.5, 2] for s0 in [2g, Larm-2g]", sp,
        [0.5, 1, 2, 2.5, 3, 4, 6, 8, 12, 16, 24, 100, 1000, 0.5 * La, La - 100, La - 24, La - 12, La - 8, La - 4, La - 2, La - 1])
    spt = Spiral(g, rin, rout, v, taper=True)
    run("A's erf taper (width 2, centred at 6 from each end)", spt,
        [2, 4, 6, 8, 10, 12, 14, 16, 20, 30, spt.Larm - 30, spt.Larm - 16, spt.Larm - 12, spt.Larm - 8, spt.Larm - 4], ys=(0.0,))
    # straight-line limit (v -> 0, L -> infinity) of the taper term: c(C) = int chi'(C+s) e^{-s^2/2} ds / int chi(C+s) e^{-s^2/2} ds
    print("\nStraight-line limit of the taper's contribution to d_s0 log|J| at s0 = C (independent of L; drift -> v - c(C)):")
    sig = np.linspace(-40, 40, 160001)
    for C in [2, 4, 6, 8, 10, 12, 14, 16, 20, 25]:
        chi = 0.5 * (1 + erf((C + sig - 6) / 2))
        dchi = np.exp(-((C + sig - 6) / 2) ** 2) / (2 * np.sqrt(np.pi)) * 2 / 2
        dchi = (1 / np.sqrt(np.pi)) * np.exp(-((C + sig - 6) / 2) ** 2) / 2
        gauss = np.exp(-sig ** 2 / 2) * ((C + sig) >= 0)
        num = np.trapezoid(dchi * gauss, sig)
        den = np.trapezoid(chi * gauss, sig)
        print(f"  C = {C:4.0f}: c(C) = {num / den:.4e}")
