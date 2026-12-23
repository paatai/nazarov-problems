# Curated by Paata Ivanisvili
# Check (Monte Carlo, evidence only) of the inequality behind Remark 2.6 of blind_reconstruction_A4.md,
# for the equation without cut-off and an axisymmetric density f with mass 1:
#   y' = (1/2) mean over pairs of |w| E_sigma(|xi'|+|xi'_*|-|xi|-|xi_*|)  >=  m_2/4 - 9P/4,
# where P = int xi^2 f, m_2 = int |v|^2 f.  E_sigma(|xi'|+|xi'_*|) is computed exactly:
# xi' is uniform on [c-R,c+R], c = (xi+xi_*)/2, R = |w|/2.
import numpy as np

rng = np.random.default_rng(5)
N = 2_000_000


def axisymmetric(xi, perp):
    phi = 2 * np.pi * rng.random(len(xi))
    return np.stack([xi, perp * np.cos(phi), perp * np.sin(phi)], axis=1)


def rayleigh(n, s):
    return s * np.sqrt(-2 * np.log(1 - rng.random(n)))


samples = {
    "Maxwellian u=2 T=1": lambda n: axisymmetric(2 + rng.normal(size=n), rayleigh(n, 1.0)),
    "Maxwellian u=0.1 T=1": lambda n: axisymmetric(0.1 + rng.normal(size=n), rayleigh(n, 1.0)),
    "disc, thin in xi": lambda n: axisymmetric(0.05 * rng.normal(size=n), rayleigh(n, 5.0)),
    "circle |v_perp|=1, xi=+-0.01": lambda n: axisymmetric(0.01 * rng.choice([-1, 1], n), np.ones(n)),
    "two beams on the axis": lambda n: axisymmetric(rng.choice([3.0, -2.0], n) + 0.1 * rng.normal(size=n), rayleigh(n, 0.1)),
    "cold beam": lambda n: axisymmetric(3 + 0.01 * rng.normal(size=n), rayleigh(n, 0.01)),
    "cold gas and few hot particles": lambda n: axisymmetric(
        *(lambda h: (np.where(h, 0.3, 0.05) * rng.normal(size=n), np.where(h, rayleigh(n, 30.0), rayleigh(n, 0.05))))(rng.random(n) < 0.01)),
}

print("density | y' | m_2/4-9P/4 | P | m_2   (claimed: y' >= m_2/4-9P/4)")
for name, draw in samples.items():
    v, vs = draw(N), draw(N)
    w = np.linalg.norm(v - vs, axis=1)
    c, R = np.abs(v[:, 0] + vs[:, 0]) / 2, w / 2
    after = np.where(c < R, (R**2 + c**2) / np.maximum(R, 1e-300), 2 * c)
    inc = w * (after - np.abs(v[:, 0]) - np.abs(vs[:, 0])) / 2
    P = (v[:, 0] ** 2).mean()
    m2 = (v**2).sum(1).mean()
    low = m2 / 4 - 9 * P / 4
    ok = inc.mean() >= low - 4 * inc.std() / np.sqrt(N)
    print(f"{name:32s} {inc.mean():+.4e} {low:+.4e} {P:.3e} {m2:.3e}  {'ok' if ok else 'VIOLATED'}")
