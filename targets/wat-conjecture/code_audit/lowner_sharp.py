"""Hostile-audit numerics for constructor_A.md, Lemma 3.2 (evidence only, not proof).

Sharp form of the local Loewner inequality on an annulus A = {r0 < |z| < 1}.
If |phi(z)| < |z| on A, then psi = phi/z maps A into the disc and, for every Borel set S of the circle,

    omega_A(z0, {zeta in T : psi(zeta) in S}) <= omega_D(psi(z0), S).

In density form (psi monotone on T, preimages t_j(theta)):

    rho_{z0}(theta) := sum_j P_A(z0, t_j) / F'(t_j)  <=  P_D(psi(z0), e^{i theta}),

where F(t) = arg psi(e^{it}) (continuous lift), P_A(z0, .) is the density of harmonic measure of A on the outer circle
(w.r.t. dt/2pi) and P_D is the Poisson kernel of the disc.  The constructor's (weaker) bound is
rho(theta) <= C := (1+|psi(z0)|) / ((1-|psi(z0)|) * min_t P_A(z0,t)), where rho = exact density of psi_* m.

(A) annulus on which |G(z)| < |z|, G = M_{s2}(z^4) M_{s3}(z^8) M_{s4}(z^16) (constructor's Remark 6.1);
    by the maximum principle for the subharmonic function log|G| - log|z| it suffices that max_{|z|=r0} |G| < r0.
(B) truncated lacunary products B_K, K = 4..12: exact density of psi_* m (monotone inverse + Newton),
    sharp inequality above, constructor's constant C.
(C) negative control: automorphism phi(z) = (a - z)/(1 - a z), for which |phi(z)| < |z| FAILS on part of the annulus;
    the density inequality must then be able to fail.

Run: OMP_NUM_THREADS=1 python3 lowner_sharp.py
"""
import numpy as np

TWO_PI = 2 * np.pi


def lac_params(K):
    ks = np.arange(2, K + 1)
    return ks, 2.0 ** ks, 1.0 - 1.0 / ks ** 2


def B_lac(z, K):
    ks, Ns, ss = lac_params(K)
    out = np.ones_like(z, dtype=complex)
    for N, s in zip(Ns, ss):
        w = z ** int(N)
        out *= (s - w) / (1 - s * w)
    return out


def F_lac(t, K):
    """Continuous lift of arg psi(e^{it}) and its derivative |B'(e^{it})| - 1."""
    ks, Ns, ss = lac_params(K)
    F = -t.copy()
    dF = -np.ones_like(t)
    for N, s in zip(Ns, ss):
        tau = N * t
        F += np.pi + tau + 2 * np.arctan(s * np.sin(tau) / (1 - s * np.cos(tau)))
        dF += N * (1 - s * s) / (1 - 2 * s * np.cos(tau) + s * s)
    return F, dF


def P_annulus(z0, t, r0, nmax=None):
    """Density (w.r.t. dt/2pi) of harmonic measure of {r0<|z|<1} at z0, restricted to the outer circle."""
    s, alpha = abs(z0), np.angle(z0)
    if nmax is None:
        nmax = int(np.ceil(40 / -np.log(s))) + 5
    L = np.log(s / r0) / np.log(1 / r0)
    out = np.full_like(t, L)
    for n in range(1, nmax + 1):
        wn = (s ** n - r0 ** (2 * n) * s ** (-n)) / (1 - r0 ** (2 * n))
        out += 2 * wn * np.cos(n * (t - alpha))
    return out


def P_annulus_fast(z0, t, r0, ngrid=1 << 16):
    """Same as P_annulus, by periodic linear interpolation from a fine grid in t - arg z0."""
    ug = np.arange(ngrid + 1) * (TWO_PI / ngrid)
    Pg = P_annulus(abs(z0) + 0j, ug, r0)
    return np.interp(np.mod(t - np.angle(z0), TWO_PI), ug, Pg)


def P_disc(c, theta):
    return (1 - abs(c) ** 2) / np.abs(np.exp(1j * theta) - c) ** 2


def monotone_preimages(Ffun, thetas, M=1 << 21, newton=4):
    """All t in [0,2pi) with F(t) = theta (mod 2pi) for strictly increasing F; returns (t, dF) arrays [n_theta, deg]."""
    tg = np.arange(M + 1) * (TWO_PI / M)
    Fg, dFg = Ffun(tg)
    assert np.all(np.diff(Fg) > 0), "F not monotone"
    F0, F1 = Fg[0], Fg[-1]
    deg = int(round((F1 - F0) / TWO_PI))
    th0 = F0 + np.mod(thetas - F0, TWO_PI)
    V = th0[:, None] + TWO_PI * np.arange(deg)[None, :]
    t = np.interp(V, Fg, tg)
    for _ in range(newton):
        Fv, dFv = Ffun(t)
        t = t - (Fv - V) / dFv
    Fv, dFv = Ffun(t)
    return t, dFv, np.max(np.abs(Fv - V)), deg


