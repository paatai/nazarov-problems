"""Evidence for Lemma C (crossing lemma) and for the Klein form of U_c, computed on the CONFIGURATION sphere
with the paper's field X_A = -P_x sum (x - a_i)/|x - a_i|^2 (independent of flow_w.U).

Upper half-space model: c = (zc, t), configuration a_k = (zeta_k - zc)/t in the standard chart, phi_c(w) = (w - zc)/t.
Prediction (Lemma C): at a non-zero point w of a mirror circle with Klein normal n, the flow crosses to the side
{xi . n has the sign of -(c . n)}, and the normal component never vanishes.
"""
import numpy as np
from flow_w import W, Z, ZETA, U, uhs_to_klein, klein_to_uhs, in_K

rng = np.random.default_rng(11)


def chart_to_s2(z):
    r2 = abs(z) ** 2
    return np.array([2 * z.real, 2 * z.imag, r2 - 1]) / (r2 + 1)


def s2_to_chart(x):
    return (x[0] + 1j * x[1]) / (1 - x[2])


def XA(x, A):
    g = np.zeros(3)
    for a in A:
        d = x - a
        g += d / (d @ d)
    g = g - (g @ x) * x
    return -g


def UA(x, A):
    return sum(np.log(np.linalg.norm(x - a)) for a in A)


# mirror circles: (Klein normal n, parametrisation of the circle in w, w-plane normal pointing to the side n.xi > 0)
circles = [
    ('R-hat', np.array([0.0, 1.0, 0.0]), lambda s: np.tan(s / 2) if abs(np.cos(s / 2)) > 1e-9 else np.inf, lambda w: 1j),
    ('C0', np.array([0.0, 0.0, 1.0]), lambda s: np.exp(1j * s), lambda w: w / abs(w)),
    ('L60', np.array([-np.sqrt(3) / 2, 0.5, 0.0]), lambda s: np.exp(1j * np.pi / 3) * np.tan(s / 2), lambda w: 1j * np.exp(1j * np.pi / 3)),
    ('L120', np.array([-np.sqrt(3) / 2, -0.5, 0.0]), lambda s: np.exp(2j * np.pi / 3) * np.tan(s / 2), lambda w: 1j * np.exp(2j * np.pi / 3)),
]

worst_const = 0.0
viol = 0; tested = 0; minratio = np.inf
for trial in range(400):
    if trial < 300:
        while True:
            c = rng.normal(size=3); c *= rng.uniform() ** (1 / 3) / np.linalg.norm(c)
            if in_K(c):
                break
    else:
        c = rng.normal(size=3); c *= 0.99 * rng.uniform() ** (1 / 3) / np.linalg.norm(c)
    zc, t = klein_to_uhs(c)
    A = [chart_to_s2((z - zc) / t) for z in ZETA]
    # (i) U_A(phi_c(w)) - U_c(W(w)) is constant
    ws = [complex(*rng.normal(size=2)) * np.exp(rng.uniform(-2, 2)) for _ in range(20)]
    diffs = [UA(chart_to_s2((w - zc) / t), A) - U(W(w), c) for w in ws]
    worst_const = max(worst_const, np.ptp(diffs))
    # (ii) crossing direction
    for (name, n, param, nw) in circles:
        side = -np.sign(c @ n)
        for s in rng.uniform(-np.pi, np.pi, size=25):
            w = param(s)
            if not np.isfinite(w) or min(abs(w - z) for z in ZETA) < 1e-3 or abs(w) > 1e4 or abs(w) < 1e-4:
                continue
            zx = (w - zc) / t
            x = chart_to_s2(zx)
            v = XA(x, A)
            # push the w-plane normal forward: phi_c' = 1/t > 0, then the (conformal) chart-to-sphere map;
            # the central difference is taken in the chart, where the map is smooth.
            h = 1e-6 / (1 + abs(zx))
            nvec = (chart_to_s2(zx + h * nw(w)) - chart_to_s2(zx - h * nw(w))) / (2 * h)
            comp = v @ nvec
            tested += 1
            minratio = min(minratio, abs(comp) / (np.linalg.norm(v) * np.linalg.norm(nvec) + 1e-300))
            if np.sign(comp) != side:
                viol += 1
print('max spread of U_A(phi_c(w)) - U_c(W(w)) over w (should be ~0):', worst_const)
print('crossing tests:', tested, ' violations of the predicted side:', viol,
      ' min |cos(angle between X_A and the normal)| =', minratio)
