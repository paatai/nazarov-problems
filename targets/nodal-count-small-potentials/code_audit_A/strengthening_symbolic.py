# Curated by Paata Ivanisvili
"""Auditor's strengthening: averaged potential b_p = (w1^2 - w3^2)(1 + w2^2 + ... + w2^(2p-2)) = (1 - w2^(2p)) cos 2phi, phi = longitude about the e2 axis.
(1) exact coefficients c_k with average of V_p = (x1^2-x3^2) sum c_k x2^(2k) equal to b_p;
(2) limit p -> infinity, b = cos 2phi: along the circle C_x the longitude is a diffeomorphism onto the circle, its derivative is x2/sin^2(theta), and
    |d_tau b(w1)| - |d_tau b(w2)| = 4 (1-mu^2) x1 x3/|x2|  at the two crossings phi = +-arccos(mu)/2."""
import sympy as sp, numpy as np
def coeffs(p):
    c = sp.symbols("c"); I = lambda k: sp.binomial(2 * k, k) / sp.Integer(4) ** k
    g = [sp.Rational(-1, 2)] + [sp.expand((1 - c) ** (k - 1) * I(k) / (2 * k + 2) * ((2 * k + 1) * c - 1)) for k in range(1, p)]
    R = sp.expand(sum(c ** m for m in range(p))); out = [0] * p
    for k in range(p - 1, -1, -1):
        q = sp.Poly(R, c).coeff_monomial(c ** k) / sp.Poly(g[k], c).coeff_monomial(c ** k); out[k] = q; R = sp.expand(R - q * g[k])
    assert R == 0
    return out
if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for p in (2, 3, 5, 8):
        co = coeffs(p); w = rng.normal(size=(50, 3)); w /= np.linalg.norm(w, axis=1)[:, None]; err = 0
        for v in w:
            a = np.cross(v, [0.2, 0.5, 0.7]); a /= np.linalg.norm(a); b = np.cross(v, a); s = np.arange(64) * 2 * np.pi / 64
            X = np.cos(s)[:, None] * a + np.sin(s)[:, None] * b
            av = np.mean((X[:, 0] ** 2 - X[:, 2] ** 2) * sum(float(q) * X[:, 1] ** (2 * k) for k, q in enumerate(co)))
            err = max(err, abs(av - (v[0] ** 2 - v[2] ** 2) * sum(v[1] ** (2 * k) for k in range(p))))
        print("p =", p, "coefficients of V_p:", [str(q) for q in co], " error of the average %.1e" % err)
    # (2)
    e = 0
    for _ in range(2000):
        x = rng.normal(size=3); x /= np.linalg.norm(x); mu = rng.uniform(-0.98, 0.98)
        if abs(x[1]) < 0.05: continue
        d = []
        for ph in (0.5 * np.arccos(mu), -0.5 * np.arccos(mu)):
            m = np.array([np.cos(ph), 0, np.sin(ph)]); cot = -(x @ m) / x[1]; th = np.arctan2(1, cot); w = np.array([np.sin(th) * np.cos(ph), np.cos(th), np.sin(th) * np.sin(ph)])
            assert abs(w @ x) < 1e-12
            t = np.cross(w, x); h = 1e-6; B = lambda y: (y[0] ** 2 - y[2] ** 2) / (y[0] ** 2 + y[2] ** 2)
            d.append(abs(B(np.cos(h) * w + np.sin(h) * t) - B(np.cos(h) * w - np.sin(h) * t)) / (2 * h))
        e = max(e, abs((d[0] - d[1]) - 4 * (1 - mu ** 2) * x[0] * x[2] / abs(x[1])) / (1 + abs(d[0])))
    print("(2) relative error of the formula for the difference of the derivatives: %.1e" % e)
