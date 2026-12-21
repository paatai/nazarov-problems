"""Numerical sanity checks for targets/spike-lower-tail/constructor_A.md (constructor A).

Part 1 checks the elementary inequalities used in the proofs on fine grids.
Part 2 illustrates the mechanism of Theorem S(a) in the plane: a smooth stationary field G plus a plane wave
Re(A e^{i lambda_0 . x}) with |A| = t. Under the hypotheses of Lemma 3.1 (t >= 4 sup|G|, t|lambda_0| >= 4 sup|grad G|)
there is no nodal domain inside the box; for t = 0 there are many.  Illustration only, tag [numerical].

Run: OMP_NUM_THREADS=1 nice -n 10 python3 checks.py
"""
import numpy as np
from scipy import ndimage


def part1():
    out = []
    out.append(("Lemma 3.1: sqrt(15)/4 - 1/2 > 0.46", np.sqrt(15) / 4 - 0.5, np.sqrt(15) / 4 - 0.5 > 0.46))

    # Step 1 of Theorem S(e): a^2 + b^2 in [0.9, 1], |b| <= 1  =>  a^2 + (0.998|b| - 0.01)_+^2 >= 0.8
    rr = np.linspace(np.sqrt(0.9), 1.0, 401)
    th = np.linspace(0, 2 * np.pi, 20001)
    R_, T_ = np.meshgrid(rr, th)
    a, b = R_ * np.cos(T_), R_ * np.sin(T_)
    val = a ** 2 + np.maximum(0.0, 0.998 * np.abs(b) - 0.01) ** 2
    out.append(("S(e) Step 1: min a^2+(0.998|b|-0.01)_+^2 >= 0.8", val.min(), val.min() >= 0.8))

    r = np.linspace(1e-6, 1.0, 200001)
    d = 4 * np.arcsin(r / 2) - 2 * r
    out.append(("Lemma 9.1(iii): 4 arcsin(r/2) - 2r > 0 on (0,1]", d.min(), d.min() > 0))

    s = np.linspace(1.0, 10.0, 100001)
    q = (np.exp(-4 * s ** 2) - np.exp(-9 * s ** 2)) / (0.5 * np.exp(-4 * s ** 2))
    out.append(("Lemma 4.1: (e^{-4s^2}-e^{-9s^2}) / (e^{-4s^2}/2) >= 1 for s >= 1", q.min(), q.min() >= 1))

    ok = True
    for m in range(2, 8):
        x = np.linspace(1e-8, np.exp(-1.0 / m) * (1 - 1e-9), 200001)
        f = x ** m * np.log(1 / x)
        ok &= bool(np.all(np.diff(f) > 0))
    out.append(("Remark 7.1(ii): r^m log(1/r) increasing on (0, e^{-1/m}), m=2..7", float(ok), ok))

    lam = np.linspace(1.0, 1e4, 100001)
    g = ((lam + 0.01) ** 2 / lam ** 2).max()
    out.append(("(10.2): (|l|+r)^2 <= 1.03 |l|^2 for |l|>=1, r<=0.01", g, g <= 1.03))
    return out


def smooth_field(n, L, rng, corr=1.0):
    """Periodic Gaussian field on [-L, L)^2 with Gaussian spectral density (covariance ~ exp(-|x|^2/(2 corr^2)))."""
    k = 2 * np.pi * np.fft.fftfreq(n, d=2 * L / n)
    KX, KY = np.meshgrid(k, k, indexing="ij")
    spec = np.exp(-(KX ** 2 + KY ** 2) * corr ** 2 / 2)
    noise = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    f = np.fft.ifft2(np.sqrt(spec) * noise).real
    f /= f.std()
    h = 2 * L / n
    gx, gy = np.gradient(f, h)
    return f, np.sqrt(gx ** 2 + gy ** 2)


def interior_domains(F):
    cnt = 0
    for mask in (F > 0, F < 0):
        lab, nlab = ndimage.label(mask)
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
        cnt += sum(1 for j in range(1, nlab + 1) if j not in border)
    return cnt


def part2(seed=1):
    rng = np.random.default_rng(seed)
    n, L = 768, 24.0
    x = np.linspace(-L, L, n, endpoint=False)
    X, Y = np.meshgrid(x, x, indexing="ij")
    rows = []
    for lam0 in (1.0, 3.0):
        for trial in range(3):
            G, gradG = smooth_field(n, L, rng)
            supG, supgrad = np.abs(G).max(), gradG.max()
            t_lemma = max(4 * supG, 4 * supgrad / lam0)
            phase = rng.uniform(0, 2 * np.pi)
            wave = np.cos(lam0 * X + phase)
            for t in (0.0, 0.5 * t_lemma, t_lemma):
                rows.append((lam0, trial, round(supG, 2), round(supgrad, 2), round(t, 2), interior_domains(t * wave + G)))
    return rows


if __name__ == "__main__":
    print("Part 1: elementary inequalities")
    for name, v, ok in part1():
        print(f"  {'OK ' if ok else 'FAIL'} {name}: {v:.6g}")
    print("Part 2: interior nodal domains of t*cos(lambda0 x1 + phase) + G on [-24,24]^2 (grid 768^2)")
    print("  lambda0 trial sup|G| sup|gradG| t  #interior_domains   (t = max(4 sup|G|, 4 sup|gradG|/lambda0) is Lemma 3.1's threshold)")
    for row in part2():
        print("  ", *row)
