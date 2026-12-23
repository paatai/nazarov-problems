# Curated by Paata Ivanisvili
"""Monte Carlo tests for blind_reconstruction_A.md (they support the proofs, they are not part of them).

(A) Segment.  G(x) = F(x) exp(-x^2/2) = c * sum_k exp(-(x-s_k)^2) sqrt(ds) xi_k; the flux Phi_T is
    -(1/2 pi) * increment of arg G.  Variance against the exact double integral, and
    ell_T(theta) = log E exp(theta Phi_T); the differences ell_{2T}-ell_T divided by T estimate p_1.
(B) Circle.  n(r)-r^2 from the winding number of F on |z| = r; (2 pi r)^{-1} log E exp(theta (n-r^2))
    must approach the same p_1(theta) (Theorem 2 and (5.3)).
(C) Coupling (Lemma 3.3, planar noise).  Delta = Phi_F([-T,T]) - Phi_{F'}([-T,0]) - Phi_{F''}([0,T]):
    E exp(s|Delta|) must stay bounded when T grows, and E Delta = 0.
(D) The correlation bound (2.4), from the exact matrix elements.
"""
import math, sys, time
import numpy as np
from scipy.integrate import dblquad, quad
from scipy.special import eval_genlaguerre, gammaln

rng = np.random.default_rng(1961)
TWO_PI = 2 * math.pi


