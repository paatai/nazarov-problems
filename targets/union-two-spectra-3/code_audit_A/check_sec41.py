# Curated by Paata Ivanisvili
# Hostile audit A of N132: Section 4.1 (level sin(pi m)/pi in F_p^3 x T^(p-1)). f_l conj(h_l) = phi for every l; phi = e_p(-x1 x2/x3), x3 != 0;
# value distribution; Z = {phi = e_p(j), 1 <= j <= mp}: mu(Z), |int_Z phi|, largest nonconstant Fourier coefficient of 1_Z,
# and the singular value of the block <1_Z f_l, h'_l>, h'_l = h_l - p^(-1/2).
import numpy as np
print("Curated by Paata Ivanisvili")
for p in (7, 13, 31, 61):
    x = np.arange(p); X1, X2, X3 = np.meshgrid(x, x, x, indexing="ij")
    inv = np.array([0] + [pow(int(c), -1, p) for c in range(1, p)])
    e = np.exp(2j * np.pi * np.arange(p) / p)
    j = (-X1 * X2 * inv[X3]) % p
    dev = 0
    for l in (1, 2, p - 1):
        f = sum(e[(s * X1 + l * s * X2 + l * s * s * X3) % p] for s in range(p)) / p ** .5
        h = sum(e[(-t * X1 + l * t * X2 + l * t * t * X3) % p] for t in range(p)) / p ** .5
        dev = max(dev, np.abs((f * h.conj() - e[j]) * (X3 != 0)).max())
    cnt = np.bincount(j[X3 != 0], minlength=p)
    for m in (0.3, 0.5):
        Z = (X3 != 0) & (j >= 1) & (j <= int(m * p))
        c = np.abs(np.fft.fftn(Z) / p ** 3); c0 = c[0, 0, 0]; c[0, 0, 0] = 0
        blk = abs((Z * f * (h - p ** -.5).conj()).mean())
        print("p = %2d m = %.1f: |f h^bar - phi| <= %.1e, each value j != 0 taken %s times (= (p-1)^2: %s), mu(Z) = %.3f, |int_Z phi| = %.4f, sin(pi m)/pi = %.4f, "
              "max coefficient of 1_Z = %.4f (log p/p = %.3f), entry <1_Z f,h'> = %.4f" % (p, m, dev, cnt[1], (cnt[1:] == (p - 1) ** 2).all(), c0,
              abs((Z * e[j]).mean()), np.sin(np.pi * m) / np.pi, c.max(), np.log(p) / p, blk))
