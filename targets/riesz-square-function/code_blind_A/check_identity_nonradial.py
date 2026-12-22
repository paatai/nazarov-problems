"""Theorem 2 for a NON-radial density: mu = sum_i c_i exp(-|y-a_i|^2/(2 sig_i^2)) dy, a_i on the x_1-axis.

(b) pointwise: iint B_x dmu dmu by Monte Carlo (importance sampling near x) versus the mode sum;
(a) int |R mu|^2 dmu (closed form of R mu) versus 1/(2(s-1)) int (mode sum) dmu, by 2-d quadrature.
"""
import numpy as np
from scipy.special import ive, hyp1f1, gamma, eval_gegenbauer
from check_identity_radial import dimH, bl

def modes(xs, comps, d, s, Lmax=40):
    """sum_{l,m} int b_l |M_lm(x,.)|^2 dtau at the points xs (n x d array)."""
    S = 2 * np.pi ** (d / 2) / gamma(d / 2)
    h = 0.07; t = np.arange(-25 / (d - s) - 1, 3.0, h); rho = np.exp(t)
    dt = 0.12; tau = np.arange(0, 32, dt) + dt / 2
    E = np.exp(-1j * np.outer(tau, t))
    B = [bl(l, tau, s, d) for l in range(Lmax)]
    out = np.zeros(len(xs))
    for n, x in enumerate(xs):
        V = [np.asarray(a) - x for a, c, sg in comps]
        N = [np.linalg.norm(v) for v in V]
        for l in range(Lmax):
            m = []
            for (a, c, sg), v, nv in zip(comps, V, N):
                z = rho * nv / sg ** 2
                g = rho ** (d - s) * np.exp(-(rho - nv) ** 2 / (2 * sg ** 2)) * z ** (1 - d / 2) * ive(l + d / 2 - 1, z)
                m.append(c * (2 * np.pi) ** (d / 2) * h * (E @ g))
            tot = 0
            for i in range(len(comps)):
                for j in range(len(comps)):
                    u = np.clip(V[i] @ V[j] / (N[i] * N[j]), -1, 1)
                    P = np.cos(l * np.arccos(u)) if d == 2 else eval_gegenbauer(l, d / 2 - 1, u) / eval_gegenbauer(l, d / 2 - 1, 1.0)
                    tot = tot + (m[i] * np.conj(m[j])).real * P
            v = 2 * dt * np.sum(B[l] * tot) * dimH(l, d) / S
            out[n] += v
            if l > 6 and abs(v) < 1e-11 * abs(out[n]):
                break
    return out

def dens(y, comps):
    return sum(c * np.exp(-np.sum((y - np.asarray(a)) ** 2, -1) / (2 * sg ** 2)) for a, c, sg in comps)

def Rmu(x, comps, d, s):
    a = s - 1; r = 0
    for a0, c, sg in comps:
        w = (x - np.asarray(a0)) / sg
        amp = (2 * np.pi) ** (d / 2) * 2 ** (-a / 2) * gamma((d - a) / 2) / gamma(d / 2) / d
        r = r + c * sg ** (d - s) * amp * w * hyp1f1(a / 2 + 1, d / 2 + 1, -np.sum(w ** 2, -1) / 2)[..., None]
    return r

def mc(x, comps, d, s, n, rng):
    tot = []
    for _ in range(n):
        N = 250000
        def smp():
            ws = np.array([c * sg ** d for a, c, sg in comps]); ws = ws / ws.sum()
            pick = rng.random(N)
            y = np.empty((N, d)); e = 0
            k = rng.choice(len(comps), size=N, p=ws)
            for i, (a, c, sg) in enumerate(comps):
                I = k == i; y[I] = np.asarray(a) + sg * rng.standard_normal((I.sum(), d))
            J = pick < 0.5
            dirn = rng.standard_normal((J.sum(), d)); dirn /= np.linalg.norm(dirn, axis=1)[:, None]
            rr = np.sqrt(2 * rng.gamma((d - s) / 2, size=J.sum()))
            y[J] = x + rr[:, None] * dirn
            f = dens(y, comps)
            mass = sum(c * (2 * np.pi) ** (d / 2) * sg ** d for a, c, sg in comps)
            R = np.linalg.norm(y - x, axis=1)
            S = 2 * np.pi ** (d / 2) / gamma(d / 2)
            hn = R ** (-s) * np.exp(-R ** 2 / 2) / (S * 2 ** ((d - s) / 2 - 1) * gamma((d - s) / 2))
            return y - x, f / (0.5 * f / mass + 0.5 * hn)
        y, wy = smp(); z, wz = smp()
        p = np.linalg.norm(y, axis=1); q = np.linalg.norm(z, axis=1); r = np.linalg.norm(y - z, axis=1)
        B = (p ** (-s - 1) * (r ** (1 - s) - q ** (1 - s)) + q ** (-s - 1) * (r ** (1 - s) - p ** (1 - s))
             + (s - 1) * (np.sum(y * (y - z), 1) / (p * r) ** (s + 1) + np.sum(z * (z - y), 1) / (q * r) ** (s + 1)))
        tot.append(np.mean(B * wy * wz))
    tot = np.array(tot)
    return tot.mean(), tot.std() / np.sqrt(len(tot))

if __name__ == "__main__":
    rng = np.random.default_rng(20261221)
    for d, s in [(3, 1.5), (4, 2.0), (5, 2.5)]:
        e1 = np.eye(d)[0]
        comps = [(-0.8 * e1, 1.0, 0.7), (1.3 * e1, 0.6, 0.45)]
        S2 = 2 * np.pi ** ((d - 1) / 2) / gamma((d - 1) / 2)
        a1, w1 = np.polynomial.legendre.leggauss(26); a2, w2 = np.polynomial.legendre.leggauss(14)
        X1 = 4.2 * a1 - 0.3; W1 = 4.2 * w1; X2 = 2.0 * (a2 + 1); W2 = 2.0 * w2 * X2 ** (d - 2) * S2
        G1, G2 = np.meshgrid(X1, X2, indexing="ij"); W = np.outer(W1, W2).ravel()
        pts = np.zeros((G1.size, d)); pts[:, 0] = G1.ravel(); pts[:, 1] = G2.ravel()
        f = dens(pts, comps)
        keep = W * f > 1e-9 * (W * f).max()
        pts, W, f = pts[keep], W[keep], f[keep]
        lhs = np.sum(W * f * np.sum(Rmu(pts, comps, d, s) ** 2, 1))
        rhs = np.sum(W * f * modes(pts, comps, d, s)) / (2 * (s - 1))
        print(f"d={d} s={s} (a): int|R mu|^2 dmu={lhs:.9g}  mode side={rhs:.9g}  rel.diff={rhs/lhs-1:.1e}", flush=True)
        for x in [np.zeros(d), np.array([1.0, 0.5] + [0] * (d - 2))]:
            m = modes(x[None, :], comps, d, s)[0]
            v, er = mc(x, comps, d, s, 14, rng)
            print(f"    (b) at x={x[:2]}..: MC iint B_x = {v:.6g} +- {er:.2g}   mode sum = {m:.6g}   dev/err = {(v-m)/er:.2f}", flush=True)
