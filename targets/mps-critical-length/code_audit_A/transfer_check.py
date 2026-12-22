"""Curated by Paata Ivanisvili

(A) Identity (3.7) of constructor_A.md for pairs (k, m) near the diagonal, where both sides are far above rounding errors, and its bound.
(B) The auditor's second proof of Theorem 1 (audit_hostile_A.md, Section 4): the McGehee-Pigno-Smith dual function F of the INTEGERS
    n_j = floor(lambda_j) on the circle R/Z, tested against f times the tent phi(t) = (2/L)(1-2|t|/L)_+, phi^(y) = (sin(pi L y/2)/(pi L y/2))^2, L <= 1.
    Checked: n_j strictly increasing; P(n) = int e(nt) F dt = 1/j (n = n_j) or 0 (other n), up to |E(n)| <= 4 kappa eps/(r(n)+1), r(n) = #{j : n_j < n};
    k Re int e(lambda_k t) F phi dt >= c_0 - (error), c_0 = (sin(pi L/2)/(pi L/2))^2.
"""
import numpy as np
from dual_check import setup

rng = np.random.default_rng(7); N = 64; j = np.arange(1, N+1); kap = 2+2**.5

def parts(lam, L, eps, M):                                                            # f_m, G_m on the circle of length L
    t = (np.arange(M)+.5)*L/M-L/2; bl = [np.arange(2**m-1, min(2**(m+1)-1, N)) for m in range(int(np.log2(N))+1)]
    f = [np.exp(-2j*np.pi*np.outer(t, lam[b]))@(1/j[b]) for b in bl]; G = [None]*len(f); tail = np.zeros(M, complex)
    for m in range(len(f)-1, -1, -1):
        G[m] = np.exp(-eps*tail); c = np.fft.fft(np.abs(f[m])); c[1:M//2] *= 2; c[M//2:] = 0; tail = tail+np.fft.ifft(c)
    return t, bl, f, G

def sets():
    dy = [0.0]
    while len(dy) < N: dy.append(dy[-1]+(1.5 if (len(dy) & (len(dy)-1)) == 0 else 1.0))
    return {"integers": np.arange(N)*1.0, "dilation 1.9": 1.9*np.arange(N), "dyadic jumps 1/2": np.array(dy), "random gaps [1,2]": np.cumsum(rng.uniform(1, 2, N)),
            "clusters, wide gaps": np.cumsum(np.where(rng.random(N) < .15, rng.uniform(1, 40, N), 1.0)), "gaps growing": np.cumsum(1+np.arange(N)**.7)}

if __name__ == "__main__":
    print("(A) identity (3.7): largest relative error over (k,m) in {(4,0),(8,1),(16,2),(32,3)}, smallest |value|, largest value/bound of the text")
    for L in (1.0, .37, .1, 2**.5):
        for nm, lam in sets().items():
            M = 2**14; eps = .1; t, dt, phi, psih, A, B = setup(L, M); _, bl, f, G = parts(lam, L, eps, M); err = 0; small = np.inf; rel = 0
            for k, m in ((4, 0), (8, 1), (16, 2), (32, 3)):
                g = G[m]-1; lhs = np.sum(np.exp(2j*np.pi*lam[k-1]*t)*f[m]*g*phi)*dt; s = np.arange(0, 600); gs = np.exp(-2j*np.pi*np.outer(s/L, t))@g*dt/L
                rhs = np.sum(gs*sum(psih(lam[k-1]-lam[i]+s/L)**2/j[i] for i in bl[m])); bound = L**-.5*eps*kap*(L+1)**.5*2**(-m/2)*B*(8+2*L)**.5/k
                err = max(err, abs(lhs-rhs)/abs(lhs)); small = min(small, abs(lhs)); rel = max(rel, abs(lhs)/bound)
            print(f"  L={L:.3f} {nm:20s} rel. error {err:.0e}, smallest |value| {small:.0e}, value/bound {rel:.1e}", flush=True)
    print("(B) second proof: integers floor(lambda_j), tent window")
    for L in (1.0, .37, .1):
        c0 = np.sinc(L/2)**2
        for nm, lam in sets().items():
            lam = lam+.37; n = np.floor(lam).astype(int); assert np.diff(n).min() >= 1; M = 2**15; eps = .1
            t, bl, f, G = parts(n.astype(float), 1.0, eps, M); F = sum(a*b for a, b in zip(f, G)); phi = 2/L*np.maximum(0, 1-2*np.abs(t)/L)
            r = np.arange(n[0]-60, n[-1]+60); P = np.exp(2j*np.pi*np.outer(r, t))@F/M; main = np.zeros(len(r)); main[n-r[0]] = 1/j; rk = np.array([np.sum(n < q) for q in r])
            q = np.max(np.abs(P-main)*(rk+1)); Q = np.exp(2j*np.pi*np.outer(lam, t))@(F*phi)/M
            print(f"  L={L:4} {nm:20s} sup|F| {np.abs(F).max():.2f}; max (r(n)+1)|E(n)| {q:.3f} <= {4*kap*eps:.2f}; min k Re int e(lambda_k t) F phi = {np.min(j*Q.real):.3f} (c_0 = {c0:.3f})", flush=True)
