# Curated by Paata Ivanisvili
# Test 4: Claim F / Theorem III.9.  A=(2-y)^4, N_6(x)=||(S-1)^4 x||_2^2+||x||_6^6.
# Adversarial search: minimize and maximize H_A(x)/N_6(x) over real x with M entries, ||x||_inf<=delta,
# by a gradient method (gradient: dH = tr Phi'(J) dJ - a sum dp/p), many starts (slow waves, waves at pi, noise).
# For comparison the same for A=(2-y)^6 with N_8 (there the claim is false by [III, Prop. 11.2]).
import numpy as np, sys
from scipy.optimize import minimize
from lib_audit import Weight
import numpy.polynomial.polynomial as Pl

class HA:
    def __init__(self, zeros, M):
        self.W = Weight(zeros); self.M = M
        self.pad = self.W.k + 3
        self.N = M // 2 + 2 * self.pad + 2       # sites
        self.dPhi = self.W.dPhi
        self.Phi = Pl.polyint(self.dPhi)
        self.a = 2 * self.W.nubar
        J0 = np.diag(np.ones(self.N - 1), 1) + np.diag(np.ones(self.N - 1), -1)
        self.J0 = J0
        self.pw0 = self.powers(J0)
    def powers(self, J):
        P = [np.eye(self.N)]
        for _ in range(len(self.Phi) - 1):
            P.append(P[-1] @ J)
        return P
    def val_grad(self, x):
        # x_j, j=0..M-1 : x_{2n}=2(p_n-1), x_{2n+1}=q_n, site n stored at index n+pad; p_n couples n-1,n
        N, pad = self.N, self.pad
        q = np.zeros(N); p = np.ones(N)
        ne = len(x[0::2]); no = len(x[1::2])
        p[pad:pad + ne] += x[0::2] / 2
        q[pad:pad + no] += x[1::2]
        J = np.diag(q) + np.diag(p[1:], 1) + np.diag(p[1:], -1)
        P = self.powers(J)
        sl = slice(1, N - 1)
        # the boundary of the finite section is at distance >= pad from the support, both sections agree there
        val = sum(c * (np.trace(P[j]) - np.trace(self.pw0[j])) for j, c in enumerate(self.Phi) if j > 0)
        val -= self.a * np.sum(np.log(p))
        D = sum(c * P[j] for j, c in enumerate(self.dPhi))
        gq = np.diag(D)
        gp = np.zeros(N); gp[1:] = 2 * np.diag(D, 1); gp -= self.a / p
        g = np.zeros_like(x)
        g[0::2] = gp[pad:pad + ne] / 2
        g[1::2] = gq[pad:pad + no]
        return val, g

def Nfun(x, mu):
    # ||(S-1)^mu x||^2 + ||x||_{mu+2}^{mu+2}
    e = np.concatenate([np.zeros(mu), x, np.zeros(mu)])
    y = np.diff(e, mu)
    # gradient: 2 (D^T y)
    c = np.array([1.0])
    for _ in range(mu):
        c = np.convolve(c, [1.0, -1.0])
    g = 2 * np.correlate(np.concatenate([y, np.zeros(0)]), c[::-1][::1], 'valid')[:0]
    # direct adjoint
    ga = np.zeros_like(e)
    for i, ci in enumerate(c[::-1]):
        ga[i:i + len(y)] += 2 * ci * y
    ga = ga[mu:mu + len(x)]
    r = mu + 2
    return y @ y + np.sum(np.abs(x) ** r), ga + r * np.abs(x) ** (r - 1) * np.sign(x)

def search(zeros, mu, M, delta, starts, rng, sign=1, maxiter=400):
    H = HA(zeros, M)
    best = None
    def obj(z):
        x = delta * np.tanh(z)
        h, gh = H.val_grad(x); n, gn = Nfun(x, mu)
        g = (gh - h / n * gn) / n * delta / np.cosh(z) ** 2
        return sign * h / n, sign * g
    for st in range(starts):
        kind = st % 4
        j = np.arange(M)
        env = np.sin(np.pi * (j + 1) / (M + 1)) ** 4
        w = sum(rng.normal() * np.cos(rng.uniform(0, 12) * j / M * 2 * np.pi + rng.uniform(0, 7)) for _ in range(4))
        w2 = sum(rng.normal() * np.cos(rng.uniform(0, 12) * j / M * 2 * np.pi + rng.uniform(0, 7)) for _ in range(4))
        x0 = env * w * delta * 0.3
        if kind == 1:
            x0 = x0 + (-1.0) ** j * env * w2 * delta ** 2
        if kind == 2:
            x0 = env * (w + (-1.0) ** j * w2) * delta * 0.2
        if kind == 3:
            x0 = env * delta * rng.normal(size=M) * 0.3
        x0 = np.clip(x0, -0.95 * delta, 0.95 * delta)
        z0 = np.arctanh(x0 / delta)
        r = minimize(obj, z0, jac=True, method='L-BFGS-B', options={'maxiter': maxiter, 'maxfun': maxiter * 2})
        v = sign * r.fun
        if best is None or sign * v < sign * best[0]:
            best = (v, delta * np.tanh(r.x))
    return best

if __name__ == '__main__':
    rng = np.random.default_rng(2)
    # gradient check
    H = HA([2] * 4, 30)
    x = 0.1 * rng.normal(size=30)
    v, g = H.val_grad(x)
    gn = np.array([(H.val_grad(x + 1e-6 * e)[0] - H.val_grad(x - 1e-6 * e)[0]) / 2e-6 for e in np.eye(30)])
    n, gg = Nfun(x, 4)
    gnn = np.array([(Nfun(x + 1e-6 * e, 4)[0] - Nfun(x - 1e-6 * e, 4)[0]) / 2e-6 for e in np.eye(30)])
    print('gradient errors', np.max(np.abs(g - gn)), np.max(np.abs(gg - gnn)))
    for zeros, mu, name in (([2] * 4, 4, '(2-y)^4'),):
        for delta in (0.05, 0.1, 0.2):
            for M in (60, 120, 240):
                lo = search(zeros, mu, M, delta, 12, rng, 1, 300)
                hi = search(zeros, mu, M, delta, 6, rng, -1, 200)
                x = lo[1]
                print(f"{name} delta={delta} M={M}: min H/N={lo[0]:.4f} (sup|x|={np.max(np.abs(x)):.3f}, part l^r: {np.sum(np.abs(x)**(mu+2))/Nfun(x,mu)[0]:.2f}) max H/N={hi[0]:.4f}", flush=True)
