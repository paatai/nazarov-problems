#!/usr/bin/env python3
"""Hostile audit A: grid check of the sufficient conditions of Lemmas 5.4-5.6 over N AND over intermediate radii
R in [1/2, sqrt(N)/3] (code_A checked only the two end points).  Independent implementation, log-space throughout.

For each (N, R) and each condition we print the worst ratio  (proof's perturbation bound) / (model margin),
which must be < 1, and the model margin next to the analytic lower bound used in the proof (the analytic bound must
not exceed the model value).  The perturbation bounds use exactly the proof's ingredients:
|h| <= eps, |h'| <= 2.15 eps, |h''| <= 9.21 eps on |z| <= R e^{1/N}, eps = (R/2)^N/(100N).
[numerical; evidence only — the proof itself is analytic]
Run:  nice -n 10 python3 margins_grid.py > margins_grid.txt
"""
import math

import numpy as np

C1, C2 = 2.15, 9.21
LN2 = math.log(2.0)


def check(N, R, nx=4000, ny=81, nth=4000):
    lerel = -N * LN2 - math.log(100.0 * N)  # log(eps/R^N)
    erel = math.exp(lerel) if lerel > -700 else 0.0
    out = {}
    # ---- Lemma 5.4: maximum disk |z| <= R/2 (relative to R^N) ----
    q = math.exp(-N * LN2) if N * LN2 < 700 else 0.0
    den = 1.0 - q - erel
    fp = ((N / R) * (2.0 ** (-(N - 1)) if N < 1000 else 0.0) * 1.0 + C1 * erel) / den  # |f'/f| bound (1/length)
    fpp = (N * (N - 1) * (2.0 ** (-(N - 2)) if N < 1000 else 0.0) / R**2 + C2 * erel) / den
    out["5.4 |w_f| bound (<1)"] = fpp + fp**2
    out["5.4 <gradU,z>: |f'/f|/(R/2) on |z|=R/2 (<1)"] = fp / (R / 2)
    out["5.4 |m| bound / 2^-N (<=1): 2*C1*erel/den/2^-N"] = 2 * C1 / (100.0 * N) / den
    # ---- Lemma 5.5: channel ----
    xL = -N * LN2 - 1.0
    # grid in x: dense near both ends (log-spaced distance from the ends) plus uniform
    u = np.linspace(0.0, 1.0, nx)
    xs = np.unique(np.concatenate([xL + (-0.7 - xL) * u, xL + np.expm1(np.linspace(0, math.log(60), 400)) - 0.0,
                                   -0.7 - np.expm1(np.linspace(0, math.log(30), 400)) + 0.0]))
    xs = xs[(xs >= xL) & (xs <= -0.7)]
    ys = np.linspace(-0.5, 0.5, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    z = R * np.exp(X / N)  # |z|
    t = np.exp(np.maximum(X, -700.0))
    t = np.where(X < -700.0, 0.0, t)
    ev = t * np.exp(1j * Y)
    em1 = np.abs(ev - 1.0)
    Pi_abs = N * t / em1
    Wgx = -N * t * (np.cos(Y) - t) / em1**2 - z**2
    Eb = (z * C1 * erel + erel * Pi_abs) / (em1 - erel)
    out["5.5 x: max Eb/(-W_gx) (<1)"] = float(np.max(Eb / (-Wgx)))
    out["5.5 x: min (-W_gx) (model; proof uses >= 0.06)"] = float(np.min(-Wgx))
    # top side y = 1/2: ratio Eb/W_gy computed with eps/t in log space
    x1 = xs
    z1 = R * np.exp(x1 / N)
    tt = np.where(x1 < -700, 0.0, np.exp(np.maximum(x1, -700.0)))
    em1t = np.abs(tt * np.exp(0.5j) - 1.0)
    erel_over_t = np.exp(lerel - x1)  # <= e/(100N) on the channel
    # Eb/W_gy = [(z C1 erel + erel N t/em1)/(em1-erel)] / [N t sin(1/2)/em1^2]
    ratio_top = (z1 * C1 * erel_over_t / N + erel / em1t) * em1t**2 / ((em1t - erel) * math.sin(0.5))
    out["5.5 top: max Eb/W_gy (<1)"] = float(np.max(ratio_top))
    out["5.5 top: min W_gy/(N t) (model; proof uses 0.214)"] = float(np.min(math.sin(0.5) / em1t**2))
    out["5.5 top: max |E|bound/t (proof: <= 0.005)"] = float(np.max((z1 * C1 * erel_over_t + erel * N / em1t) / (em1t - erel)))
    # ---- Lemma 5.6: disc |v| <= 1 ----
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    v = np.exp(1j * th)
    beta = v / (1 - np.exp(-v))
    zz = R * np.exp(v.real / N)
    em1d = np.abs(np.exp(v) - 1)
    arc = N * beta.real - zz**2 * v.real
    Ebd = (zz * C1 * erel + erel * N * np.abs(beta)) / (em1d - erel)
    out["5.6 arc: min <grad W_g,v>/N (model; proof uses 0.30)"] = float(np.min(arc) / N)
    out["5.6 arc: max Eb/<grad W_g,v> (<1)"] = float(np.max(Ebd / arc))
    out["5.6 arc: max |z|^2/N (proof: <= 0.1134)"] = float(np.max(zz**2) / N)
    rr = np.linspace(0, 1, 201)
    RR, TH = np.meshgrid(rr, th[::8], indexing="ij")
    vv = RR * np.exp(1j * TH)
    zd = R * np.exp(vv.real / N)
    g_rel = np.abs(np.exp(vv) - 1)  # |g|/R^N
    gp_rel = (N / R) * np.exp(vv.real * (N - 1) / N)  # |g'|/R^N
    crit = zd * (g_rel + erel) / (gp_rel - C1 * erel)
    out["5.6 crit: max |z||f| / |f'| bound (<1)"] = float(np.max(crit))
    out["5.6 crit: max |z||g|/(N R^{N-1}) (proof: <= 0.1929 incl. eps)"] = float(np.max(zd * g_rel * R / N))
    return out


if __name__ == "__main__":
    Ns = [100, 101, 102, 103, 110, 128, 150, 200, 300, 500, 1000, 3000, 10000, 100000]
    worst = {}
    for N in Ns:
        Rmax = math.sqrt(N) / 3
        Rs = sorted(set([0.5, 0.75, 1.0, 1.5, 2.0, Rmax / 2, 0.9 * Rmax, Rmax] + list(np.geomspace(0.5, Rmax, 6))))
        Rs = [r for r in Rs if 0.5 <= r <= Rmax + 1e-12]
        for R in Rs:
            res = check(N, R, nx=2000 if N < 10000 else 800)
            for k, val in res.items():
                key = k
                lim_lt1 = "(<1)" in k or "(<=1)" in k
                if key not in worst:
                    worst[key] = (val, N, R)
                else:
                    if lim_lt1 or "max" in k:
                        if val > worst[key][0]:
                            worst[key] = (val, N, R)
                    else:
                        if val < worst[key][0]:
                            worst[key] = (val, N, R)
        print("N = %6d: %d radii checked, R in [%.3f, %.3f]" % (N, len(Rs), Rs[0], Rs[-1]), flush=True)
    print("\nWorst case over all (N, R) checked  [value, N, R]:")
    for k, (val, N, R) in worst.items():
        print("  %-62s %.6g   (N=%d, R=%.4f)" % (k, val, N, R))
