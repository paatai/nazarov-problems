# Curated by Paata Ivanisvili
# Test 4c: does the minimum of H_A/N_6 (A=(2-y)^4) decrease with the length of the sequence?  amp ~ 0.1.
import numpy as np
from test4b_claimF import run
if __name__ == '__main__':
    amp = 0.1; kap = np.sqrt(amp) / 2
    rng = np.random.default_rng(8)
    for L in (14, 28, 56, 90):
        M = 2 * int(L / kap)
        j = np.arange(M) - M / 2
        best = 9; arg = None
        for tr in range(6):
            x0 = np.zeros(M)
            ns = 1 + rng.integers(1, 2 + int(L / 8))
            for _ in range(ns):
                k0 = kap * rng.uniform(0.5, 1.0); c = rng.uniform(-0.6, 0.6) * M / 2
                x0 += (2 * k0) ** 2 / np.cosh(k0 * (j - c)) ** 2
            x0 = np.clip(x0, 0, 1.2 * amp)
            v0, v, x = run(M, x0, kap, 1.3 * amp, 4000)
            if v < best:
                best, arg = v, x
        l6 = np.sum(arg ** 6); n4 = np.sum(np.diff(np.concatenate([np.zeros(4), arg, np.zeros(4)]), 4) ** 2)
        print(f"M={M} ({2*L} soliton widths): min ratio {best:.5f}; l6 part {l6/(l6+n4):.3f}; sup {np.max(np.abs(arg)):.3f}, effective support {np.sum(np.abs(arg)>0.05*np.max(np.abs(arg)))}", flush=True)
        np.save(f'/tmp/audit/min4c_{L}.npy', arg)