def part_A():
    print("== (A) annulus where |G(z)| < |z|, G = M_{3/4}(z^4) M_{8/9}(z^8) M_{15/16}(z^16) ==")
    t = np.linspace(0, TWO_PI, 1 << 16, endpoint=False)
    ok = []
    for r0 in np.arange(0.80, 0.9995, 0.0025):
        mx = np.max(np.abs(B_lac(r0 * np.exp(1j * t), 4)))
        ok.append((r0, mx < r0, mx))
    good = [r for r, g, _ in ok if g]
    # the admissible set of r0 should be an interval up to 1
    first_good = None
    for r0, g, mx in ok:
        if g and first_good is None:
            first_good = r0
        if first_good is not None and not g:
            print("  WARNING: admissible r0 set is not an interval near", r0)
    print(f"  smallest grid r0 with max_|z|=r0 |G| < r0: {first_good:.4f} "
          f"(max|G| there = {[mx for r, g, mx in ok if r == first_good][0]:.5f})")
    return first_good


def part_B(r0):
    print(f"== (B) lacunary B_K on annulus r0 = {r0:.4f}: exact density and sharp Loewner inequality ==")
    thetas = np.linspace(0, TWO_PI, 1024, endpoint=False)
    for K in (4, 5, 6, 8, 10, 12):
        Ffun = lambda tt, K=K: F_lac(tt, K)
        t, dF, res, deg = monotone_preimages(Ffun, thetas, M=1 << 20 if K <= 10 else 1 << 22)
        rho = np.sum(1.0 / dF, axis=1)
        mass = rho.mean()
        worst_ratio, worst_local = 0.0, 0.0
        for s in (0.5 * (1 + r0), 0.25 * (1 + 3 * r0)):
            for alpha in (0.0, 0.7, 2.1, 4.0):
                z0 = s * np.exp(1j * alpha)
                c = B_lac(np.array([z0]), K)[0] / z0
                PA = P_annulus_fast(z0, t.ravel(), r0).reshape(t.shape)
                rho_w = np.sum(PA / dF, axis=1)
                ratio = np.max(rho_w / P_disc(c, thetas))
                worst_ratio = max(worst_ratio, ratio)
                # constructor's bound localized to the arc I' = {|t - alpha| <= pi/8}:
                # density of psi_*(m|_{I'}) <= C(I') = (1+|c|)/((1-|c|) min_{I'} P_A(z0,.))
                tt = alpha + np.linspace(-np.pi / 8, np.pi / 8, 2049)
                cmin = P_annulus_fast(z0, tt, r0).min()
                C = (1 + abs(c)) / ((1 - abs(c)) * cmin)
                inarc = np.abs(np.angle(np.exp(1j * (t - alpha)))) <= np.pi / 8
                rho_arc = np.sum(np.where(inarc, 1.0 / dF, 0.0), axis=1)
                worst_local = max(worst_local, rho_arc.max() / C)
        print(f"  K={K:2d} deg psi={deg:5d} Newton residual={res:.1e} mass={mass:.6f} "
              f"density max={rho.max():.4f} min={rho.min():.4f} | max_theta rho_z0/P_D(psi(z0)) = {worst_ratio:.4f} "
              f"(<=1 predicted) | max [density of psi_*(m|I')]/C(I') = {worst_local:.4f} (<=1 predicted)")


def part_C():
    print("== (C) negative control: automorphism phi=(a-z)/(1-az), annulus where |phi|<|z| fails near z=-1 ==")
    a = 0.5
    r0 = 0.9
    t = np.linspace(0, TWO_PI, 1 << 22, endpoint=False)
    F = np.pi + 2 * np.arctan(a * np.sin(t) / (1 - a * np.cos(t)))
    zt = np.exp(1j * t)
    rr = r0 + 1e-9
    mx_ratio = np.max(np.abs((a - rr * zt) / (1 - a * rr * zt)) / rr)
    print(f"  max over |z|=r0 of |phi(z)|/|z| = {mx_ratio:.4f} (> 1 means the hypothesis of Lemma 3.2 fails on A)")
    bins = 720
    for z0 in (0.95, 0.95 * np.exp(0.5j), 0.95 * np.exp(1.0j)):
        c = (a - z0) / (1 - a * z0) / z0
        PA = P_annulus_fast(z0, t, r0)
        h, edges = np.histogram(np.mod(F, TWO_PI), bins=bins, range=(0, TWO_PI), weights=PA)
        dens = h / (len(t) / bins)
        mid = 0.5 * (edges[1:] + edges[:-1])
        ratio = dens / P_disc(c, mid)
        print(f"  z0={z0:.3f}: |psi(z0)|={abs(c):.4f}, max_theta [psi_*(omega_A) density]/P_D(psi(z0)) = {ratio.max():.3f}")


if __name__ == "__main__":
    r0 = part_A()
    part_B(r0)
    part_C()
