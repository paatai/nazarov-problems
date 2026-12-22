"""Hostile audit A: numerical minimisation over radial functions, n = 3, K = unit ball.

f = f_0 on |x| < 1 and f(x) = f_k rho_k/|x| on the shell t_k <= |x| < t_{k+1}, k >= 1 (rho_k = centre of the shell, logarithmic grid).
The profile 1/|x| inside a shell is harmonic, so near-extremal functions for p close to 3 are represented without artificial steps.
The average of f over B(x,r), |x| = rho, is linear in (f_k) and is computed from exact antiderivatives of the area
    pi t (r^2-(t-rho)^2)/rho   (|rho-r| <= t <= rho+r),      4 pi t^2   (t <= r-rho).
Minimised (L-BFGS, several starts) for each p:   (A) ||M_0 f||_p/||f||_p     (B) ||M_0 f - f||_p/||f||_p .
Printed for comparison: c_p = sup_r A_r(|x|^{-3/p})(e_1), an upper bound for the best constant A(3,p) (truncate |x|^{-3/p}).
The maximum over r is over a finite set of radii: M_0 f is slightly underestimated, the ratios are slightly too small.
usage: radial_audit.py support shells_per_efold number_of_radii p1,p2,...
"""
import sys
import numpy as np
from scipy.optimize import minimize

def weights(edges, rc, rho, r):
    a, b = edges[:-1], edges[1:]
    lo, hi = abs(rho - r), rho + r
    A, B = np.clip(a, lo, hi), np.clip(b, lo, hi)
    w = np.empty(len(a))
    P = lambda t: ((r*r - rho*rho)*t + rho*t*t - t**3/3)/(4*rho)                 # profile 1/t
    w[1:] = rc[1:len(a)]*(P(B[1:]) - P(A[1:]))
    G = lambda t: ((r*r - rho*rho)*t*t/2 + 2*rho*t**3/3 - t**4/4)/(4*rho)       # profile 1
    w[0] = G(B[0]) - G(A[0])
    q = r - rho
    if q > 0:
        w[1:] += rc[1:len(a)]*(np.minimum(b[1:], q)**2 - np.minimum(a[1:], q)**2)/2
        w[0] += min(1.0, q)**3/3
    return np.maximum(w, 0)*3/r**3

class Radial:
    def __init__(self, span, per_e, nr):
        n = max(4, int(np.log(span)*per_e)); h = np.log(span)/n
        self.edges = np.concatenate([[0.0], np.exp(h*np.arange(n+1))]); self.nf = n + 1
        ext = span*np.exp(h*np.arange(1, int(1.6/h)+2))
        self.all = np.concatenate([self.edges, ext])
        a, b = self.all[:-1], self.all[1:]
        self.rho = np.where(a > 0, np.sqrt(np.maximum(a, 1e-300)*b), 0.6)
        W = []
        for rho in self.rho:
            rs = np.concatenate([rho*np.exp(np.linspace(np.log(0.04), np.log(25), nr)), rho*np.linspace(0.9, 1.4, 12), [span + rho]])
            W.append([weights(self.edges, self.rho, rho, r) for r in rs])
        self.W = np.array(W); self.h = h
    def setp(self, p):
        a, b = self.all[:-1], self.all[1:]
        e = 3 - p
        J = np.log(b[1:]/a[1:]) if abs(e) < 1e-12 else (b[1:]**e - a[1:]**e)/e
        self.vol = np.concatenate([[1/3], self.rho[1:]**p*J]); self.p = p
        self.massw = np.concatenate([[1/3], self.rho[1:self.nf]*(self.edges[2:]**2 - self.edges[1:-1]**2)/2])*3
        T = self.all[-1]; S = self.edges[-1]
        x = np.exp(np.linspace(np.log(T), np.log(T*1e5), 500))
        self.tail = np.trapezoid((x + S)**(-3*p)*x**3, np.log(x))
    def F(self, f, diff):
        p = self.p
        V = self.W @ f; j = V.argmax(1); val = V[np.arange(len(j)), j]
        ff = np.concatenate([f, np.zeros(len(val) - len(f))]); use = val > ff; val = np.where(use, val, ff)
        g = val - ff if diff else val
        nf = np.sum(self.vol[:self.nf]*f**p); mass = self.massw @ f
        num = np.sum(self.vol*g**p) + mass**p*self.tail
        d = np.where(use, p*self.vol*g**(p-1), 0.0)
        gr = np.einsum('i,ik->k', d, self.W[np.arange(len(j)), j]) + p*mass**(p-1)*self.tail*self.massw
        gr -= d[:self.nf] if diff else 0.0
        if not diff: gr += np.where(use[:self.nf], 0.0, p*self.vol[:self.nf]*g[:self.nf]**(p-1))
        return num/nf, (gr - num/nf*p*self.vol[:self.nf]*f**(p-1))/nf

def cp(p):
    a = 3.0/p; r = np.linspace(0.3, 3, 27001); r = r[np.abs(r-1) > 1e-9]
    H = lambda t: (r*r-1)/4*t**(2-a)/(2-a) + 0.5*t**(3-a)/(3-a) - 0.25*t**(4-a)/(4-a) if abs(a-2) > 1e-9 else (r*r-1)/4*np.log(t) + 0.5*t - t*t/8
    v = 3*(H(1+r) - H(np.abs(1-r)) + np.maximum(r-1, 0)**(3-a)/(3-a))/r**3
    return max(1.0, v.max())

if __name__ == "__main__":
    span, per, nr = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); ps = [float(q) for q in sys.argv[4].split(",")]
    rng = np.random.default_rng(3); R = Radial(span, per, nr); r = R.rho[:R.nf]
    k = R.nf//2
    print(f"support |x| < {span:.0e}, {R.nf} shells, W {R.W.shape}; self test A_r(1/|x|)|x| at |x|={R.rho[k]:.3g}:",
          [round(float(R.W[k, i] @ (1/np.maximum(R.rho[:R.nf], 1))*R.rho[k]), 6) for i in (0, nr//3, nr//2)])
    for p in ps:
        R.setp(p); out = []
        for diff in (False, True):
            best = np.inf
            for f0 in (np.minimum(1, 1/r), np.minimum(1, r**(-3/p)), np.minimum(1, 1/r)*np.maximum(1 - r/span, 1e-3),
                       np.minimum(1, r**(-3/p))*np.exp(0.2*rng.normal(size=R.nf))):
                s0 = 3/p*np.log(np.maximum(r, 1))
                def obj(u):
                    f = np.exp(np.clip(u - s0, -200, 50)); v, g = R.F(f, diff); return np.log(v), g*f/v
                s = minimize(obj, np.log(f0) + s0, jac=True, method="L-BFGS-B", options={"maxiter": 400, "maxfun": 600})
                best = min(best, s.fun)
            out.append(np.exp(best/p))
        print(f"   p={p:5.2f}   inf ||M_0f||/||f|| ~ {out[0]:.6f}    inf ||M_0f-f||/||f|| ~ {out[1]:.6f}    c_p = {cp(p):.6f}", flush=True)
