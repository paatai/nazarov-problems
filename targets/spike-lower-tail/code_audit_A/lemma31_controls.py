"""Hostile audit A (N095, spike-lower-tail): numerical tests of Lemma 3.1 of constructor_A.md, with negative controls.

f = Re(a(x) e^{i lam0 u.x}) + g(x) on the box E = (-L, L)^2.  Lemma 3.1: if on the closed box
 (i) |a| >= t, (ii) |grad a| <= t|lam0|/4, (iii) |g| <= t/4, (iv) |grad g| <= t|lam0|/4,
then no nodal component lies inside E, and |d_u f| >= 0.46 t |lam0| at every zero.

A nodal component inside the box exists iff a sign domain of f does not touch the boundary of the grid box (zero sets
here have no singular points), so we count sign domains not touching the boundary ("interior domains").

Part A: deterministic cases.  A0 satisfies (i)-(iv) with an adversarial g; A1-A4 each violate exactly one of (i)-(iv);
A5 is the case m = 1.  Part B: random cases at Lemma 3.1's threshold (random slowly varying circular amplitude, random
smooth g, random direction u), and with g inflated by factors 2, 4, 8 beyond the threshold.

Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B lemma31_controls.py
"""
import numpy as np
from scipy import ndimage

L, N = 20.0, 801
x = np.linspace(-L, L, N)
H = x[1] - x[0]
X1, X2 = np.meshgrid(x, x, indexing="ij")


def interior_domains(F):
    cnt = 0
    for mask in (F > 0, F < 0):
        lab, n = ndimage.label(mask)
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
        cnt += sum(1 for j in range(1, n + 1) if j not in border)
    return cnt


def grad(F):
    g1, g2 = np.gradient(F, H)
    return g1, g2


def hyp_ratios(a, g, t, lam0):
    """Return (min|a|/t, max|grad a|/(t lam0/4), max|g|/(t/4), max|grad g|/(t lam0/4))."""
    ar1, ar2 = grad(a.real)
    ai1, ai2 = grad(a.imag)
    grad_a = np.sqrt(ar1 ** 2 + ar2 ** 2 + ai1 ** 2 + ai2 ** 2)
    g1, g2 = grad(g)
    return (np.abs(a).min() / t, grad_a.max() / (t * lam0 / 4), np.abs(g).max() / (t / 4),
            np.sqrt(g1 ** 2 + g2 ** 2).max() / (t * lam0 / 4))


def min_du_at_zeros(f, u, t, lam0):
    """min of |d_u f| / (t lam0) over grid edges where f changes sign (linear interpolation of d_u f)."""
    f1, f2 = grad(f)
    du = u[0] * f1 + u[1] * f2
    vals = []
    for ax in (0, 1):
        s = np.sign(f)
        if ax == 0:
            ch = s[:-1, :] * s[1:, :] < 0
            fa, fb, da, db = f[:-1, :][ch], f[1:, :][ch], du[:-1, :][ch], du[1:, :][ch]
        else:
            ch = s[:, :-1] * s[:, 1:] < 0
            fa, fb, da, db = f[:, :-1][ch], f[:, 1:][ch], du[:, :-1][ch], du[:, 1:][ch]
        w = fa / (fa - fb)
        vals.append(np.abs(da + w * (db - da)))
    v = np.concatenate(vals)
    return v.min() / (t * lam0) if v.size else np.nan


def make_f(a, g, lam0, u):
    phase = lam0 * (u[0] * X1 + u[1] * X2)
    return (a * np.exp(1j * phase)).real + g


