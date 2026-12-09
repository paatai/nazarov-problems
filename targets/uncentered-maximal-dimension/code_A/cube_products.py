"""N3: cube basis, product test functions f = g x ... x g on R^n.

For each side s, cubes of side s give M f >= prod_j m_s g(x_j), m_s g(y) = sup{avg_I g : |I| = s, y in I}, hence
||M f||_p^p / ||f||_p^p >= rho(g)^n with rho(g) = sup_s ||m_s g||_p^p / ||g||_p^p  (constructor_A §5.3).
g = 1_[0,1]: rho = (p+3)/(p+1) exactly (s = 1).  We compute rho for the Gaussian and for e^{-|y|} numerically.
Output: cube_products.json.
"""
import json
import numpy as np


def rho(g, p, L=12.0, h=2e-3, svals=None):
    y = np.arange(-L, L, h)
    gy = g(y)
    G = np.concatenate([[0.0], np.cumsum(gy) * h])
    best = (1.0, 0.0)
    for s in svals:
        k = max(1, int(round(s / h)))
        avg = (G[k:] - G[:-k]) / (k * h)                    # avg over [y_i, y_i + s]
        # m_s g(y_j) = max over windows containing y_j: windows starting at i in [j-k+1, j]
        from scipy.ndimage import maximum_filter1d
        m = maximum_filter1d(np.concatenate([avg, np.zeros(k)]), size=k, origin=(k - 1) // 2)[: len(y)]
        # pad: windows starting before -L contribute nothing (g ~ 0 there)
        val = np.sum(m ** p) / np.sum(gy ** p)
        if val > best[0]:
            best = (val, s)
    return best


if __name__ == "__main__":
    out = {}
    sv = np.concatenate([np.linspace(0.02, 1, 50), np.linspace(1, 6, 26)[1:]])
    for p in [1.5, 2.0, 4.0]:
        out[str(p)] = {
            "indicator_exact": (p + 3) / (p + 1),
            "indicator_numeric": rho(lambda y: ((y >= 0) & (y <= 1)).astype(float), p, svals=sv),
            "gaussian": rho(lambda y: np.exp(-y * y / 2), p, svals=sv),
            "laplace": rho(lambda y: np.exp(-np.abs(y)), p, svals=sv),
        }
        print(p, out[str(p)], flush=True)
    json.dump(out, open("cube_products.json", "w"), indent=1)
