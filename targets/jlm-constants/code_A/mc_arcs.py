"""Monte Carlo evidence (not proof).

Sample the GEF f(z) = sum zeta_k z^k / sqrt(k!) on the circle |z| = R via an FFT of the normalised coefficients
c_k = zeta_k R^k e^{-R^2/2} / sqrt(k!), unwrap arg f along the circle (with local refinement where a phase step is
large, i.e. where a zero is close to the circle), and record
  * n(R) = winding number,
  * delta(f, I) = Delta_I arg f - |I| R for arcs I of length L (disjoint arcs tiling most of the circle).
Compares Var n(R) / R with c_1 = zeta(3/2)/(4 sqrt pi) and Var delta(f, I_L) / L with 2 pi c_1 (variance per unit length of
2 pi (n(R) - R^2) along the circle), and prints standardised third/fourth cumulants of n(R).
"""
import sys
import numpy as np
from scipy.special import gammaln, zeta

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 12345)
c1 = zeta(1.5) / (4 * np.sqrt(np.pi))


def sample_phase(R, M, kmax):
    k = np.arange(kmax + 1)
    logmod = k * np.log(R) - 0.5 * gammaln(k + 1) - R * R / 2
    z = (rng.standard_normal(kmax + 1) + 1j * rng.standard_normal(kmax + 1)) / np.sqrt(2)
    c = z * np.exp(logmod)
    buf = np.zeros(M, dtype=complex)
    buf[: kmax + 1] = c
    g = np.fft.ifft(buf) * M  # g[m] = sum_k c_k e^{2 pi i k m / M}
    steps = np.angle(g[np.r_[1:M, 0]] / g)
    bad = np.nonzero(np.abs(steps) > 0.5)[0]
    for m in bad:  # refine the interval [theta_m, theta_{m+1}] by direct evaluation
        steps[m] = refine(c, k, 2 * np.pi * m / M, 2 * np.pi / M, depth=0)
    phase = np.concatenate([[0.0], np.cumsum(steps)])  # phase[m] = arg g(theta_m) - arg g(0), m = 0..M
    return phase


def refine(c, k, t0, h, depth):
    sub = 512
    t = t0 + h * np.arange(sub + 1) / sub
    vals = np.exp(1j * np.outer(t, k)) @ c
    st = np.angle(vals[1:] / vals[:-1])
    if depth < 2:
        for i in np.nonzero(np.abs(st) > 0.5)[0]:
            st[i] = refine(c, k, t[i], h / sub, depth + 1)
    return st.sum()


def run(R, nsamp, Ls):
    kmax = int(R * R + 12 * R + 60)
    M = 1 << int(np.ceil(np.log2(400 * R * R)))
    ns, arcs = [], {L: [] for L in Ls}
    for _ in range(nsamp):
        ph = sample_phase(R, M, kmax)
        wind = ph[-1] / (2 * np.pi)
        ns.append(np.rint(wind))
        for L in Ls:
            nL = int(round(M * L / (2 * np.pi * R)))
            Lp = 2 * np.pi * R * nL / M
            starts = np.arange(0, M - nL + 1, nL)
            d = ph[starts + nL] - ph[starts] - Lp * R
            arcs[L].append((Lp, d))
    ns = np.array(ns)
    x = ns - R * R
    m2 = np.var(x)
    k3 = np.mean((x - x.mean()) ** 3) / m2**1.5
    k4 = np.mean((x - x.mean()) ** 4) / m2**2 - 3
    print(f"R={R}: samples={nsamp}, M={M}, mean(n-R^2)={x.mean():+.4f} (se {x.std()/np.sqrt(nsamp):.4f}), "
          f"Var n/R={m2/R:.4f} (c1={c1:.4f}), skew={k3:+.4f}, exkurt={k4:+.4f}")
    for L in Ls:
        Lp = arcs[L][0][0]
        d = np.concatenate([a[1] for a in arcs[L]])
        # each sample gives several disjoint arcs; they are weakly dependent, which does not bias the variance estimate
        v = np.mean(d**2)
        k4a = np.mean(d**4) - 3 * v**2
        print(f"   L={Lp:7.3f}: mean delta={d.mean():+.4f}, Var delta/L={v/Lp:.4f} (2 pi c1={2*np.pi*c1:.4f}), "
              f"4th cumulant/L={k4a/Lp:+.4f}")


if __name__ == "__main__":
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    for R in [8.0, 16.0, 24.0]:
        run(R, nsamp, [1.0, 2.0, 4.0, 8.0, 16.0, 32.0])