def part_a():
    rows = []
    t = 1.0
    # A0: all hypotheses hold; adversarial g = bumps of both signs at crests and troughs, scaled to the limits (iii), (iv)
    lam0, u = 1.0, (1.0, 0.0)
    a = t * (1.25 + 0.25 * np.cos(0.1 * X2)) * np.exp(0.2j * np.sin(0.1 * X1 + 0.05 * X2))
    rng = np.random.default_rng(7)
    S = np.zeros_like(X1)
    for _ in range(60):
        c = rng.uniform(-L, L, 2)
        c[0] = np.round(c[0] / np.pi) * np.pi
        S += rng.choice([-1, 1]) * np.exp(-((X1 - c[0]) ** 2 + (X2 - c[1]) ** 2) / 2.0)
    s1, s2 = grad(S)
    g = (t / 4) * S * min(1 / np.abs(S).max(), lam0 / np.sqrt(s1 ** 2 + s2 ** 2).max()) * 0.999
    f = make_f(a, g, lam0, u)
    rows.append(("A0 all of (i)-(iv) hold, adversarial g", hyp_ratios(a, g, t, lam0), interior_domains(f),
                 min_du_at_zeros(f, u, t, lam0)))
    # A1: violate (i) only: a real, vanishing on the circle |x| = 10; small constant g resolves the crossings
    lam0 = 3.0
    a = t * (X1 ** 2 + X2 ** 2 - 100.0) / 100.0 + 0j
    g = 0.1 * t * np.ones_like(X1)
    f = make_f(a, g, lam0, u)
    rows.append(("A1 violates (i) only (a vanishes on a circle)", hyp_ratios(a, g, t, lam0), interior_domains(f), np.nan))
    # A2: violate (ii) only: |a| = t, chirped phase K|x|^2 (level sets of lam0 x1 + K|x|^2 are circles)
    lam0, K = 1.0, 0.05
    a = t * np.exp(1j * K * (X1 ** 2 + X2 ** 2))
    g = np.zeros_like(X1)
    f = make_f(a, g, lam0, u)
    rows.append(("A2 violates (ii) only (phase K|x|^2)", hyp_ratios(a, g, t, lam0), interior_domains(f), np.nan))
    # A3: violate (iii) only: two broad negative bumps of height 1.5t cut the crest x1 = 0 at x2 = +-12
    lam0, w = 1.0, 4.0
    a = t * np.ones_like(X1) + 0j
    g = -1.5 * t * (np.exp(-(X1 ** 2 + (X2 - 12) ** 2) / (2 * w * w)) + np.exp(-(X1 ** 2 + (X2 + 12) ** 2) / (2 * w * w)))
    f = make_f(a, g, lam0, u)
    rows.append(("A3 violates (iii) only (|g| up to 1.5t)", hyp_ratios(a, g, t, lam0), interior_domains(f), np.nan))
    # A4: violate (iv) only: |g| <= t/4 but fast oscillation across the wave fronts, localized in x2
    lam0, K = 1.0, 12.0
    a = t * np.ones_like(X1) + 0j
    g = (t / 4) * np.cos(K * X1) * np.exp(-X2 ** 2 / 18.0)
    f = make_f(a, g, lam0, u)
    rows.append(("A4 violates (iv) only (|grad g| ~ 3t)", hyp_ratios(a, g, t, lam0), interior_domains(f), np.nan))
    # A5: m = 1: zeros of t cos(x) + g in (-L, L) are compact components
    xx = np.linspace(-L, L, 20001)
    f1 = np.cos(xx) + 0.2 * np.sin(0.3 * xx)
    nz = int(np.sum(np.sign(f1[:-1]) * np.sign(f1[1:]) < 0))
    return rows, nz


def circ_field(rng, rad, n_modes=64):
    """Circular complex Gaussian field with spectral measure uniform on the disc B(0, rad) (n_modes random atoms)."""
    r = rad * np.sqrt(rng.uniform(0, 1, n_modes))
    th = rng.uniform(0, 2 * np.pi, n_modes)
    eta = np.stack([r * np.cos(th), r * np.sin(th)], 1)
    xi = (rng.standard_normal(n_modes) + 1j * rng.standard_normal(n_modes)) / np.sqrt(2 * n_modes)
    A = np.zeros_like(X1, dtype=complex)
    for k in range(n_modes):
        A += xi[k] * np.exp(1j * (eta[k, 0] * X1 + eta[k, 1] * X2))
    return A


def smooth_real_field(rng, corr=1.0):
    k = 2 * np.pi * np.fft.fftfreq(N, d=H)
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    spec = np.exp(-(K1 ** 2 + K2 ** 2) * corr ** 2 / 2)
    noise = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    G = np.fft.ifft2(np.sqrt(spec) * noise).real
    return G / G.std()


def part_b(trials=10, seed=11):
    rng = np.random.default_rng(seed)
    out = []
    for lam0 in (1.0, 3.0):
        for tr in range(trials):
            th = rng.uniform(0, np.pi)
            u = (np.cos(th), np.sin(th))
            A0 = circ_field(rng, rad=0.02)
            while np.abs(A0).min() < 0.05 * np.abs(A0).max():
                A0 = circ_field(rng, rad=0.02)
            G0 = smooth_real_field(rng)
            g1, g2 = grad(G0)
            t = max(4 * np.abs(G0).max(), 4 * np.sqrt(g1 ** 2 + g2 ** 2).max() / lam0)
            a = t * A0 / np.abs(A0).min()
            res = []
            for infl in (1, 2, 4, 8):
                f = make_f(a, infl * G0, lam0, u)
                res.append(interior_domains(f))
            f = make_f(a, G0, lam0, u)
            r = hyp_ratios(a, G0, t, lam0)
            out.append((lam0, tr, round(float(th), 3), tuple(round(float(v), 3) for v in r),
                        round(float(min_du_at_zeros(f, u, t, lam0)), 3), res))
    return out


if __name__ == "__main__":
    rows, nz = part_a()
    print("Part A: deterministic cases, t = 1, box (-20,20)^2, grid 801^2")
    print("  ratios = (min|a|/t, max|grad a|/(t lam0/4), max|g|/(t/4), max|grad g|/(t lam0/4)); Lemma 3.1 needs >=1, <=1, <=1, <=1")
    for name, r, nd, mdu in rows:
        print(f"  {name}: ratios = ({r[0]:.3f}, {r[1]:.3f}, {r[2]:.3f}, {r[3]:.3f}); interior domains = {nd}; "
              f"min |d_u f|/(t lam0) at zeros = {mdu:.3f}")
    print(f"  A5 m = 1: zeros of cos(x) + 0.2 sin(0.3x) in (-20, 20): {nz} (each a compact component)")
    print("Part B: random amplitude (spectrum in B(0,0.02)) and random smooth g at Lemma 3.1's threshold, random direction u")
    print("  lam0 trial angle(u) ratios min|d_u f|/(t lam0) interior_domains[g x 1, x 2, x 4, x 8]")
    for row in part_b():
        print("  ", *row)
