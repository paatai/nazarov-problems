"""Hostile audit: Theorem 3 (h = z(1+b(zbar/z)^n)^{1/n}) and Proposition 3.4 (plane wave h = z + eta(y)).

Checks: Beltrami coefficient by finite differences; injectivity (winding of the image of circles);
sampled bi-Lipschitz ratios vs the claimed constant (1+|b|)/(1-|b|), uniformly in k (resp. frequency).
Evidence only.
"""
import numpy as np

rng = np.random.default_rng(3)
out = []


def h3(z, b, n):
    z = np.asarray(z, dtype=complex)
    w = b * (np.conj(z) / z) ** n
    return z * (1 + w) ** (1.0 / n)     # principal branch, |w|<1


def beltrami_fd(f, z, eps=1e-6):
    fx = (f(z + eps) - f(z - eps)) / (2 * eps)
    fy = (f(z + 1j * eps) - f(z - 1j * eps)) / (2 * eps)
    fz = (fx - 1j * fy) / 2
    fzb = (fx + 1j * fy) / 2
    return fzb / fz, fz, fzb


out.append("Theorem 3: h=z(1+b(zbar/z)^n)^(1/n), n=k+1")
for b in [0.5 * np.exp(0.3j), 0.9 * np.exp(-1.1j), 0.99]:
    L = (1 + abs(b)) / (1 - abs(b))
    for k in [0, 1, 2, 5, 20, 100]:
        n = k + 1
        f = lambda z: h3(z, b, n)
        z = rng.normal(size=2000) + 1j * rng.normal(size=2000)
        mu, fz, fzb = beltrami_fd(f, z)
        err_mu = np.max(np.abs(mu - b * (np.conj(z) / z) ** k))
        # injectivity: image of the unit circle winds once and arg is monotone
        th = np.linspace(0, 2 * np.pi, 200001)
        im = f(np.exp(1j * th))
        darg = np.diff(np.unwrap(np.angle(im)))
        wind = np.sum(darg) / (2 * np.pi)
        # bi-Lipschitz ratios: random pairs, plus pairs close to each other and pairs through the origin
        z1 = rng.normal(size=200000) + 1j * rng.normal(size=200000)
        z2 = np.where(rng.random(200000) < 0.5, z1 + 1e-3 * (rng.normal(size=200000) + 1j * rng.normal(size=200000)),
                      -z1 * rng.random(200000))
        ratio = np.abs(f(z1) - f(z2)) / np.abs(z1 - z2)
        out.append(f" |b|={abs(b):.2f} k={k:3d}: max|mu-b(zbar/z)^k|={err_mu:.1e}  winding={wind:.6f} min darg={darg.min():.2e}"
                   f"  ratio in [{ratio.min():.4f},{ratio.max():.4f}]  claimed [1/L,L]=[{1/L:.4f},{L:.4f}]")
out.append("")
out.append("Proposition 3.4: mu'(y)=b' e^{-2iNy}, h=z+eta(y), eta=-2i int_0^y mu'/(1+mu')")


def h34(z, bp, Nf, m=20001):
    # eta(y) in closed form via the series: int_0^y sum_j (-1)^{j+1} b'^j e^{-2iNjt} dt
    y = np.imag(z)
    eta = np.zeros_like(y, dtype=complex)
    term_b = bp
    for j in range(1, 400):
        eta += (-1) ** (j + 1) * term_b * (np.exp(-2j * Nf * j * y) - 1) / (-2j * Nf * j)
        term_b = term_b * bp
        if abs(term_b) < 1e-17:
            break
    return z + (-2j) * eta


for bp in [0.5 * np.exp(0.7j), 0.9]:
    L = (1 + abs(bp)) / (1 - abs(bp))
    for Nf in [1.0, 10.0, 1000.0]:
        f = lambda z: h34(z, bp, Nf)
        z = rng.normal(size=2000) + 1j * rng.normal(size=2000)
        mu, fz, fzb = beltrami_fd(f, z, eps=1e-7 / max(1, Nf / 100))
        err_mu = np.max(np.abs(mu - bp * np.exp(-2j * Nf * np.imag(z))))
        z1 = rng.normal(size=200000) + 1j * rng.normal(size=200000)
        z2 = z1 + 10.0 ** rng.uniform(-4, 1, size=200000) * np.exp(2j * np.pi * rng.random(200000))
        ratio = np.abs(f(z1) - f(z2)) / np.abs(z1 - z2)
        out.append(f" |b|={abs(bp):.2f} N={Nf:7.1f}: max|mu - b'e^(-2iNy)|={err_mu:.1e}"
                   f"  ratio in [{ratio.min():.4f},{ratio.max():.4f}]  claimed [{1/L:.4f},{L:.4f}]")
txt = "\n".join(out)
print(txt)
with open(__file__.replace("check_models.py", "out_check_models.txt"), "w") as fh:
    fh.write(txt + "\n")
