"""Audit B: independent numerical stress test of Lemma B.1, Corollary B.2 and the Lemma B.4 chain (evidence only).

Independent of code_B: different frequency split (Nyquist frequency on the ANTI-analytic side), phi' evaluated through the
regularized incomplete beta function, own outer-function construction, own optimizer settings.

Discrete model: M-point grid on T, analytic part = frequencies 0..M/2-1, anti-analytic = -M/2..-1.
Partial minimizer: k minimizes mean Phi(f+k) + lam/2 ||k||^2 over anti-analytic k (L-BFGS, exact gradient).
Checks:
 (a) Lemma B.1(a):  LHS(O) = mean |g| phi'(|g|) (1 - Re O) + lam mean |k|^2 (1 - Re O)  <=  Mphi ||f|| ||1-O|| + 4 sqrt(lam)||f||^2,
     for O in {0, z, z^5, Blaschke factor, discrete outer cutoffs at several R};
 (b) Lemma B.1(b):  X_R(|g|) <= 2 Mphi^2 ||f||^2/(phi'(R)^2 R) + 8 sqrt(lam) ||f||^2/phi'(R)  over a grid of R;
 (c) Corollary B.2: mean Psi(min(|g|/s, Y')) <= (sigma + e)/s^2;
 (d) Lemma B.4 on Szego-kernel data psi = k_r (nu_psi = 1 is a norming function in the continuum, b = sqrt(1-r^2)),
     with f containing a spike at the point where psi concentrates.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import betainc, beta as Beta

M = int(os.environ.get("MGRID", 2048))
FREQ = np.fft.fftfreq(M, d=1.0 / M).astype(int)          # 0..M/2-1, -M/2..-1
AN = FREQ >= 0
ANTI = ~AN
NA = int(ANTI.sum())
TH = 2 * np.pi * np.arange(M) / M
Z = np.exp(1j * TH)
SIG = {0.75: 13.3375433167413}


def vals(c):
    return np.fft.ifft(c) * M


def coefs(v):
    return np.fft.fft(v) / M


def proj(v, mask):
    c = coefs(v)
    c[~mask] = 0
    return vals(c)


def nrm(v):
    return np.sqrt(np.mean(np.abs(v) ** 2))


class PowFun:
    """phi'' = (1 + r^2/s^2)^(-alpha);  phi'(r) = s p(r/s),  p(x) = m I_u(1/2, alpha-1/2), u = x^2/(1+x^2)."""

    def __init__(self, alpha, s):
        self.a, self.s = alpha, s
        self.m = 0.5 * Beta(0.5, alpha - 0.5)
        self.Mphi = s * self.m

    def p(self, x):
        u = x * x / (1 + x * x)
        return self.m * betainc(0.5, self.a - 0.5, u)

    def q(self, x):
        a = self.a
        return x * self.p(x) - ((1 + x * x) ** (1 - a) - 1) / (2 * (1 - a))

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

    def omega(self, r):
        return (1 + (r / self.s) ** 2) ** (-self.a)

    def Psi(self, x):
        return (1 + x * x) ** self.a - 1

    def dPsi(self, x):
        return 2 * self.a * x * (1 + x * x) ** (self.a - 1)


def partial_min(fv, fun, lam):
    def obj(x):
        kc = np.zeros(M, complex)
        kc[ANTI] = x[:NA] + 1j * x[NA:]
        g = fv + vals(kc)
        val = fun.phi(np.abs(g)).mean() + 0.5 * lam * np.sum(np.abs(kc) ** 2)
        gc = coefs(fun.grad(g))[ANTI] + lam * kc[ANTI]
        return val, np.concatenate([gc.real, gc.imag])
    res = minimize(obj, np.zeros(2 * NA), jac=True, method="L-BFGS-B",
                   options={"maxiter": 40000, "gtol": 1e-13, "ftol": 1e-17, "maxcor": 40})
    kc = np.zeros(M, complex)
    kc[ANTI] = res.x[:NA] + 1j * res.x[NA:]
    kv = vals(kc)
    g = fv + kv
    G = fun.grad(g)
    el = np.linalg.norm(coefs(G)[ANTI] + lam * kc[ANTI]) / np.linalg.norm(coefs(G))
    return g, kv, G, el


