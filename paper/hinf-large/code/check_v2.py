"""Numerical checks of Lemma 9.4, Lemma 9.6 and Corollary 9.11 in a discrete model (evidence only).

Single-threaded:  OMP_NUM_THREADS=1 python3 check_v2.py      (about a second on one core; output in check_v2_output.txt)

Discrete model: M-point grid on T with normalized counting measure; analytic part = discrete frequencies 0..M/2-1,
anti-analytic part = -M/2..-1.  The partial minimizer k of  mean Phi(f+k) + (lam/2)||k||^2  over anti-analytic k is
computed by L-BFGS with the exact gradient.  Phi = Phi_{alpha,s}, phi'' = (1 + r^2/s^2)^(-alpha); alpha = 1, s = 1 is the
functional of Section 3.  Products of grid functions alias, so the discrete identities hold only approximately for inputs
with energy near the Nyquist frequency.

Checked, for each input f (normalized, ||f||_2 = 1) and lam in {1e-2, 1e-5}:
  (a) max_R X_R(|g|) / (2 M^2 ||f||^2/(phi'(R)^2 R))                          <= 1   (Lemma 9.4(a), no lam-term)
  (b) ||W||^2 + (mean W)^2  versus  2 ||P_+(f conj G)||^2,  W = |g| phi'(|g|) + lam |k|^2;  and the ratio to 2 M^2 ||f||^2
  (c) mean Upsilon_alpha(|g|/s) / (sigma_alpha/s^2)                            <= 1   (Lemma 9.6, alpha = 3/4)
  (d) ||g||^2 / (3 ||f||^2)                                                     <= 1   (Corollary 9.11, alpha = 1, s = 1)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize
from scipy.special import betainc, beta as Beta

M = 1024
FREQ = np.fft.fftfreq(M, d=1.0 / M).astype(int)
AN = FREQ >= 0
ANTI = ~AN
NA = int(ANTI.sum())
Z = np.exp(2j * np.pi * np.arange(M) / M)
SIGMA_34 = 13.3375433167413


def vals(c):
    return np.fft.ifft(c) * M


def coefs(v):
    return np.fft.fft(v) / M


def proj_an(v):
    c = coefs(v)
    c[ANTI] = 0
    return vals(c)


def nrm(v):
    return np.sqrt(np.mean(np.abs(v) ** 2))


class Fun:
    def __init__(self, alpha, s):
        self.a, self.s = alpha, s
        self.m = np.pi / 2 if alpha == 1 else 0.5 * Beta(0.5, alpha - 0.5)
        self.M = s * self.m

    def p(self, x):
        if self.a == 1:
            return np.arctan(x)
        return self.m * (1 - betainc(self.a - 0.5, 0.5, 1 / (1 + x * x)))

    def q(self, x):
        if self.a == 1:
            return x * np.arctan(x) - 0.5 * np.log1p(x * x)
        return x * self.p(x) - ((1 + x * x) ** (1 - self.a) - 1) / (2 * (1 - self.a))

    def phi(self, r):
        return self.s ** 2 * self.q(r / self.s)

    def dphi(self, r):
        return self.s * self.p(r / self.s)

    def grad(self, z):
        r = np.abs(z)
        out = np.zeros_like(z)
        nz = r > 0
        out[nz] = self.dphi(r[nz]) * z[nz] / r[nz]
        return out


def partial_min(fv, fun, lam):
    def obj(x):
        kc = np.zeros(M, complex)
        kc[ANTI] = x[:NA] + 1j * x[NA:]
        g = fv + vals(kc)
        val = fun.phi(np.abs(g)).mean() + 0.5 * lam * np.sum(np.abs(kc) ** 2)
        gc = coefs(fun.grad(g))[ANTI] + lam * kc[ANTI]
        return val, np.concatenate([gc.real, gc.imag])
    res = minimize(obj, np.zeros(2 * NA), jac=True, method="L-BFGS-B",
                   options={"maxiter": 30000, "gtol": 1e-13, "ftol": 1e-17, "maxcor": 30})
    kc = np.zeros(M, complex)
    kc[ANTI] = res.x[:NA] + 1j * res.x[NA:]
    kv = vals(kc)
    g = fv + kv
    G = fun.grad(g)
    el = np.linalg.norm(coefs(G)[ANTI] + lam * kc[ANTI]) / np.linalg.norm(coefs(G))
    return g, kv, G, el


def szego(r, t0=0.0):
    return np.sqrt(1 - r * r) / (1 - r * np.exp(-1j * t0) * Z)


def inputs(rng):
    out = [("Szego r=0.9", szego(0.9)), ("Szego r=0.99", szego(0.99))]
    for w in [2, 8]:
        u = np.zeros(M)
        u[:w] = 1.0
        out.append((f"P+ spike w={w}", proj_an(u.astype(complex))))
    out.append(("8 kernels r=0.99", sum(np.exp(2j * np.pi * rng.uniform()) * szego(0.99, t)
                                        for t in rng.uniform(0, 2 * np.pi, 8))))
    sp = np.zeros(M)
    sp[:2] = 1.0
    out.append(("kernel+spike", 0.6 * szego(0.99) + 0.8j * proj_an(sp.astype(complex)) / nrm(proj_an(sp.astype(complex)))))
    return [(n, f / nrm(f)) for n, f in out]


def main():
    rng = np.random.default_rng(11)
    funs = [Fun(1.0, 1.0), Fun(0.75, 1.0), Fun(0.75, 5.16479299)]
    worst = dict(a=0.0, b_rel=0.0, b_ratio=0.0, c=0.0, d=0.0)
    for fun in funs:
        for lam in [1e-2, 1e-5]:
            print(f"alpha={fun.a} s={fun.s} M_phi={fun.M:.4f} grid={M} lam={lam:g}")
            for name, fv in inputs(rng):
                g, kv, G, el = partial_min(fv, fun, lam)
                ag = np.abs(g)
                Rs = np.geomspace(0.25, max(1.0, ag.max()), 60)
                ra = max(np.mean(np.maximum(ag - R, 0)) / (2 * fun.M ** 2 / (fun.dphi(R) ** 2 * R)) for R in Rs)
                W = ag * fun.dphi(ag) + lam * np.abs(kv) ** 2
                lhs = np.mean(W ** 2) + np.mean(W) ** 2
                rhs = 2 * nrm(proj_an(fv * np.conj(G))) ** 2
                rel = abs(lhs - rhs) / rhs
                rb = lhs / (2 * fun.M ** 2)
                line = (f"  {name:17s} EL={el:.0e} max|g|={ag.max():7.2f} ||g||^2={nrm(g)**2:5.3f} | (a) {ra:.3f}"
                        f" | (b) rel.diff {rel:.1e}, ratio {rb:.3f}")
                worst["a"] = max(worst["a"], ra)
                worst["b_rel"] = max(worst["b_rel"], rel)
                worst["b_ratio"] = max(worst["b_ratio"], rb)
                if fun.a == 0.75:
                    rc = np.mean((1 + (ag / fun.s) ** 2) ** fun.a - 1) / (SIGMA_34 / fun.s ** 2)
                    worst["c"] = max(worst["c"], rc)
                    line += f" | (c) {rc:.3f}"
                if fun.a == 1.0 and fun.s == 1.0:
                    rd = nrm(g) ** 2 / 3
                    worst["d"] = max(worst["d"], rd)
                    line += f" | (d) {rd:.3f}"
                print(line)
    print(f"worst: (a) {worst['a']:.3f}; (b) relative identity defect {worst['b_rel']:.1e}, ratio to 2M^2||f||^2 "
          f"{worst['b_ratio']:.3f}; (c) {worst['c']:.3f}; (d) {worst['d']:.3f}  (each ratio <= 1 predicted)")


if __name__ == "__main__":
    main()
