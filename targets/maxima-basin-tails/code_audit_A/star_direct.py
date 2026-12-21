#!/usr/bin/env python3
"""Hostile audit A: the robust star (Proposition 5.8) tested directly on concrete f = g + h INSIDE the proof's range
(N = 100, 128), with adversarial perturbations of the allowed size (s = 1) and inflated sizes s > 1 (outside the
proposition), in an implementation independent of code_A.

Normalised variable u = z/R, F(u) = f(Ru)/R^N = u^N - 1 + eta(u), eta(u) = erel*s*P(zeta), zeta = u R/R1,
erel = eps/R^N = 2^-N/(100N), R1 = R + 1/2, and |P| <= 1 on the closed unit disc, so sup_{|z|<=R1}|h| <= s*eps.
Families P: constants, zeta, zeta^{N/2}, zeta^{N-1}, zeta^N, Blaschke factors (zeta-b)/(1-conj(b)zeta) with the zero b
at the channel entrance p_0, at p_0 rotated by pi/N (half a sector), at 0 and at the ring zero, with 4 phases each
(a Blaschke factor maximises |h'| at b among functions bounded by 1), and random polynomials of degree 3N.

Why v-coordinates: near the channel entrance the angular part of grad U has relative size 2^-N ~ 1e-30, far below
double precision in z-coordinates; in v = N log(z/R) the y-velocity is Im(z f'/f), computed with full relative
precision (no cancellation).  All quantities are computed directly from f (not from the proof's bounds):
 (A) Lemma 5.4 on D_m = {|z| <= R/2}: max |w_f| (<1), max <grad U, z>/|z|^2 on |z| = R/2 (<0), |m| <= 2^-N
     (m by fixed-point iteration z <- conj(f'/f)(z), which contracts since |w_f| << 1);
 (B) Lemmas 5.5-5.6 in every sector k: max W_{f,x} on T (<0), min +-W_{f,y} on the top/bottom sides (>0),
     min <grad W_f, v> on |v| = 1 (>0), min (|f'| - |z||f|) on phi(D_a) (>0), Rouche margin on |v| = 1;
 (C) the flow: descending curve from p_k (v = -N log 2 + 2 pi i k, unit speed in v, RK4) -> which zero it reaches
     (zeros of F at v ~ 2 pi i j); ascending curve from p_k (z-coordinates, RK4, time 75) -> common limit = m?
[numerical; evidence only]
Run:  nice -n 10 python3 -u star_direct.py > star_direct.txt
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(1221)
LN2 = math.log(2.0)


class Pert:
    """P on the closed unit disc with |P| <= 1; returns P, P', P''."""

    def __init__(self, kind, N, R, phase=0.0, b=0.0, deg=None):
        self.kind, self.ph, self.b = kind, np.exp(1j * phase), complex(b)
        if kind == "random":
            D = deg
            c = rng.uniform(0, 1, D + 1) * np.exp(2j * np.pi * rng.uniform(0, 1, D + 1))
            self.c = c / np.sum(np.abs(c))
        if kind.startswith("mono"):
            self.j = int(kind[4:])

    def __call__(self, zeta):
        k, ph = self.kind, self.ph
        if k == "const":
            return ph * np.ones_like(zeta), 0 * zeta, 0 * zeta
        if k.startswith("mono"):
            j = self.j
            return ph * zeta**j, ph * j * zeta ** (j - 1), ph * j * (j - 1) * zeta ** (max(j - 2, 0)) if j >= 2 else 0 * zeta
        if k == "blaschke":
            b = self.b
            den = 1 - np.conj(b) * zeta
            P = (zeta - b) / den
            P1 = (1 - abs(b) ** 2) / den**2
            P2 = 2 * np.conj(b) * (1 - abs(b) ** 2) / den**3
            return ph * P, ph * P1, ph * P2
        if k == "random":
            p = np.polynomial.Polynomial(self.c)
            return p(zeta), p.deriv(1)(zeta), p.deriv(2)(zeta)
        raise ValueError(k)


