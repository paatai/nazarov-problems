"""Numerical sanity check of Lemma K_X (constructor_A.md, section 4) on X = CP^1, L = O(1).

Metric: |E|_h^2 = exp(-phi(|z|^2)) in the affine chart z, phi(t) = log(1+t) + a*t/(1+t), |a| < 1
(a = 0 is Fubini-Study, i.e. Kostlan's ensemble; a != 0 is S^1-invariant, real, positively curved,
not Fubini-Study).  Then q(t) = phi'(t) + t*phi''(t) > 0, omega = (q/pi) dx dy, the metric g = pi*g_omega
is q(|z|^2)(dx^2+dy^2), the monomials z^k are L^2-orthogonal with norms
    n_k = int_0^inf t^k exp(-d*phi(t)) q(t) dt,
and E F(z) conj F(z') = sum_k (z conj z')^k / n_k for s_d = F E^d.

Chart field at a real centre v (section 3, (3.2)):
    P_v(w) = d^{-1/2} F(v + w/sqrt d) exp(-d H_v(v + w/sqrt d)/2),
    H_v(z) = phi(v^2) + 2 v phi'(v^2) (z - v)   (real coefficients).
Checks:
 (1) quadrature against the exact Fubini-Study norms n_k = k!(d-k)!/(d+1)!;
 (2) diagonal: max_{|w|=rho} E|P_v(w)|^2 stays bounded in d (normalised frame), while with the
     unnormalised weight exp(-d phi(v^2)/2) it grows like exp(c sqrt(d) rho)  (Remark (2) after Lemma K_X);
 (3) off-diagonal: G = max_{|w|=|w'|=rho} |E P_v(w) conj P_v'(w')| decays at least like exp(-c sqrt(d) dist)
     (the maximum over the closed polydisc is attained on the torus, by the maximum principle).
Run: OMP_NUM_THREADS=2 nice -n 10 python3 kernel_check.py > kernel_check_output.txt
"""
import numpy as np

U = np.linspace(-60.0, 60.0, 240001)
DU = U[1] - U[0]


def phi(t, a):
    return np.log1p(t) + a * t / (1.0 + t)


def dphi(t, a):
    return 1.0 / (1.0 + t) + a / (1.0 + t) ** 2


def q(t, a):
    return (1.0 + a * (1.0 - t) / (1.0 + t)) / (1.0 + t) ** 2


def log_norms(d, a):
    t = np.exp(U)
    base = -d * phi(t, a) + np.log(q(t, a)) + U
    out = np.empty(d + 1)
    for k in range(d + 1):
        e = k * U + base
        mx = e.max()
        w = np.exp(e - mx)
        out[k] = mx + np.log(DU * (w.sum() - 0.5 * (w[0] + w[-1])))
    return out


def log_kernel(d, a, ln, v, w, vp, wp, normalised=True):
    """log|E P_v(w) conj P_vp(wp)|, vectorised over arrays w, wp of the same shape."""
    z = v + w / np.sqrt(d)
    zp = vp + wp / np.sqrt(d)
    k = np.arange(d + 1)
    prod = z * np.conj(zp)
    L = k[None, :] * np.log(prod.astype(complex))[:, None] - ln[None, :]
    M = L.real.max(axis=1)
    S = np.exp(L - M[:, None]).sum(axis=1)
    if normalised:
        H = phi(v * v, a) + 2 * v * dphi(v * v, a) * (z - v)
        Hp = phi(vp * vp, a) + 2 * vp * dphi(vp * vp, a) * (zp - vp)
        wt = -0.5 * d * (H.real + Hp.real)
    else:
        wt = -0.5 * d * (phi(v * v, a) + phi(vp * vp, a)) * np.ones_like(z.real)
    return M + np.log(np.abs(S)) + wt - np.log(d)


def dist_R(v, vp, a, n=20001):
    x = np.linspace(v, vp, n)
    y = np.sqrt(q(x * x, a))
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


def main():
    ds = [50, 100, 200, 400, 800]
    ang = np.exp(2j * np.pi * np.arange(64) / 64)
    print("# Lemma K_X numerical check on CP^1, O(1), phi(t)=log(1+t)+a t/(1+t)")
    print("# (1) quadrature vs exact Fubini-Study norms (a=0): max |log n_k - exact|")
    from math import lgamma
    for d in ds:
        ln = log_norms(d, 0.0)
        ex = np.array([lgamma(k + 1) + lgamma(d - k + 1) - lgamma(d + 2) for k in range(d + 1)])
        print(f"d={d:4d}  max abs error = {np.max(np.abs(ln - ex)):.2e}")
    for a in [0.0, 0.5, -0.5]:
        print(f"\n## a = {a}")
        lns = {d: log_norms(d, a) for d in ds}
        print("# (2) diagonal, v=1.0: max_{|w|=rho} E|P_v(w)|^2, normalised vs unnormalised weight")
        print("#   d    E|P_v(0)|^2   rho=1: norm / unnorm      rho=2: norm / unnorm      rho=3: norm / unnorm")
        for d in ds:
            ln = lns[d]
            row = [np.exp(log_kernel(d, a, ln, 1.0, np.array([0j]), 1.0, np.array([0j])))[0]]
            for rho in [1.0, 2.0, 3.0]:
                w = rho * ang
                nm = np.exp(log_kernel(d, a, ln, 1.0, w, 1.0, w).max())
                un = np.exp(log_kernel(d, a, ln, 1.0, w, 1.0, w, normalised=False).max())
                row += [nm, un]
            print(f"{d:5d}  {row[0]:10.4f}   " + "   ".join(f"{row[i]:9.3f} / {row[i+1]:10.3e}" for i in (1, 3, 5)))
        print("# (3) off-diagonal, v=0.3, rho=2: G = max_{|w|=|w'|=2} |E P_v(w) conj P_v'(w')|;"
              " c_eff = -log(G)/(sqrt(d)*dist)")
        W, Wp = np.meshgrid(2.0 * ang, 2.0 * ang)
        W, Wp = W.ravel(), Wp.ravel()
        for vp in [0.5, 0.8, 1.3]:
            dist = dist_R(0.3, vp, a)
            line = []
            for d in ds:
                lg = log_kernel(d, a, lns[d], 0.3, W, vp, Wp).max()
                line.append(f"d={d}: G={np.exp(lg):.2e}, c_eff={-lg / (np.sqrt(d) * dist):.2f}")
            print(f"v'={vp}, dist_g={dist:.3f}:  " + "; ".join(line))


if __name__ == "__main__":
    main()