def cn(shape):
    return (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / math.sqrt(2)


def winding(V):
    """increment of the argument along the last axis"""
    return np.angle(V[:, 1:] * np.conj(V[:, :-1])).sum(axis=1)


def exact_var(T):
    f = lambda t: -(T - t) * math.log(-math.expm1(-t * t))
    a = quad(f, 0, min(1, T))[0] + (quad(f, 1, min(T, 12))[0] if T > 1 else 0)
    return a / (4 * math.pi ** 2)


def ell(phi, th):
    a = np.cosh(th * phi)                       # uses Phi ~ -Phi
    m = a.mean()
    return math.log(m), a.std() / m / math.sqrt(len(a))


def segment(Ts, thetas, M, dx=0.01, ds=0.4):
    print("(A) segment, M = %d" % M)
    c = (2 / math.pi) ** 0.25
    res = {}
    for T in Ts:
        s = np.arange(-4.4, T + 4.4, ds)
        x = np.linspace(0, T, int(round(T / dx)) + 1)
        A = (c * math.sqrt(ds) * np.exp(-(x[:, None] - s[None, :]) ** 2)).T
        phi = np.empty(M); done = 0
        while done < M:
            b = min(5000, M - done)
            phi[done:done + b] = -winding(cn((b, len(s))) @ A) / TWO_PI
            done += b
        res[T] = phi
        print("   T=%4.1f  Var = %.5f (exact %.5f)  " % (T, phi.var(), exact_var(T))
              + "  ".join("l(%g)=%.4f+-%.4f" % ((th,) + ell(phi, th)) for th in thetas))
    out = {}
    for T in Ts:
        if 2 * T in res:
            out[T] = [(ell(res[2 * T], th)[0] - ell(res[T], th)[0]) / T for th in thetas]
            print("   (l_%g - l_%g)/%g: " % (2 * T, T, T) + "  ".join("p1(%g)~%.4f" % z for z in zip(thetas, out[T])))
    s2 = 0.0586436213
    print("   sigma^2 theta^2/2:   " + "  ".join("%.4f" % (s2 * th * th / 2) for th in thetas))
    print("   theta^1.5/(3 sqrt2 pi): " + "  ".join("%.4f" % (th ** 1.5 / (3 * math.sqrt(2) * math.pi)) for th in thetas))
    return out


def circle(rs, thetas, M, dx=0.012):
    print("(B) circle, M = %d" % M)
    for r in rs:
        K = int(r * r + 7 * r + 12)
        k = np.arange(K)
        amp = np.exp(k * math.log(r) - gammaln(k + 1) / 2 - r * r / 2)
        n = int(math.ceil(TWO_PI * r / dx))
        t = np.linspace(0, TWO_PI, n + 1)
        A = amp[:, None] * np.exp(1j * k[:, None] * t[None, :])
        dev = np.empty(M); done = 0
        while done < M:
            b = min(2000, M - done)
            w = winding(cn((b, K)) @ A) / TWO_PI
            dev[done:done + b] = np.round(w) - r * r
            done += b
        ev = lambda th: np.exp(th * dev)
        print("   r=%.1f mean=%.4f Var/r=%.4f (c_1=0.3685)  " % (r, dev.mean(), dev.var() / r)
              + "  ".join("%.4f/%.4f" % (math.log(ev(th).mean()) / (TWO_PI * r), math.log(ev(-th).mean()) / (TWO_PI * r)) for th in thetas)
              + "   (theta/-theta)")


def coupling(Ts, ss, M, dx=0.01):
    """noise on the plane, discretized on a square grid of mesh g; strip |Im w| <= 3.6"""
    print("(C) one cut at 0, planar noise, M = %d" % M)
    g = 0.5
    for T in Ts:
        u = np.arange(-T - 3.75, T + 3.76, g) ; u = u - (u[np.argmin(abs(u))]) + g / 2   # no grid column on the cut
        v = np.arange(-3.5, 3.51, g)
        U, V = np.meshgrid(u, v, indexing="ij"); w = (U + 1j * V).ravel()
        x = np.linspace(-T, T, int(round(2 * T / dx)) + 1); i0 = len(x) // 2
        ker = (np.exp(x[None, :] * np.conj(w)[:, None] - np.abs(w)[:, None] ** 2 / 2 - x[None, :] ** 2 / 2)
               * g / math.sqrt(math.pi))
        left = w.real < 0
        D = np.empty(M); done = 0
        while done < M:
            b = min(1000, M - done)
            W, Wt = cn((b, len(w))), cn((b, len(w)))
            L1, R1 = W[:, left] @ ker[left], W[:, ~left] @ ker[~left]
            L2, R2 = Wt[:, left] @ ker[left], Wt[:, ~left] @ ker[~left]
            F, Fp, Fpp = L1 + R1, L1 + R2, L2 + R1
            D[done:done + b] = -(winding(F) - winding(Fp[:, :i0 + 1]) - winding(Fpp[:, i0:])) / TWO_PI
            done += b
        a = np.abs(D)
        print("   T=%4.1f  E Delta=%+.4f+-%.4f  E Delta^2=%.4f  " % (T, D.mean(), D.std() / math.sqrt(M), (D ** 2).mean())
              + "  ".join("E e^{%g|D|}=%.3f+-%.3f" % (s, np.exp(s * a).mean(), np.exp(s * a).std() / math.sqrt(M)) for s in ss)
              + "  max|D|=%.2f" % a.max())


def correlations():
    print("(D) (2.4): largest |E zeta_{a,k} conj zeta_{b,l}| for k,l<J at |a-b| = 6 sqrt J, against exp(-d^2/8)")
    for J in (1, 2, 3, 5, 8, 12):
        d = 6 * math.sqrt(J); x = d * d; best = -1e9
        for k in range(J):
            for l in range(k, J):
                lag = abs(eval_genlaguerre(k, l - k, x))
                best = max(best, 0.5 * (gammaln(k + 1) - gammaln(l + 1)) + (l - k) * math.log(d) - x / 2 + math.log(lag))
        print("   J=%2d  log max = %8.2f   -d^2/8 = %8.2f" % (J, best, -x / 8))
        assert best <= -x / 8


if __name__ == "__main__":
    t0 = time.time()
    scale = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    th = (0.5, 1, 2, 3)
    correlations()
    segment((2.0, 4.0, 8.0), th, int(400000 * scale))
    circle((2.0, 3.0, 4.0, 5.5), th, int(120000 * scale))
    coupling((1.0, 2.0, 4.0, 8.0), (1, 2, 4), int(60000 * scale))
    print("seconds: %.0f" % (time.time() - t0))