def make(N, R, s, P):
    R1 = R + 0.5
    lam = R / R1
    erel = 2.0 ** (-N) / (100 * N)
    a = erel * s

    def F_all(u):
        """F, u F', u^2 F'' at u (array)."""
        zeta = lam * u
        P0, P1, P2 = P(zeta)
        uN = u**N
        F = uN - 1 + a * P0
        uF1 = N * uN + a * zeta * P1
        u2F2 = N * (N - 1) * uN + a * zeta**2 * P2
        return F, uF1, u2F2

    return F_all, erel


def gradW(F_all, N, R, v):
    u = np.exp(v / N)
    F, uF1, _ = F_all(u)
    zfp = uF1 / F
    return np.conj(zfp) - (R * np.abs(u)) ** 2, F


def run(N, R, s, P, label, flows=True):
    F_all, erel = make(N, R, s, P)
    out = {}
    # (A) maximum disk
    rr = np.linspace(0, 0.5, 60)[1:]
    th = np.linspace(0, 2 * np.pi, 361)[:-1]
    RR, TH = np.meshgrid(rr, th, indexing="ij")
    u = RR * np.exp(1j * TH)
    F, uF1, u2F2 = F_all(u)
    # f''/f = (u^2F''/F)/z^2 and f'/f = (uF'/F)/z (z = R u), so w = (f'/f)' = f''/f - (f'/f)^2
    zz = R * u
    w = u2F2 / (F * zz**2) - (uF1 / (F * zz)) ** 2
    out["maxdisk max|w|"] = float(np.max(np.abs(w)))
    ub = 0.5 * np.exp(1j * th)
    Fb, uF1b, _ = F_all(ub)
    out["maxdisk max<gradU,z>/|z|^2"] = float(np.max((uF1b / Fb).real / (R * 0.5) ** 2 - 1))
    m = 0j
    for _ in range(200):
        F0, uF10, _ = F_all(np.array([m / R]) if m != 0 else np.array([1e-300 + 0j]))
        # f'/f at z = m: F'(u)/(R F(u)); compute F'(u) directly to avoid division by u = 0
        zeta = (R / (R + 0.5)) * (m / R)
        P0, P1, _ = P(np.array([zeta]))
        a = erel * s
        Fm = (m / R) ** N - 1 + a * P0[0]
        F1m = N * (m / R) ** (N - 1) + a * (R / (R + 0.5)) * P1[0]
        m_new = np.conj(F1m / (R * Fm))
        if abs(m_new - m) < 1e-320:
            m = m_new
            break
        m = m_new
    out["|m|/2^-N"] = abs(m) / 2.0 ** (-N)
    # (B) sign conditions, all sectors (vectorised over k)
    xL = -N * LN2 - 1
    ks = np.arange(N)
    xs = np.concatenate([np.linspace(xL, xL + 5, 200), np.linspace(xL + 5, -0.7, 1500)])
    worst_x, worst_top, worst_bot = -np.inf, np.inf, np.inf
    for y in np.linspace(-0.5, 0.5, 21):
        V = xs[None, :] + 1j * (y + 2 * np.pi * ks[:, None])
        gW, _ = gradW(F_all, N, R, V)
        worst_x = max(worst_x, float(np.max(gW.real)))
        if y == 0.5:
            worst_top = min(worst_top, float(np.min(gW.imag / np.exp(np.maximum(xs, -700))[None, :])))
        if y == -0.5:
            worst_bot = min(worst_bot, float(np.min(-gW.imag / np.exp(np.maximum(xs, -700))[None, :])))
    out["T max W_fx"] = worst_x
    out["top min W_fy/t"] = worst_top
    out["bot min -W_fy/t"] = worst_bot
    thv = np.linspace(0, 2 * np.pi, 721)[:-1]
    V = np.exp(1j * thv)[None, :] + 2j * np.pi * ks[:, None]
    gW, Fa = gradW(F_all, N, R, V)
    vloc = np.exp(1j * thv)[None, :]
    out["arc min <gradW,v>/N"] = float(np.min((gW * np.conj(vloc)).real) / N)
    out["arc min |F|/erel"] = float(np.min(np.abs(Fa)) / erel)  # Rouche: |g| - |h| > 0 means |F| > 0 robustly
    rd = np.linspace(0, 1, 41)
    RD, TD = np.meshgrid(rd, thv[::6], indexing="ij")
    vv = (RD * np.exp(1j * TD)).ravel()
    V = vv[None, :] + 2j * np.pi * ks[:, None]
    u = np.exp(V / N)
    F, uF1, _ = F_all(u)
    # |f'| > |z||f|  <=>  |uF1| > R^2 |u|^2 |F|   (both sides times R^N/|z|)
    out["disc min (|f'|-|z||f|)/(N R^{N-1})"] = float(np.min((np.abs(uF1) - R**2 * np.abs(u) ** 2 * np.abs(F)) / (np.abs(u) * N)))
    if not flows:
        return out
    # (C) flows: descending from p_k in v
    v = -N * LN2 + 2j * np.pi * ks.astype(complex)
    h = 0.02
    reached = -np.ones(N, int)
    left_funnel = np.zeros(N, bool)
    active = np.ones(N, bool)
    for step in range(20000):
        if not active.any():
            break
        va = v[active]

        def Fv(w):
            g, _ = gradW(F_all, N, R, w)
            return -g / np.abs(g)

        k1 = Fv(va)
        k2 = Fv(va + h / 2 * k1)
        k3 = Fv(va + h / 2 * k2)
        k4 = Fv(va + h * k3)
        va = va + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        v[active] = va
        idx = np.flatnonzero(active)
        jj = np.rint(va.imag / (2 * np.pi)).astype(int)
        loc = va - 2j * np.pi * jj
        # funnel K in local sector coordinates (for the sector the curve should be in)
        own = va - 2j * np.pi * ks[idx]
        inK = ((own.real >= xL - 1e-9) & (own.real <= -0.7) & (np.abs(own.imag) <= 0.5)) | (np.abs(own) <= 1)
        left_funnel[idx[~inK]] = True
        done = np.abs(loc) < 0.05
        reached[idx[done]] = jj[done] % N
        active[idx[done]] = False
    out["desc p_k -> a_k (all k)"] = bool(np.all(reached == ks))
    out["desc: #left funnel"] = int(left_funnel.sum())
    out["desc: #unfinished"] = int((reached < 0).sum())
    # ascending from p_k in z-coordinates
    z = (R / 2) * np.exp(2j * np.pi * ks / N)

    def gradU(zv):
        uu = zv / R
        zeta = (R / (R + 0.5)) * uu
        P0, P1, _ = P(zeta)
        a = erel * s
        Fz = uu**N - 1 + a * P0
        F1 = N * uu ** (N - 1) + a * (R / (R + 0.5)) * P1
        return np.conj(F1 / (R * Fz)) - zv

    ha = 0.05
    for _ in range(1500):
        k1 = gradU(z)
        k2 = gradU(z + ha / 2 * k1)
        k3 = gradU(z + ha / 2 * k2)
        k4 = gradU(z + ha * k3)
        z = z + ha / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    out["asc: max|end - m|/R"] = float(np.max(np.abs(z - m)) / R)
    return out


