"""Evidence for Lemma B.1 of constructor_B.md (single-threaded). The lemma is proved; this only checks it on a grid.

Lemma B.1 (weak-L^2 tail of the partial minimizers).  Phi(z) = phi(|z|) radial, convex, phi'' <= 1, |grad Phi| < Mphi.
For f in H^2 and lam > 0 let k minimize I(f+k) + lam/2 ||k||^2 over anti-analytic k, g = f + k.  Then for every R > 0
    phi'(R) X_R  <=  Mphi ||f|| sqrt(2 X_R / R) + 4 sqrt(lam) ||f||^2,   X_R := int (|g| - R)_+ dm,
hence, as lam -> 0,  X_R <= 2 Mphi^2 ||f||^2 / (phi'(R)^2 R).

Discrete model: M-point grid, analytic = frequencies 0..M/2 (Nyquist on the analytic side), anti-analytic = -(M/2-1)..-1.
Functionals: 'atan' (phi' = arctan, Mphi = pi/2) and 'pow' (phi'' = (1 + r^2/s^2)^(-alpha)).
For each test function f we report  ratio(R) = X_R / [2 Mphi^2 ||f||^2/(phi'(R)^2 R)]  maximized over a grid of R
(Lemma B.1 predicts <= 1 up to discretization/lam effects), the tail exponent, and ||g||_2, max|g|.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import hyp2f1, gamma

M = int(os.environ.get("MGRID", 4096))
FREQ = np.fft.fftfreq(M, d=1.0 / M).astype(int)
FREQ[M // 2] = M // 2
AN = FREQ >= 0
ANTI = ~AN
NA = int(ANTI.sum())
TH = 2 * np.pi * np.arange(M) / M
ZETA = np.exp(1j * TH)


def vals(c):
    return np.fft.ifft(c) * M


def coefs(v):
    return np.fft.fft(v) / M


def P(v, mask):
    c = coefs(v)
    c[~mask] = 0
    return vals(c)


class Functional:
    def __init__(self, kind, alpha=0.75, s=1.0):
        self.kind, self.alpha, self.s = kind, alpha, s
        if kind == "atan":
            self.Mphi = np.pi / 2
        else:
            self.Mphi = s * np.sqrt(np.pi) / 2 * gamma(alpha - 0.5) / gamma(alpha)

    def p(self, x):   # normalized phi'
        if self.kind == "atan":
            return np.arctan(x)
        return x * hyp2f1(0.5, self.alpha, 1.5, -x * x)

    def q(self, x):   # normalized phi
        if self.kind == "atan":
            return x * np.arctan(x) - 0.5 * np.log1p(x * x)
        a = self.alpha
        return x * self.p(x) - ((1 + x * x) ** (1 - a) - 1) / (2 * (1 - a))

    def phi(self, z):
        s = self.s if self.kind != "atan" else 1.0
        return s * s * self.q(np.abs(z) / s)

    def dphi(self, r):
        s = self.s if self.kind != "atan" else 1.0
        return s * self.p(r / s)

    def grad(self, z):
        r = np.abs(z)
        out = np.zeros_like(z)
        nz = r > 0
        out[nz] = self.dphi(r[nz]) * z[nz] / r[nz]
        return out


def partial_min(fv, fun, lam, x0=None):
    def obj(x):
        kc = np.zeros(M, complex)
        kc[ANTI] = x[:NA] + 1j * x[NA:]
        kv = vals(kc)
        g = fv + kv
        val = fun.phi(g).mean() + 0.5 * lam * np.sum(np.abs(kc) ** 2)
        gc = coefs(fun.grad(g))[ANTI] + lam * kc[ANTI]
        return val, np.concatenate([gc.real, gc.imag])
    if x0 is None:
        x0 = np.zeros(2 * NA)
    res = minimize(obj, x0, jac=True, method="L-BFGS-B",
                   options={"maxiter": 50000, "gtol": 1e-12, "ftol": 1e-16, "maxcor": 30})
    kc = np.zeros(M, complex)
    kc[ANTI] = res.x[:NA] + 1j * res.x[NA:]
    kv = vals(kc)
    return fv + kv, kv, res


def nrm(v):
    return np.sqrt(np.mean(np.abs(v) ** 2))


def kernel(r, t0=0.0):
    lam = r * np.exp(1j * t0)
    return np.sqrt(1 - r * r) / (1 - np.conj(lam) * ZETA)


def test_functions(rng):
    out = []
    for r in [0.9, 0.97, 0.99, 0.995]:
        out.append((f"kernel r={r}", kernel(r)))
    for w in [2, 8, 32]:
        u = np.zeros(M)
        u[:w] = np.sqrt(M / w)
        out.append((f"P+spike w={w}", P(u.astype(complex), AN)))
    # multi-scale: kernels at r_k = 1 - 2^-k at the same point, equal weights (an attempt to make the tail heavy)
    ms = sum(kernel(1 - 2.0 ** -k) for k in range(2, 10))
    out.append(("multiscale kernels k=2..9", ms / nrm(ms)))
    ms2 = sum(np.exp(1j * rng.uniform(0, 2 * np.pi)) * kernel(1 - 2.0 ** -k, rng.uniform(-0.05, 0.05))
              for k in range(2, 10))
    out.append(("multiscale kernels, phases", ms2 / nrm(ms2)))
    # sum of P+spikes of many widths at one point (dyadic), weights making each piece equal in L^2
    u = np.zeros(M)
    for k in range(1, 10):
        w = 2 ** k
        u[:w] += np.sqrt(M / w) / 3.0
    f = P(u.astype(complex), AN)
    out.append(("multiscale spikes", f / nrm(f)))
    c = np.zeros(M, complex)
    c[:40] = rng.normal(size=40) + 1j * rng.normal(size=40)
    f = vals(c)
    out.append(("random deg 40", f / nrm(f)))
    return out


def analyse(name, fv, fun, lam):
    g, kv, res = partial_min(fv, fun, lam)
    ag = np.abs(g)
    G = fun.grad(g)
    el = np.linalg.norm(coefs(G)[ANTI] + lam * coefs(kv)[ANTI]) / max(np.linalg.norm(coefs(G)), 1e-300)
    nf = nrm(fv)
    Rs = np.geomspace(1.0, max(2.0, ag.max()), 60)
    worst, tail = 0.0, []
    for R in Rs:
        X = np.mean(np.maximum(ag - R, 0.0))
        bound = 2 * fun.Mphi ** 2 * nf ** 2 / (fun.dphi(R) ** 2 * R)
        worst = max(worst, X / bound)
        tail.append((R, X))
    # crude tail exponent: slope of log X_R vs log R on the upper half of the R-grid with X_R > 0
    tl = np.array([(R, X) for R, X in tail if X > 1e-14])
    slope = np.polyfit(np.log(tl[len(tl)//2:, 0]), np.log(tl[len(tl)//2:, 1]), 1)[0] if len(tl) > 6 else np.nan
    sup_RX = max(R * X for R, X in tail)
    print(f"  {name:28s} ||f||={nf:.3f} ||g||={nrm(g):.3f} max|g|={ag.max():7.2f}  max_R X_R/bound={worst:.4f}  "
          f"sup_R R*X_R={sup_RX:.4f}  slope(logX/logR)={slope:6.2f}  EL={el:.1e}")
    return worst


def main():
    rng = np.random.default_rng(1)
    lam = float(os.environ.get("LAM", 1e-6))
    funs = [Functional("atan"), Functional("pow", 0.75, 1.0), Functional("pow", 0.75, 5.165)]
    which = sys.argv[1:] or ["0", "1", "2"]
    tests = test_functions(rng)
    for w in which:
        fun = funs[int(w)]
        print(f"functional {fun.kind} alpha={fun.alpha} s={fun.s} Mphi={fun.Mphi:.4f}  M={M} lam={lam:g}")
        overall = 0.0
        for name, fv in tests:
            overall = max(overall, analyse(name, fv, fun, lam))
        print(f"  ==> max over tests of X_R / bound = {overall:.4f}  (Lemma B.1: <= 1 as lam -> 0)\n")


if __name__ == "__main__":
    main()
