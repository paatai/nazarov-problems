# Curated by Paata Ivanisvili
"""Numerical check of Lemma E of blind_reconstruction_A.md: the convolution formula (9) solves (8), and the l^2 norm of V(t) is at most sqrt(2) * integral of
(sum gamma^2+beta^2)^(1/2).  Also the example of Section 8 (sharp order of the condition tau*(1+mu_k) <= c_1 in Lemma 4).  Floating point, not part of the proof."""
import numpy as np, math
h = 2e-3; t = np.arange(-14, 14 + h / 2, h); rng = np.random.default_rng(0); worst_eq = worst_b = 0
def E(a):                                             # bounded fundamental solution of d/dt + a, half weight at the jump
    return np.where(t > 0, np.exp(-a * np.clip(t, 0, None)), 0) + .5 * (t == 0) if a > 0 else -(np.where(t < 0, np.exp(-a * np.clip(t, None, 0)), 0) + .5 * (t == 0))
t = np.round(t / h) * h; conv = lambda k, f: np.convolve(f, k, 'same') * h
for d in (2, 3, 5):
    for k in (1, 3, 8):
        kap = k + .5; V2 = np.zeros_like(t); G2 = np.zeros_like(t)
        for j in list(range(1, k + 7)):
            lam = math.sqrt(j * (j + d - 2)); P, Q = kap - j, kap + j + d - 2; bump = lambda c, w: np.where(abs(t - c) < w, np.exp(-1 / np.clip(1 - ((t - c) / w) ** 2, 1e-9, None)), 0)
            g = rng.normal() * bump(rng.uniform(-.3, .3), .9) * np.cos(rng.uniform(0, 4) * t); b = rng.normal() * bump(rng.uniform(-.3, .3), .9) * np.sin(rng.uniform(0, 4) * t + 1)
            V = conv((j + d - 2) / (2 * j + d - 2) * E(P) + j / (2 * j + d - 2) * E(Q), g) - lam / (2 * j + d - 2) * conv(E(P) - E(Q), b)
            D = lambda f, c: np.gradient(f, h) + c * f; r = D(D(V, Q), P) - (D(g, kap + d - 2) - lam * b); m = abs(t) < 8; worst_eq = max(worst_eq, abs(r[m]).max() / (1 + abs(D(D(V, Q), P)[m]).max())); V2 += V ** 2; G2 += g ** 2 + b ** 2
        worst_b = max(worst_b, np.sqrt(V2).max() / (math.sqrt(2) * np.sqrt(G2).sum() * h))
print("Lemma E: relative residual of (8): %.1e;  max |V(t)| / bound (7): %.3f (must be <= 1)" % (worst_eq, worst_b)); assert worst_eq < 2e-2 and worst_b <= 1
# Example: D = {y_2 > tau*min(|y_1|,1)}, Phi'(z) = z^(-2al/pi) (z^2-1)^(al/pi), tau = tan(al); u = Im (Phi^-1)^k has degree k at infinity and k/(1-2al/pi) at 0
print("Example in d=2: doubling index minus mu_k at a large and at a small scale")
gx, gw = np.polynomial.legendre.leggauss(400); u01, w01 = (gx + 1) / 2, gw / 2
def index(al, k, scale):
    """log H(2r)/H(r) in the z-plane picture: H(r) is the integral of (Im z^k)^2 |Phi'|^2 over {|Phi|<r}; radial integration along rays"""
    g = al / math.pi; th = u01 * math.pi; out = []
    for r in (scale, 2 * scale):
        tot = 0
        for a, wa in zip(th, w01 * math.pi):
            e = np.exp(1j * a); f1 = lambda s: (s * e) ** (-2 * g) * ((s * e) ** 2 - 1 + 0j) ** g if True else 0
            Phi = lambda s: np.sum(w01 * 6 * u01 ** 5 * s * e * f1(s * u01 ** 6))       # substitution s u^6 resolves the singularity at 0
            lo, hi = 1e-12, 50.0 * max(r, 1) + 50
            for _ in range(70):
                md = math.sqrt(lo * hi); lo, hi = (md, hi) if abs(Phi(md)) < r else (lo, md)
            s = lo * u01; tot += wa * np.sum(w01 * lo * s ** (2 * k + 1) / lo ** (2 * k + 1) * np.sin(k * a) ** 2 * abs(f1(s)) ** 2) * math.exp((2 * k + 1) * math.log(lo) - (2 * k + 1) * math.log(scale))
        out.append(tot)
    return math.log(out[1] / out[0])
l2 = math.log(2)
for al, k in ((.02, 10), (.1, 10), (.2, 10)):
    mu = (2 * k + 3) * l2; print("  alpha=%.2f k=%d tau*(1+mu_k)=%.2f:  N(large)-mu_k=%.3f   N(small)-mu_k=%.3f   predicted %.3f, %.3f" % (al, k, math.tan(al) * (1 + mu), index(al, k, 60.) - mu, index(al, k, 1e-5) - mu, -l2, (2 * k / (1 - 2 * al / math.pi) + 2) * l2 - mu))
