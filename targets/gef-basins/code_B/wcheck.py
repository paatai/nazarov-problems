"""Test property (*): along each descending separatrix delta of a saddle s,
   W_s(z) = U(z) + |z-s|^2/2 < U(s).
If (*) holds for both separatrices of s they end in different components of {W_s < U(s)}
(max-modulus lemma), hence at different zeros.  Exploration only."""
import sys
import numpy as np
from fastms import Field, gef, crit_points, zeros_of


def trace_path(F, z0, zeros, ds=0.004, nmax=20000, rz=0.01, dtmax=0.25):
    z = complex(z0)
    pts = [z]
    for _ in range(nmax):
        G = F.grad(np.array([z]))[0]
        dt = min(ds / max(abs(G), 1e-300), dtmax)
        v = lambda q: -F.grad(np.array([q]))[0]
        k1 = v(z); k2 = v(z + 0.5 * dt * k1); k3 = v(z + 0.5 * dt * k2); k4 = v(z + dt * k3)
        z = z + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        pts.append(z)
        if len(zeros) and np.min(np.abs(zeros - z)) < rz:
            return np.array(pts), int(np.argmin(np.abs(zeros - z)))
        if abs(z) > 8:
            return np.array(pts), -1
    return np.array(pts), -2


if __name__ == "__main__":
    s0, n = int(sys.argv[1]), int(sys.argv[2])
    viol = 0; tot = 0; worst = []
    for seed in range(s0, s0 + n):
        rng = np.random.default_rng(seed)
        F = Field(gef(150, rng))
        crit, Lp = crit_points(F, 3.0, h=0.08)
        zer = zeros_of(F, 5.0)
        for s, w in zip(crit, Lp):
            if abs(w) <= 1:
                continue
            al = np.angle(w)
            desc = 1j * np.exp(-0.5j * al)
            Us = F.U(np.array([s]))[0]
            ends = []
            for sg in (1, -1):
                pts, e = trace_path(F, s + sg * 1e-6 * desc, zer)
                W = F.U(pts[5:]) + 0.5 * np.abs(pts[5:] - s) ** 2 - Us
                m = np.max(W)
                tot += 1
                ends.append(e)
                if m >= 0:
                    viol += 1
                worst.append(m)
        print("seed", seed, "violations", viol, "of", tot, flush=True)
    worst = np.array(worst)
    print("RESULT", s0, n, "viol", viol, "tot", tot, "quantiles of max(W_s-U(s)) along delta:",
          np.round(np.quantile(worst, [0.5, 0.9, 0.99, 1.0]), 4), flush=True)
