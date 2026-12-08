"""Hostile-audit numerics for constructor_A.md, Lemma 3.2 with E != T (evidence only, not proof).

phi = B_K * O_C, B_K the truncated lacunary product (s_k = 1 - 1/k^2), O_C the outer function with |O_C| = 1 on
C = T minus three gaps and |O_C| = 1/2 on the gaps.  Then E = C (m(C) ~ 0.666), phi(0) != 0, and
|phi(z)| <= |B_K(z)| < |z| on the annulus r0 = 0.8 < |z| < 1 (see lowner_sharp.py part A), so Lemma 3.2 applies.
On each arc of C, arg psi is strictly increasing and winds infinitely often near the endpoints
(d/dt arg O_C ~ (log 2/pi)/|t - endpoint|).  Sharp Loewner inequality tested:

    sum_{t_j in C, psi(t_j) = e^{i theta}} P_A(z0, t_j) / F'(t_j)  <=  P_D(psi(z0), e^{i theta}).

log O_C(z) = -log 2 * sum_gaps [ (b-a)/(2 pi) - (i/pi) (log(1 - z e^{-ib}) - log(1 - z e^{-ia})) ].
Run: OMP_NUM_THREADS=1 python3 lowner_noninner.py
"""
import numpy as np
from lowner_sharp import F_lac, B_lac, P_annulus_fast, P_disc

TWO_PI = 2 * np.pi
GAPS = [(0.3, 0.9), (2.0, 2.4), (4.0, 5.1)]
ARCS = [(0.9, 2.0), (2.4, 4.0), (5.1, TWO_PI + 0.3)]
L2 = np.log(2.0)


def logO(z):
    out = np.zeros_like(z, dtype=complex)
    for a, b in GAPS:
        out += (b - a) / TWO_PI - (1j / np.pi) * (np.log(1 - z * np.exp(-1j * b)) - np.log(1 - z * np.exp(-1j * a)))
    return -L2 * out


def F_arc(t, K):
    """Lift of arg psi on an arc of C (continuous there) and its derivative."""
    Fb, dFb = F_lac(t, K)
    lo = logO(np.exp(1j * t))
    dO = np.zeros_like(t)
    for a, b in GAPS:
        dO += (L2 / (2 * np.pi)) * (1 / np.tan((t - b) / 2) - 1 / np.tan((t - a) / 2))
    return Fb + lo.imag, dFb + dO, lo.real


def preimages(K, thetas):
    """All t in C (minus 1e-11-neighbourhoods of the endpoints) with arg psi(t) = theta mod 2 pi."""
    out = []
    maxres, max_logmod = 0.0, 0.0
    for (al, be) in ARCS:
        p = np.linspace(6, 11, 2000)
        core = np.linspace(al + 1e-6, be - 1e-6, int((be - al) * 2e6))
        tg = np.unique(np.concatenate([al + 10.0 ** (-p), core, be - 10.0 ** (-p)]))
        Fg, dFg, lm = F_arc(tg, K)
        max_logmod = max(max_logmod, np.abs(lm[(tg - al > 1e-9) & (be - tg > 1e-9)]).max())
        assert np.all(np.diff(Fg) > 0) and dFg.min() > 0
        lo, hi = Fg[0], Fg[-1]
        j0 = int(np.floor((lo - thetas.max()) / TWO_PI))
        j1 = int(np.ceil((hi - thetas.min()) / TWO_PI))
        V = thetas[:, None] + TWO_PI * np.arange(j0, j1 + 1)[None, :]
        mask = (V > lo) & (V < hi)
        Vc = np.clip(V, lo, hi - 1e-12)
        idx = np.clip(np.searchsorted(Fg, Vc) - 1, 0, len(tg) - 2)
        tl, tr = tg[idx], tg[idx + 1]
        t = tl + (Vc - Fg[idx]) * (tr - tl) / (Fg[idx + 1] - Fg[idx])
        for _ in range(6):
            Fv, dFv, _ = F_arc(t, K)
            t = np.clip(t - (Fv - Vc) / dFv, tl, tr)
        Fv, dFv, _ = F_arc(t, K)
        maxres = max(maxres, np.max(np.abs(np.where(mask, Fv - V, 0))))
        out.append((t, dFv, mask))
    return out, maxres, max_logmod


def main():
    r0 = 0.8
    thetas = np.linspace(0, TWO_PI, 720, endpoint=False)
    for K in (4, 6, 8):
        pre, maxres, max_logmod = preimages(K, thetas)
        rho = sum(np.sum(np.where(mask, 1.0 / dF, 0.0), axis=1) for (t, dF, mask) in pre)
        print(f"K={K}: Newton res={maxres:.1e}, max|log|O_C|| on C (1e-9 away from endpoints)={max_logmod:.1e}, "
              f"mass of psi_*(m|_C)={rho.mean():.6f} (m(C)={1 - 2.1 / TWO_PI:.6f}), density max={rho.max():.3f}")
        for z0 in (0.9, 0.9 * np.exp(1.4j), 0.88 * np.exp(3.0j), 0.9 * np.exp(5.5j)):
            c = B_lac(np.array([z0]), K)[0] * np.exp(logO(np.array([z0]))[0]) / z0
            rho_w = np.zeros_like(thetas)
            for (t, dF, mask) in pre:
                PA = P_annulus_fast(z0, t.ravel(), r0).reshape(t.shape)
                rho_w += np.sum(np.where(mask, PA / dF, 0.0), axis=1)
            ratio = np.max(rho_w / P_disc(c, thetas))
            print(f"   z0={z0:.3f} |psi(z0)|={abs(c):.3f}: max rho_z0/P_D = {ratio:.4f} (<=1 predicted)")


if __name__ == "__main__":
    main()