def outer(w):
    """Discrete outer function with |O| ~ w (w in (0,1]): exp(2 P_+ log w - mean log w)."""
    u = np.log(w)
    return np.exp(2 * proj(u.astype(complex), AN) - np.mean(u))


def szego(r, t0=0.0):
    return np.sqrt(1 - r * r) / (1 - r * np.exp(-1j * t0) * Z)


def inputs(rng):
    out = []
    for r in [0.9, 0.99, 0.998]:
        out.append((f"Szego r={r}", szego(r)))
    for w in [1, 4, 16]:
        u = np.zeros(M)
        u[:w] = 1.0
        f = proj(u.astype(complex), AN)
        out.append((f"P+ spike w={w}", f / nrm(f)))
    r = 0.995
    f = (1 - r * Z) ** (-0.5)
    out.append(("(1-rz)^-1/2, r=.995", f / nrm(f)))
    f = sum(np.exp(2j * np.pi * rng.uniform()) * szego(0.995, t) for t in rng.uniform(0, 2 * np.pi, 12))
    out.append(("12 kernels r=.995", f / nrm(f)))
    u = np.zeros(M)
    for k in range(0, 10):
        u[: 2 ** k] += 2.0 ** (-k / 2)
    f = proj(u.astype(complex), AN)
    out.append(("nested spikes", f / nrm(f)))
    f = 0.6 * szego(0.995) + 0.8 * np.exp(1j * 0.7) * (proj(np.where(np.arange(M) < 2, 1.0, 0.0).astype(complex), AN))
    out.append(("kernel+spike same pt", f / nrm(f)))
    return out


def check_B1(name, fv, fun, lam):
    g, kv, G, el = partial_min(fv, fun, lam)
    ag = np.abs(g)
    nf = nrm(fv)
    worst_a, worst_b = 0.0, 0.0
    Os = [("0", np.zeros(M, complex)), ("z", Z.copy()), ("z^5", Z ** 5),
          ("Blaschke .9", (Z - 0.9) / (1 - 0.9 * Z))]
    for R in [0.5, 1, 2, 4, 8, 16, 32]:
        if ag.max() > R:
            Os.append((f"outer R={R}", outer(np.minimum(1.0, R / np.maximum(ag, 1e-300)))))
    for lab, O in Os:
        if np.abs(O).max() > 1 + 1e-9:          # discrete outer functions can overshoot slightly; renormalize
            O = O / np.abs(O).max()
        lhs = np.mean(ag * fun.dphi(ag) * (1 - O.real)) + lam * np.mean(np.abs(kv) ** 2 * (1 - O.real))
        rhs = fun.Mphi * nf * nrm(1 - O) + 4 * np.sqrt(lam) * nf ** 2
        worst_a = max(worst_a, lhs / rhs)
    Rs = np.geomspace(0.25, max(1.0, ag.max()), 50)
    for R in Rs:
        X = np.mean(np.maximum(ag - R, 0))
        bnd = 2 * fun.Mphi ** 2 * nf ** 2 / (fun.dphi(R) ** 2 * R) + 8 * np.sqrt(lam) * nf ** 2 / fun.dphi(R)
        worst_b = max(worst_b, X / bnd)
    # Corollary B.2 with Y' = 1e3 (effectively no cap on this grid)
    s = fun.s
    v = ag / s
    Yp = 1e3
    e = 8 * np.sqrt(lam) * (1 + fun.dPsi(Yp)) / fun.p(1.0)
    mom = np.mean(fun.Psi(np.minimum(v, Yp)))
    ratio_c = mom / ((SIG[fun.a] + e) / s ** 2)
    print(f"  {name:22s} ||f||={nf:.3f} ||g||={nrm(g):6.3f} max|g|={ag.max():7.2f} EL={el:.1e} | "
          f"B1(a) max LHS/RHS={worst_a:.4f}  B1(b) max X_R/bound={worst_b:.4f}  B2 moment/bound={ratio_c:.4f}")
    return worst_a, worst_b, ratio_c


