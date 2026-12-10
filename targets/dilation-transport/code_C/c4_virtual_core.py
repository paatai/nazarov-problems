"""(1) Second-order test of the 'virtual-core inequality'  int Psi(w, M) <= chi(1-s)  near the extremal product
configuration Unif x Exp (kappa = 0), with M = rho(0)^2/rho'(0) (Lemma C4) and Psi(w,M) = (M+w) chi(w/(M+w)).
(2) Random search: families EV (density e^{-x2-V(x1)} on (0,1)x(0,inf), V convex, kappa=0) and SQ (uniform square,
kappa=1/2), random h; reports max over configurations of  sumQ/chi  (exact boundary-ray maximum) and  sumPsi/chi.
Evidence only.  Usage: python3 c4_virtual_core.py [part]
"""
import sys
import numpy as np
from scipy.integrate import cumulative_trapezoid


def phi(u, kappa, delta):
    if kappa == 0:
        return u ** delta
    return (delta * u ** kappa + 1 - delta) ** (1 / kappa)


def chi(u, kappa, delta):
    return 1 - phi(1 - u, kappa, delta)


def knothe_EV(hf, hpf, Vf, n=8001):
    x = np.linspace(0, 1, n)
    xm = 0.5 * (x[1:] + x[:-1])
    h, hp, V = hf(x), hpf(x), Vf(x)
    dens_mu = np.exp(-V)
    Fmu = cumulative_trapezoid(dens_mu, x, initial=0.0)
    Z = Fmu[-1]
    dens_C = np.exp(-V - h)
    FC = cumulative_trapezoid(dens_C, x, initial=0.0)
    s = FC[-1] / Z
    T1 = np.interp(FC / FC[-1] * Z, Fmu, x)
    T1p = dens_C / (s * np.exp(-Vf(T1)))
    D = T1 - x
    return x, h, hp, V, s, T1, T1p, D, Z


def rays_EV(hf, hpf, Vf, Vpf, delta, nl=1201, n=4001, stride=1):
    x, h, hp, V, s, T1, T1p, D, Z = knothe_EV(hf, hpf, Vf, n)
    lam = np.linspace(0, 1, nl)
    xs = x[::stride]
    H, HP, TP, DD = h[::stride], hp[::stride], T1p[::stride], D[::stride]
    L = lam[None, :]
    J = ((1 - L) + L * TP[:, None]) * H[:, None] + (1 - L) * (DD * HP)[:, None]
    if np.any(J <= 0):
        return None
    rho = np.exp(-(1 - L) * H[:, None] - Vf(xs[:, None] + L * DD[:, None])) / Z * J
    R = cumulative_trapezoid(rho, lam, axis=1, initial=0.0)
    w = R[:, -1]
    Ra = np.array([np.interp((1 - delta) * lam, lam, R[i]) for i in range(len(xs))])
    Q = delta * w + np.max((1 - delta) * R - Ra, axis=1)
    far = w - np.array([np.interp(1 - delta, lam, R[i]) for i in range(len(xs))])
    A = H + DD * HP
    Bc = (TP - 1) * H - DD * HP
    dlog0 = H - Vpf(xs) * DD + Bc / A
    rho0 = rho[:, 0]
    rp0 = rho0 * dlog0
    with np.errstate(divide="ignore"):
        M = np.where(rp0 > 0, rho0 ** 2 / np.where(rp0 > 0, rp0, 1.0), np.inf)
    Psi = np.where(np.isfinite(M), (M + w) * chi(w / np.where(np.isfinite(M), M + w, 1.0), 0.0, delta), delta * w)
    target = chi(1 - s, 0.0, delta)
    tot = np.trapezoid(w, xs)
    return dict(s=s, sumQ=np.trapezoid(Q, xs) / target, sumPsi=np.trapezoid(Psi, xs) / target,
                far=np.trapezoid(far, xs) / target, mass_err=abs(tot - (1 - s)),
                nonmono=np.mean(np.any(np.diff(rho, axis=1) < -1e-13 * rho.max(), axis=1)),
                Sfail=np.mean(M < s * w / (1 - s)))


def rays_SQ(hf, hpf, delta, n=20001):
    x = np.linspace(0, 1, n)
    h, hp = hf(x), hpf(x)
    if np.any(h <= 0) or np.any(h >= 1):
        return None
    s = np.trapezoid(1 - h, x)
    T1 = cumulative_trapezoid(1 - h, x, initial=0.0) / s
    T1p = (1 - h) / s
    D = T1 - x
    r0 = h + D * hp
    r1 = T1p * h
    if np.any(r0 <= 0) or np.any(r1 <= 0):
        return None
    w = 0.5 * (r0 + r1)
    c = r1 - r0
    # exact boundary-ray maximum for affine rho (formula verified against LP in c3_budget.py)
    lam = np.linspace(0, 1, 2001)[None, :]
    R = r0[:, None] * lam + 0.5 * c[:, None] * lam ** 2
    La = (1 - delta) * lam
    Ra = r0[:, None] * La + 0.5 * c[:, None] * La ** 2
    Q = delta * w + np.max((1 - delta) * R - Ra, axis=1)
    M = np.where(c > 0, 0.5 * r0 ** 2 / np.where(c > 0, c, 1.0), np.inf)
    Psi = np.where(np.isfinite(M), (M + w) * chi(w / np.where(np.isfinite(M), M + w, 1.0), 0.5, delta), delta * w)
    target = chi(1 - s, 0.5, delta)
    far = delta * (r1 + 0.5 * delta * (r0 - r1))
    return dict(s=s, sumQ=np.trapezoid(Q, x) / target, sumPsi=np.trapezoid(Psi, x) / target,
                far=np.trapezoid(far, x) / target, nonmono=np.mean(c < 0), Sfail=np.mean(M < s * w / (1 - s)))


