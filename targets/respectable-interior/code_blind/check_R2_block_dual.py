"""Optimized dual lower bound for d(Psi_r), Psi_r = diag(eps U, s_r), s_r = V_{-r}(conj z)  (evidence; certified up to quadrature).
For block-diagonal Psi the dual may be taken block-diagonal (pinching does not increase the trace norm and preserves H^{p'}_0):
    d(Psi_r) = sup { Re(eps<U,G1> + <s_r,g2>) / || ||G1||_{S_1} + |g2| ||_{p'} : G1 in H^{p'}_0(M_2), g2 in H^{p'}_0 }.
Compared with the Hankel estimate HL (check_R2_block_hankel.py) and the ceiling T = (1 + eps^p ||H_U||^p)^{1/p} (Remark 2.6)."""
import os
import sys
import time
import numpy as np
from scipy.optimize import minimize
from bnp_weird import build_U
from dual import DualProblem
from hankel import HankelProblem


class BlockDual:
    def __init__(self, P1, s, p, K):
        self.P1H = np.conj(np.transpose(P1, (0, 2, 1)))
        self.P1, self.s = P1, s
        self.M, self.p, self.pp, self.K = P1.shape[0], p, p / (p - 1), K
        self.dR1 = 0.5 * self.an(self.P1H)
        self.dR2 = 0.5 * self.an(np.conj(s))
        self.n1 = 4 * K

    def an(self, g):
        return (np.fft.fft(g, axis=0) / self.M)[1: self.K + 1]

    def syn(self, c, shape):
        X = np.zeros((self.M,) + shape, dtype=complex)
        X[1: self.K + 1] = c
        return np.fft.ifft(X, axis=0) * self.M

    def unpack(self, x):
        K, n1 = self.K, self.n1
        z = x[: (n1 + K)] + 1j * x[(n1 + K):]
        return z[:n1].reshape(K, 2, 2), z[n1:]

    def parts(self, c1, c2):
        G1, g2 = self.syn(c1, (2, 2)), self.syn(c2, ())
        R = np.real(np.mean(np.trace(self.P1 @ G1, axis1=1, axis2=2)) + np.mean(self.s * g2))
        tn1, W1 = DualProblem.trace_norm_and_polar(G1)
        ag = np.abs(g2)
        ph = np.where(ag > 0, g2 / np.maximum(ag, 1e-300), 0)
        return G1, g2, R, tn1 + ag, W1, ph

    def value_grad(self, x):
        c1, c2 = self.unpack(x)
        _, _, R, tn, W1, ph = self.parts(c1, c2)
        pp = self.pp
        Nn = np.mean(tn ** pp)
        w = pp * tn ** (pp - 1) * 0.5
        dN1, dN2 = self.an(w[:, None, None] * W1), self.an(w * ph)
        a = Nn ** (-1 / pp)
        bcoef = R * (1 / pp) * Nn ** (-1 / pp - 1)
        d1 = self.dR1 * a - bcoef * dN1
        d2 = self.dR2 * a - bcoef * dN2
        g = 2 * np.concatenate([d1.ravel(), d2])
        return -R * a, -np.concatenate([g.real, g.imag])

    def value(self, c1, c2):
        _, _, R, tn, _, _ = self.parts(c1, c2)
        return R / np.mean(tn ** self.pp) ** (1 / self.pp)

    def maximize(self, inits, maxiter=6000):
        best, bc = -np.inf, None
        for c1, c2 in inits:
            z = np.concatenate([c1.ravel(), c2])
            res = minimize(self.value_grad, np.concatenate([z.real, z.imag]), jac=True, method="L-BFGS-B",
                           options={"maxiter": maxiter, "maxfun": 4 * maxiter, "ftol": 1e-15, "gtol": 1e-12})
            v = self.value(*self.unpack(res.x))
            if v > best:
                best, bc = v, self.unpack(res.x)
        return best, bc


def setup(p, a, b, eps, r):
    pp = p / (p - 1)
    K = int(16 / (1 - r))
    M = int(2 ** np.ceil(np.log2(max(16 * K, 4096))))
    d = build_U(a, b, M=M, verbose=False)
    zeta, U, GU = d["zeta"], d["U"], d["G_U"]
    s = np.conj((zeta + r) / (1 + r * zeta)) * (1 - r * r) ** (1 / p) * (1 + r * zeta) ** (-2 / p)
    bd = BlockDual(eps * U, s, p, K)
    cU = bd.an(GU)
    cS = bd.an(zeta * (1 - r * r) ** (1 / pp) * (1 + r * zeta) ** (-2 / pp))
    return bd, zeta, U, GU, s, cU, cS, K, M


if __name__ == "__main__":
    p, a, b, eps = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    rs = [float(x) for x in sys.argv[5:]]
    q, pp = 2 * p / (p - 2), p / (p - 1)
    dU = build_U(a, b, M=4096, verbose=False)
    hU = HankelProblem(dU["U"], q, 64).maximize(restarts=4)[0]
    T = (eps ** p * hU ** p + 1) ** (1 / p)
    for r in rs:
        t0 = time.time()
        bd, zeta, U, GU, s, cU, cS, K, M = setup(p, a, b, eps, r)
        grid = [(np.cos(th) * cU, np.sin(th) * cS) for th in np.linspace(0.05, 1.52, 60)]
        vals = [bd.value(*c) for c in grid]
        vinit = max(vals)
        LB, (c1, c2) = bd.maximize([grid[int(np.argmax(vals))]], maxiter=int(os.environ.get("MAXIT", 4000)))
        UB0 = np.mean(np.maximum(eps, np.abs(s)) ** p) ** (1 / p)
        G1, g2 = bd.syn(c1, (2, 2)), bd.syn(c2, ())
        sv = np.linalg.svd(G1, compute_uv=False)
        wgt = (sv.sum(1) + np.abs(g2)) ** pp
        ratio = sv[:, 1] / np.maximum(sv[:, 0], 1e-300)
        print(f"p={p} (a,b)=({a},{b}) eps={eps} r={r}: K={K} M={M}  two-block init LB={vinit:.6f}  optimized LBblk={LB:.6f}  "
              f"UB0=||Psi||_p={UB0:.6f}  T={T:.6f}  G1-block s2/s1: weighted mean {np.sum(wgt * ratio) / np.sum(wgt):.4f}, "
              f"max {ratio.max():.4f}  [{time.time() - t0:.0f}s]", flush=True)