def check_B4(fun, lam, r, t, theta_list=(0.5, 0.3)):
    """psi = Szego kernel at r (b = sqrt(1-r^2), nu = 1); f = 0.5 psi + spike at the same point; f' = f - t psi."""
    psi = szego(r)
    b = np.sqrt(1 - r * r)
    sp = proj(np.where(np.arange(M) < 2, 1.0, 0.0).astype(complex), AN)
    f = 0.5 * psi + 0.7 * sp / nrm(sp)
    f = f / max(1.0, nrm(f))
    fp = f - t * psi
    sc = max(nrm(f), nrm(fp))
    if sc > 1:
        f, fp = f / sc, fp / sc
    g, kv, G, el1 = partial_min(f, fun, lam)
    gp, kpv, Gp, el2 = partial_min(fp, fun, lam)
    Ig = np.mean(fun.phi(np.abs(g)))
    Igp = np.mean(fun.phi(np.abs(gp)))
    Br = Igp - Ig - np.mean((G * np.conj(gp - g)).real)
    V = np.sqrt(np.abs(g) ** 2 + np.abs(gp) ** 2)
    s = fun.s
    out = []
    for th in theta_list:
        Y = max(np.sqrt(2) * s, 8 * fun.m / (fun.p(1.0) * th * b))
        O = outer(np.minimum(1.0, Y / V)) if V.max() > Y else np.ones(M, complex)
        tau = O
        ip = np.mean(tau * np.conj(psi))
        wint = np.mean(np.abs(tau) ** 2 / fun.omega(V))
        e = 8 * np.sqrt(lam) * (1 + fun.dPsi(Y / s)) / fun.p(1.0)
        D = 1 + 2 * (SIG[fun.a] + e) / s ** 2
        cs = 0.5 * t ** 2 * abs(ip) ** 2 / wint
        lemma = 0.5 * t ** 2 * (1 - th) ** 2 * b ** 2 / D
        out.append((th, Y, V.max(), nrm(1 - O), abs(ip), wint, D, Br, cs, lemma))
    print(f"  r={r} b={b:.4f} t={t} EL=({el1:.1e},{el2:.1e}) ||f||={nrm(f):.3f} ||f'||={nrm(fp):.3f} max V={V.max():.2f}")
    for th, Y, Vm, d, ip, wint, D, Br, cs, lemma in out:
        print(f"    theta={th}: Y={Y:8.1f} ||1-O||={d:.2e} |<tau,psi>|/b={ip/b:.4f} weight int={wint:.4f} (bound D={D:.4f}) "
              f"Br={Br:.3e} >= CS bound {cs:.3e} >= Lemma B.4 bound {lemma:.3e}: {Br >= cs*(1-1e-6) and cs >= lemma}")


def main():
    rng = np.random.default_rng(7)
    lam = float(os.environ.get("LAM", 1e-6))
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    funs = [PowFun(0.75, 1.0), PowFun(0.75, 5.16479299)]
    if which in ("all", "B1"):
        for fun in funs:
            print(f"Lemma B.1 / Cor. B.2: alpha={fun.a} s={fun.s} Mphi={fun.Mphi:.4f} M={M} lam={lam:g}")
            W = np.zeros(3)
            for name, fv in inputs(rng):
                W = np.maximum(W, check_B1(name, fv, fun, lam))
            print(f"  ==> worst: B1(a) {W[0]:.4f}, B1(b) {W[1]:.4f}, B2 {W[2]:.4f} (each <= 1 predicted)\n")
    if which in ("all", "B4"):
        for fun in funs:
            print(f"Lemma B.4 chain: alpha={fun.a} s={fun.s} M={M} lam={lam:g}")
            for r, t in [(0.98, 0.5), (0.995, 0.5), (0.995, 1.0)]:
                check_B4(fun, lam, r, t)
            print()


if __name__ == "__main__":
    main()
