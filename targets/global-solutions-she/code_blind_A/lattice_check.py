# Curated by Paata Ivanisvili
"""Numerical illustration (evidence only, not used in any proof) of P1 on a lattice analogue.

Model: u_{t+1}(y) = exp(beta*w_{t+1}(y) - beta^2/2) * (1/6) * sum_{|e|=1} u_t(y+e) on the torus (Z/N)^3,
w i.i.d. standard Gaussian.  In the L2 region the lattice analogues of P1 predict that for two data
f_i = exp(-b.x - Psi_i) with sublinear Psi_i the differences
    Delta(t) = [ln u_1(e,t) - ln u_1(0,t)] - [ln u_2(e,t) - ln u_2(0,t)]
tend to 0, whereas for data with different slopes they do not.

A slope b is removed by the exponential tilt u(x) = exp(-b.x) v(x), so that v is computed on the torus with the
tilted walk (the wrap-around only affects Psi, which is evaluated with the torus distance; t <= N/2 is used).

The L2 condition: exp(beta^2) - 1 < 1/G, G = expected number of returns of the difference walk
(for the simple random walk on Z^3: G = 0.5164, so beta^2 < ln(1+1/0.5164) = 1.077).
"""
import sys
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 96
T = N // 2
BETA = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
SEEDS = int(sys.argv[3]) if len(sys.argv) > 3 else 6
SHIFTS = 12  # number of centres of Psi per environment (nearly independent samples)

ax = np.arange(N) - N // 2
X = np.stack(np.meshgrid(ax, ax, ax, indexing="ij"), axis=0).astype(np.float64)


def dist_from(c):
    d = [np.minimum(np.abs(X[i] - c[i]), N - np.abs(X[i] - c[i])) for i in range(3)]
    return np.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2)


def step(v, w, b):
    out = np.zeros_like(v)
    for i in range(3):
        out += np.exp(-b[i]) * np.roll(v, -1, axis=i) + np.exp(b[i]) * np.roll(v, 1, axis=i)
    out /= 2.0 * np.sum(np.cosh(b))
    return out * w


def main():
    b = np.zeros(3)
    b2 = np.array([0.3, 0.0, 0.0])
    rng0 = np.random.default_rng(1)
    rec = {}
    times = [t for t in (4, 8, 16, 32, 48, 64) if t <= T]
    for seed in range(SEEDS):
        rng = np.random.default_rng(1000 + seed)
        centres = rng0.integers(-N // 2, N // 2, size=(SHIFTS, 3))
        # names -> (list of fields, slope)
        base = np.ones((N, N, N))
        fields = {("flat", 0): (base.copy(), b)}
        for k, c in enumerate(centres):
            r = dist_from(c)
            fields[("psi=+r^0.5", k)] = (np.exp(-(r ** 0.5)), b)
            fields[("psi=-r^0.5", k)] = (np.exp(r ** 0.5), b)
            fields[("psi=+r^0.8", k)] = (np.exp(-(r ** 0.8)), b)
        fields[("slope", 0)] = (base.copy(), b2)
        for t in range(1, T + 1):
            w = np.exp(BETA * rng.standard_normal((N, N, N)) - BETA ** 2 / 2)
            for key in fields:
                v, bb = fields[key]
                v = step(v, w, bb)
                v /= v.mean()
                fields[key] = (v, bb)
            if t in times:
                flat = np.log(fields[("flat", 0)][0])
                for key in fields:
                    if key[0] == "flat":
                        continue
                    lv = np.log(fields[key][0])
                    if key[0] == "slope":
                        pts = centres
                    else:
                        pts = centres[key[1]][None, :]
                    for c in pts:
                        i0 = tuple((c + N // 2) % N)
                        i1 = tuple((c + N // 2 + np.array([2, 0, 0])) % N)
                        d = (lv[i1] - lv[i0]) - (flat[i1] - flat[i0])
                        rec.setdefault((key[0], t), []).append(d)
        print("seed", seed, "done", flush=True)
    print(f"N={N} beta={BETA} seeds={SEEDS} samples per entry={SEEDS*SHIFTS}")
    names = ["psi=+r^0.5", "psi=-r^0.5", "psi=+r^0.8", "slope"]
    print("median |Delta(t)| (and 90% quantile); y = 2e_1; 'slope': data with slope 0.3 e_1 (tilt removed) vs flat")
    print("t".rjust(4), *[n.rjust(22) for n in names])
    for t in times:
        row = []
        for n in names:
            a = np.abs(np.array(rec[(n, t)]))
            row.append(f"{np.median(a):.4f} ({np.quantile(a, 0.9):.4f})".rjust(22))
        print(str(t).rjust(4), *row)


if __name__ == "__main__":
    main()
