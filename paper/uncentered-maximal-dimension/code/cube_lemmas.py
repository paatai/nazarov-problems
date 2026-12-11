"""Hostile audit of constructor F, part 3: Lemmas F5, F6 and Proposition F7
(cubes).  Evidence only.

For the cube norm and f = 1_Q, Q = [-1,1]^n, the constraint ||x - c||_inf <= lam r
is a product constraint, so
    M_lam 1_Q(x) = sup_r prod_i max_{|c_i - x_i| <= lam r} |[c_i-r, c_i+r] cap [-1,1]|/(2r),
and the inner maximum is attained at c_i = clip(0, x_i - lam r, x_i + lam r).
In one dimension, for f even and non-increasing in |x|, the window average is
even and non-increasing in the centre, so M_lam f(x) = sup_r avg(max(0,|x|-lam r), r).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 cube_lemmas.py
"""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

rng = np.random.default_rng(11)
RG = np.exp(np.linspace(np.log(1e-3), np.log(1e3), 4000))


def M_cube_indicator(X, lam):
    """M_lam 1_Q at the rows of X (Q = [-1,1]^n, cube norm)."""
    best = np.zeros(len(X))
    for r in RG:
        c = np.clip(0.0, X - lam * r, X + lam * r)
        ov = np.clip(np.minimum(c + r, 1) - np.maximum(c - r, -1), 0, None) / (2 * r)
        best = np.maximum(best, ov.prod(1))
    return best


def f5():
    print("Lemma F5(a): 1D, M_lam 1_[0,1](x) = (1+lam)/(2x) for x >= 1 (brute force over r)")
    worst = 0.0
    for lam in (0.1, 0.5, 0.9):
        x = np.linspace(1, 30, 300)
        X = (2 * x - 1)[:, None]          # [0,1] -> [-1,1]: x -> 2x - 1
        m = M_cube_indicator(X, lam)
        worst = max(worst, np.abs(m - (1 + lam) / (2 * x)).max())
    print("  max |brute - formula| = %.2e" % worst)
    for lam in (0.3, 0.7):
        for p in (1.5, 3, 10):
            val = 1 + 2 * quad(lambda x: ((1 + lam) / (2 * x)) ** p, 1, np.inf)[0]
            print("  lam=%.1f p=%4.1f  ||M 1_[0,1]||_p^p = %.6f  formula 1+2((1+lam)/2)^p/(p-1) = %.6f"
                  % (lam, p, val, 1 + 2 * ((1 + lam) / 2) ** p / (p - 1)))

    print("Lemma F5(b): sup of M_lam 1_Q off Q (Monte Carlo points near Q) vs (1+lam)/2")
    for n in (1, 2, 3, 6):
        for lam in (0.3, 0.8):
            X = rng.uniform(-1.6, 1.6, (6000, n))
            X = X[np.abs(X).max(1) > 1]
            # put some points very close to the faces
            Xf = X.copy()
            i = np.abs(Xf).argmax(1)
            Xf[np.arange(len(Xf)), i] = np.sign(Xf[np.arange(len(Xf)), i]) * (1 + 1e-6)
            m = max(M_cube_indicator(X, lam).max(), M_cube_indicator(Xf, lam).max())
            print("  n=%d lam=%.1f  max M off Q = %.6f   (1+lam)/2 = %.6f" % (n, lam, m, (1 + lam) / 2))


def f6():
    print("Lemma F6: D(s) = |{M_lam 1_Q > s} minus Q| >= ((1+lam) - 2s)|Q| (Monte Carlo)")
    for n in (1, 2, 3, 4):
        for lam in (0.3, 0.8):
            for s in (0.3, 0.5, 0.7, 0.85):
                if s >= (1 + lam) / 2:
                    continue
                L = 1 + 1.2 * (1 + lam) / s ** (1.0 / n)
                N = 20000
                X = rng.uniform(-L, L, (N, n))
                out = np.abs(X).max(1) > 1
                m = M_cube_indicator(X[out], lam)
                Dhat = (m > s).sum() / N * (2 * L) ** n
                edge = (np.abs(X[out]).max(1) > 0.95 * L) & (m > s)
                lower = ((1 + lam) - 2 * s) * 2 ** n
                print("  n=%d lam=%.1f s=%.2f  D/|Q| = %.3f   claimed lower %.3f   %s"
                      % (n, lam, s, Dhat / 2 ** n, lower / 2 ** n,
                         "ok" if Dhat >= lower * 0.97 and not edge.any() else "CHECK"))
    print("1D exact: D(s) = 2((1+lam)/s - 2) >= 2((1+lam) - 2s) iff s <= (1+lam)/2;"
          " two-level remark for 1_Q (theta = (1+lam)/4):")
    r1 = lambda lam: 1 - lam + lam * np.log(2 * lam / (1 + lam))
    worst = 0.0
    for lam in np.linspace(0.05, 0.99, 50):
        th = (1 + lam) / 4
        for t in np.linspace(0.01, 0.999, 200):
            u = max(1.0, (1 + lam) / t - 1)
            B = t * 2 * u * r1(lam)           # 1D: B(t) = t Out_lam((-u,u))
            v = max(1.0, (1 + lam) / (th * t) - 1)
            D = 2 * (v - 1)
            worst = max(worst, B / (3 * (1 - lam) * (3 + lam) / (1 + lam) * t * D))
    print("  max B(t) / [3(1-lam)((3+lam)/(1+lam)) t D(theta t)] = %.4f (must be <= 1)" % worst)