def part1():
    print("(1) near-product test, Unif x Exp, h = c + eps*g")
    zero = lambda x: 0.0 * x
    gs = {"x-1/2": (lambda x: x - 0.5, lambda x: 1.0 + 0 * x),
          "cos(pi x)": (lambda x: np.cos(np.pi * x), lambda x: -np.pi * np.sin(np.pi * x)),
          "cos(2pi x)": (lambda x: np.cos(2 * np.pi * x), lambda x: -2 * np.pi * np.sin(2 * np.pi * x)),
          "sin(3pi x)": (lambda x: np.sin(3 * np.pi * x), lambda x: 3 * np.pi * np.cos(3 * np.pi * x))}
    for c0 in (0.5, 1.0, 2.0):
        for name, (g, gp) in gs.items():
            for delta in (0.3, 0.7):
                row = []
                for eps in (0.2, 0.1, 0.05):
                    r = rays_EV(lambda x: c0 + eps * g(x), lambda x: eps * gp(x), zero, zero, delta,
                                nl=2001, n=4001)
                    row.append((eps, (r["sumPsi"] - 1) / eps ** 2, (r["sumQ"] - 1) / eps ** 2))
                print(f"c={c0} g={name:10s} d={delta}: " +
                      "  ".join(f"eps={e}: (Psi-1)/eps^2={a:+.4f} (Q-1)/eps^2={b:+.4f}" for e, a, b in row))


def part2(nconf=60, seed=1):
    rng = np.random.default_rng(seed)
    print("(2) random search")
    worst = {"EV_Q": (0, None), "EV_Psi": (0, None), "SQ_Q": (0, None), "SQ_Psi": (0, None)}
    for k in range(nconf):
        # EV: h = a0 + sum a_j cos(j pi x) (kept positive), V(x) = v1 x + v2 (x - m)^2 (convex)
        a = rng.normal(size=4) * np.array([0.0, 0.6, 0.4, 0.25])
        a0 = rng.uniform(0.2, 2.5)
        hf = lambda x, a=a, a0=a0: a0 + sum(a[j] * np.cos(j * np.pi * x) for j in range(1, 4))
        hpf = lambda x, a=a: sum(-j * np.pi * a[j] * np.sin(j * np.pi * x) for j in range(1, 4))
        if np.min(hf(np.linspace(0, 1, 1001))) <= 0.05:
            continue
        v1, v2, m = rng.normal() * 2, rng.uniform(0, 4), rng.uniform(0, 1)
        Vf = lambda x, v1=v1, v2=v2, m=m: v1 * x + v2 * (x - m) ** 2
        Vpf = lambda x, v1=v1, v2=v2, m=m: v1 + 2 * v2 * (x - m)
        for delta in (0.2, 0.5, 0.9):
            r = rays_EV(hf, hpf, Vf, Vpf, delta, nl=801, n=1601)
            if r is None:
                continue
            if r["sumQ"] > worst["EV_Q"][0]:
                worst["EV_Q"] = (r["sumQ"], (a0, a.round(3), v1, v2, m, delta, r))
            if r["sumPsi"] > worst["EV_Psi"][0]:
                worst["EV_Psi"] = (r["sumPsi"], (a0, a.round(3), v1, v2, m, delta, r))
        # SQ: h = b0 + sum b_j sin-type, values in (0,1)
        b = rng.normal(size=4) * np.array([0.0, 0.3, 0.15, 0.1])
        b0 = rng.uniform(0.15, 0.85)
        hs = lambda x, b=b, b0=b0: b0 + b[1] * (x - 0.5) * 2 + b[2] * np.cos(2 * np.pi * x) + b[3] * np.sin(3 * np.pi * x)
        hsp = lambda x, b=b: 2 * b[1] - 2 * np.pi * b[2] * np.sin(2 * np.pi * x) + 3 * np.pi * b[3] * np.cos(3 * np.pi * x)
        for delta in (0.2, 0.5, 0.9, 0.97):
            r = rays_SQ(hs, hsp, delta)
            if r is None:
                continue
            if r["sumQ"] > worst["SQ_Q"][0]:
                worst["SQ_Q"] = (r["sumQ"], (b0, b.round(3), delta, r))
            if r["sumPsi"] > worst["SQ_Psi"][0]:
                worst["SQ_Psi"] = (r["sumPsi"], (b0, b.round(3), delta, r))
    for key, (val, info) in worst.items():
        print(f"worst {key}: {val:.5f}  config={info}")


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    if part == "1":
        part1()
    else:
        part2(int(sys.argv[2]) if len(sys.argv) > 2 else 60)
