# Curated by Paata Ivanisvili
"""Lemma 3.1 with exact integration in the azimuth (evidence only).

For |z_0| <= tau <= 1:  mass(z_0,tau) = int b(t) P_chi{ |t z_0 + sqrt(1-t^2) sqrt(1-z_0^2) cos chi| <= tau } dt/2.
The proof gives mass >= tau * c_b,  c_b = (2/pi) int b(t) (1-|t|) dt/2.  We minimize mass/(c_b tau) over (z_0,tau).
"""
import numpy as np

K = {"b=1": (0.0, 1.0), "|t|>0.95": (0.95, 1.0), "|t|>0.999": (0.999, 1.0), "|t|<0.05": (0.0, 0.05), "|t|<0.001": (0.0, 0.001), "0.5<|t|<0.55": (0.5, 0.55)}
for name, (lo, hi) in K.items():
    m = 4000
    x = lo + (hi - lo) * (np.arange(m) + 0.5) / m        # |t|; b = const on [lo,hi], normalized: mean over |t| uniform there
    cb = 2 / np.pi * np.mean(1 - x)
    worst = (9e9, None)
    for tau in 10.0 ** np.linspace(-6, 0, 49):
        for f in np.concatenate([np.linspace(0, 1, 21), 1 - 10.0 ** np.linspace(-8, -1.5, 14)]):
            z0 = f * tau
            A = np.sqrt((1 - x) * (1 + x)) * np.sqrt((1 - z0) * (1 + z0))
            with np.errstate(divide="ignore", invalid="ignore"):
                a1 = np.arccos(np.clip((tau - x * z0) / A, -1, 1))
                a2 = np.arccos(np.clip((-tau - x * z0) / A, -1, 1))
            p = np.where(A > 0, (a2 - a1) / np.pi, 1.0)
            r = p.mean() / tau
            if r < worst[0]:
                worst = (r, (tau, f))
    print(f"{name:14s} c_b (from the proof) = {cb:.3e}   min mass/tau = {worst[0]:.3e} at (tau, z0/tau) = ({worst[1][0]:.1e}, {worst[1][1]:.8f})   ratio {worst[0]/cb:.3f}", flush=True)