if __name__ == "__main__":
    cases = []
    for N in (100, 128):
        for R in (0.5, 1.7, math.sqrt(N) / 3):
            R1 = R + 0.5
            fam = [("const", Pert("const", N, R, 0.0)), ("const_i", Pert("const", N, R, math.pi / 2)),
                   ("tilt", Pert("mono1", N, R)), ("tilt_i", Pert("mono1", N, R, math.pi / 2)),
                   ("zN/2", Pert("mono%d" % (N // 2), N, R, math.pi / 2)), ("zN-1", Pert("mono%d" % (N - 1), N, R)),
                   ("zN", Pert("mono%d" % N, N, R))]
            for name, b in (("entr", (R / 2) / R1), ("half", (R / 2) / R1 * np.exp(1j * np.pi / N)), ("max", 0.0),
                            ("zero", R / R1)):
                for q in range(4):
                    fam.append(("bl_%s_%d" % (name, q), Pert("blaschke", N, R, q * math.pi / 2, b)))
            for q in range(3):
                fam.append(("rand%d" % q, Pert("random", N, R, deg=3 * N)))
            for name, P in fam:
                cases.append((N, R, name, P))
    print("Part 1: s = 1 (the class F_{N,R} of Proposition 5.8): direct sign conditions and flows")
    hdr = ("N", "R", "pert", "max|w|", "max<gU,z>", "|m|/2^-N", "T maxWx", "top Wy/t", "bot", "arc/N", "Rouche|F|/erel",
           "disc", "p_k->a_k", "left K", "unfin", "asc spread/R")
    print("%4s %6s %-12s %9s %9s %9s %9s %8s %8s %6s %9s %7s %6s %5s %5s %9s" % hdr)
    allok = True
    for (N, R, name, P) in cases:
        o = run(N, R, 1.0, P, name)
        ok = (o["maxdisk max|w|"] < 1 and o["maxdisk max<gradU,z>/|z|^2"] < 0 and o["|m|/2^-N"] <= 1 and o["T max W_fx"] < 0
              and o["top min W_fy/t"] > 0 and o["bot min -W_fy/t"] > 0 and o["arc min <gradW,v>/N"] > 0
              and o["disc min (|f'|-|z||f|)/(N R^{N-1})"] > 0 and o["desc p_k -> a_k (all k)"] and o["desc: #left funnel"] == 0
              and o["asc: max|end - m|/R"] < 1e-10)
        allok &= ok
        print("%4d %6.3f %-12s %9.2e %9.2e %9.2e %9.2e %8.3f %8.3f %6.3f %9.2e %7.3f %6s %5d %5d %9.1e %s" % (
            N, R, name, o["maxdisk max|w|"], o["maxdisk max<gradU,z>/|z|^2"], o["|m|/2^-N"], o["T max W_fx"],
            o["top min W_fy/t"], o["bot min -W_fy/t"], o["arc min <gradW,v>/N"], o["arc min |F|/erel"],
            o["disc min (|f'|-|z||f|)/(N R^{N-1})"], o["desc p_k -> a_k (all k)"], o["desc: #left funnel"],
            o["desc: #unfinished"], o["asc: max|end - m|/R"], "ok" if ok else "FAIL"), flush=True)
    print("Part 1 all ok:", allok, flush=True)
    print("\nPart 2: inflated perturbations s > 1 (outside Proposition 5.8): N = 100, sign conditions of the certificate")
    print("(top/bot columns are min W_fy/t on the closed sides; the certificate needs them > 0)")
    for R in (0.5, math.sqrt(100) / 3):
        R1 = R + 0.5
        fams = [("bl_half_1", Pert("blaschke", 100, R, math.pi / 2, (R / 2) / R1 * np.exp(1j * np.pi / 100))),
                ("bl_half_3", Pert("blaschke", 100, R, 3 * math.pi / 2, (R / 2) / R1 * np.exp(1j * np.pi / 100))),
                ("bl_entr_1", Pert("blaschke", 100, R, math.pi / 2, (R / 2) / R1)),
                ("tilt", Pert("mono1", 100, R))]
        for s in (1e2, 1e4, 1e5, 1e6, 1e7, 1e8):
            for name, P in fams:
                o = run(100, R, s, P, name, flows=(s <= 1e6))
                print("  R=%.3f s=%.0e %-10s top %9.3f bot %9.3f  |m|/2^-N %.2e  arc/N %.3f  p_k->a_k %s" % (
                    R, s, name, o["top min W_fy/t"], o["bot min -W_fy/t"], o["|m|/2^-N"], o["arc min <gradW,v>/N"],
                    o.get("desc p_k -> a_k (all k)", "n/a")), flush=True)
