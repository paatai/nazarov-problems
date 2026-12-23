"""Curated by Paata Ivanisvili

Independent numerical test of the uniform statements in the proof of Lemma 4.4 (sanity check, not a proof):
for ARBITRARY probability measures m on (0,1] (random and extreme discrete ones) and |xi|+|z| <= 2^-8
  D1  the critical point w_* satisfies |w_*| <= 2 varpi, and |d Sigma/dz - i| <= 2 varpi                 ((4.10));
  D2  Re D(sigma) <= -c min(sigma^2, |sigma|) on the bent contour; the best c is printed (it must be > 0) ((4.11));
  D3  1 <= |J(xi,z)| <= 4 for large V_0                                                                    ((4.13)).
"""
import numpy as np

rng = np.random.default_rng(11)
DEL = np.pi / 8


def phi(w, al, m):
    aw = np.multiply.outer(w, al)
    small = np.abs(aw) < 1e-4
    val = np.where(small, aw ** 2 / 2 - aw ** 3 / 3 + aw ** 4 / 4, aw - np.log1p(aw))
    return (val / al ** 2) @ m


def dphi(w, al, m):
    return (w[..., None] / (1 + np.multiply.outer(w, al))) @ m


def ddphi(w, al, m):
    return (1 / (1 + np.multiply.outer(w, al)) ** 2) @ m


def one_case(al, m, xi, z, V0):
    Psi = lambda w: phi(w, al, m) + xi * (1 + w) + 1j * z * np.sqrt(1 + w)
    w = np.zeros(1, complex)
    for _ in range(60):
        f = dphi(w, al, m) + xi + 0.5j * z / np.sqrt(1 + w)
        w = w - f / (ddphi(w, al, m) - 0.25j * z * (1 + w) ** -1.5)
    ws = w[0]
    s = np.concatenate([np.linspace(1e-3, 3, 400), np.geomspace(3, 1e4, 200)])
    c = np.inf
    for sg in (1, -1):
        W = 1j * sg * s * np.exp(1j * DEL * sg)
        D = Psi(ws + W) - Psi(np.array([ws]))[0]
        c = min(c, (-D.real / np.minimum(s ** 2, s)).min())
    vs = np.linspace(0, 40, 40001)
    J = 0
    for sg in (1, -1):
        W = 1j * sg * vs / np.sqrt(V0) * np.exp(1j * DEL * sg)
        f = np.exp(V0 * (Psi(ws + W) - Psi(np.array([ws]))[0])) * 1j * np.exp(1j * DEL * sg)
        J += np.sum((f[1:] + f[:-1]) / 2) * (vs[1] - vs[0])
    return ws, abs(1j * np.sqrt(1 + ws) - 1j), c, abs(J)


if __name__ == "__main__":
    ratio_w = ratio_s = 0.0
    cmin, Jmin, Jmax = np.inf, np.inf, 0.0
    for trial in range(400):
        kind = trial % 4
        if kind == 0:
            al, m = np.array([rng.uniform(1e-6, 1)]), np.array([1.0])
        elif kind == 1:
            al, m = np.array([1e-9, 1.0]), rng.dirichlet([0.3, 0.3])
        elif kind == 2:
            al, m = rng.uniform(1e-6, 1, 30), rng.dirichlet(np.full(30, 0.2))
        else:
            al, m = np.geomspace(1e-8, 1, 40), rng.dirichlet(np.full(40, 0.1))
        vp = 2.0 ** -8 * rng.choice([1.0, rng.uniform()])
        t = rng.uniform()
        xi, z = vp * t * np.exp(2j * np.pi * rng.uniform()), vp * (1 - t) * np.exp(2j * np.pi * rng.uniform())
        ws, ds, c, J = one_case(al, m, xi, z, 10.0 ** rng.uniform(4, 7))
        ratio_w, ratio_s = max(ratio_w, abs(ws) / (2 * vp)), max(ratio_s, ds / (2 * vp))
        cmin, Jmin, Jmax = min(cmin, c), min(Jmin, J), max(Jmax, J)
    print(f"D1  max |w_*|/(2 varpi) = {ratio_w:.4f},  max |dSigma/dz - i|/(2 varpi) = {ratio_s:.4f}   (both <= 1)")
    print(f"D2  smallest c with Re D <= -c min(sigma^2,|sigma|): {cmin:.4f}   (> 0; the proof gives 0.095 - 17 varpi_0 = 0.029)")
    print(f"D3  |J| in [{Jmin:.4f}, {Jmax:.4f}]   (claimed: [1, 4]; the limit is (2 pi/|Psi''(w_*)|)^(1/2), about 2.5)")