# ------------------------------------------------------------- Prop F7 in 1D
def f7(theta=0.6, lam=0.5, eps1=0.1, R=50.0, eta=1e-6, C=10.0, A=2.5):
    print("Proposition F7 in n = 1: theta=%.2f lam=%.2f h=theta(1+eps1)=%.3f R=%g eta=%g C=%g A=%g"
          % (theta, lam, theta * (1 + eps1), R, eta, C, A))
    h = theta * (1 + eps1)
    gam = lam * np.log((1 + lam) / lam)        # gamma_1(lam)

    def f(y):
        y = np.abs(y)
        phiQ = np.clip(1 - np.maximum(y - 1, 0) / eta, 0, 1)
        phiW = np.clip(1 - np.maximum(y - R, 0) / eta, 0, 1)
        return np.maximum(phiQ, h * phiW)

    def F(x):
        """antiderivative of f, odd, F(0) = 0 (exact, piecewise quadratic)"""
        s = np.sign(x)
        y = np.abs(x)
        out = np.minimum(y, 1.0)                                   # f = 1 on [0,1]
        # ramp of phi_Q on [1, 1+eta] above level h: phiQ >= h for y <= 1 + eta(1-h)
        a = 1 + eta * (1 - h)
        z = np.clip(y, 1, a) - 1
        out = out + z - z ** 2 / (2 * eta)
        # level h on [a, R]
        out = out + h * (np.clip(y, a, R) - a)
        # ramp of h phi_W on [R, R + eta]
        z = np.clip(y, R, R + eta) - R
        out = out + h * (z - z ** 2 / (2 * eta))
        return s * out

    rgrid = np.exp(np.linspace(np.log(1e-9), np.log(1e4), 6000))

    def M(x):
        c = np.maximum(0.0, abs(x) - lam * rgrid)
        avg = (F(c + rgrid) - F(c - rgrid)) / (2 * rgrid)
        k = int(np.argmax(avg))
        lo, hi = rgrid[max(k - 1, 0)], rgrid[min(k + 1, len(rgrid) - 1)]
        rr = np.linspace(lo, hi, 400)
        c = np.maximum(0.0, abs(x) - lam * rr)
        return max(avg[k], ((F(c + rr) - F(c - rr)) / (2 * rr)).max())

    def edge(level, a, b):
        """sup{x in [a,b] : M(x) > level}, M non-increasing in |x|"""
        if M(b) > level:
            return b
        for _ in range(60):
            mid = (a + b) / 2
            if M(mid) > level:
                a = mid
            else:
                b = mid
        return a

    t0 = h + (1 - h) * (1 + lam) / 2
    eps2 = (1 + eta) * (1 + lam) / (R - 2)
    t1 = max(t0, (1 + eps1) * (1 + lam) / 2 + eps2 / theta)
    tlow = max(t1, 1 - (1 - h) * (1 + lam) * (1 - lam) / (8 * gam))
    print("  t0=%.4f t1=%.4f, levels of the proof: (%.4f, 1)" % (t0, t1, tlow))
    for t in np.linspace(tlow + 0.002, 0.998, 6):
        u = edge(t, 1.0, 1.0 + 2 * eta)
        e = R + eta * (1 - theta * t / h)
        v = edge(theta * t, R - 1.0, R + 5.0)
        D = 2 * max(v - e, 0.0)
        # Phi, I, |U_t|
        Phi = 2 * ((1 - t) + eta * (1 - t) ** 2 / 2)
        ys = np.linspace(1, u, 20001)
        I = 2 * np.trapezoid(np.clip(t - f(ys), 0, None) ** 2, ys)
        Ut = 2 * u

        # B(t) = int_{U_t} (1/|S|) int_{S minus U_t} (t - f)_+
        def inner(c):
            dl = (u - abs(c)) / lam
            tot = 0.0
            for (a, b) in ((u, c + dl), (c - dl, -u)):
                if b > a:
                    yy = np.linspace(a, b, 4001)
                    tot += np.trapezoid(np.clip(t - f(yy), 0, None), yy)
            return tot / (2 * dl)
        cs = np.linspace(-u, u, 4001)[1:-1]
        B = np.trapezoid([inner(c) for c in cs], cs)
        rhs = (gam / 2) * Phi + C * t * D + A * np.sqrt(Ut * I)
        print("  t=%.4f  B=%.5f  (gam/2)Phi=%.5f  C t D(theta t)=%.2e  A|U|^.5 I^.5=%.2e   "
              "B > RHS: %s" % (t, B, (gam / 2) * Phi, C * t * D, A * np.sqrt(Ut * I), B > rhs))


if __name__ == "__main__":
    f5()
    f6()
    f7()
    f7(theta=0.9, lam=0.3, eps1=0.02, R=200.0, eta=1e-7, C=100.0)
