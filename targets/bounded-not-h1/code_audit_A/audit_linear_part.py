# Curated by Paata Ivanisvili
# Audit of constructor_A.md (N180), general case D G(0) = L != 0, ||L|| = 0.9 (far from the perturbative regime):
# two-sided A, two ways to prescribe the data:
#   mode "trace": x = U h0 + (T 1_+ (Lx + B(x,x)))|_(0,oo), x_+(0) = h0 given (contraction in L^2 with constant ~ ||L||);
#   mode "kappa": (x - G(x))_+(0) = kappa given, x = U kappa + S(Lx + B(x,x)) (Theorem 3).
# For the computed x put kappa = (x - G(x))_+(0).  Checks:
#   (1) mode "kappa", kappa_n = eps a_n^{1/2} (in Ran A_+^{s-1/2} for all s<1, not in Ran A_+^{1/2}):
#       int_0^1|x'|^2 grows about linearly in N and sup|x| stays bounded                  (Theorem 1);
#       in mode "trace" kappa is not prescribed and the growth is faster (kappa leaves Ran A_+^{s-1/2}); only (2) is tested there;
#   (2) |A^-1/2 kappa|/(sqrt2 (1+g)) <= ||x'||_{L^2(0,oo)} <= |A^-1/2 kappa|/(sqrt2 (1-g)), g = Lipschitz constant ((9.3) and 10.3)
import numpy as np
rng = np.random.default_rng(11)
NM = 18
ap = 2.0**(-np.arange(NM))*rng.uniform(0.85, 1.2, NM); am = 2.0**(-np.arange(NM))*rng.uniform(0.85, 1.2, NM)
def orth(n): return np.linalg.qr(rng.standard_normal((n, n)))[0]
Lfull = orth(2*NM); u = rng.standard_normal(2*NM); u /= np.linalg.norm(u); Rb = orth(2*NM)

def run(N, q, eps, mode, tol=1e-13):
    idx = np.r_[np.arange(N), NM+np.arange(N)]
    L = q*Lfull[np.ix_(idx, idx)]; uu = u[idx]; R = Rb[np.ix_(idx, idx)]
    G = lambda x: x @ L.T + (x @ uu)[:, None]*(x @ R.T)
    a, b = ap[:N], am[:N]
    h0 = eps*np.sqrt(a)
    t = np.r_[0.0, np.geomspace(2.0**(-N-7), 300.0, 60*(N+15))]; d = np.diff(t)
    Ea = np.exp(-d[:, None]/a); Eb = np.exp(-d[:, None]/b)
    x = np.zeros((len(t), 2*N)); x[:, :N] = np.exp(-t[:, None]/a)*h0
    for it in range(1500):
        g = G(x); sl = np.diff(g, axis=0)/d[:, None]
        y = np.empty_like(x)
        e = (h0 - g[0, :N]) if mode == 'trace' else h0.copy(); y[0, :N] = g[0, :N] + e
        for j in range(len(d)):
            e = Ea[j]*e - a*sl[j, :N]*(1-Ea[j]); y[j+1, :N] = g[j+1, :N] + e
        e = np.zeros(N); y[-1, N:] = g[-1, N:]
        for j in range(len(d)-1, -1, -1):
            e = Eb[j]*e + b*sl[j, N:]*(1-Eb[j]); y[j, N:] = g[j, N:] + e
        err = np.abs(y-x).max(); x = y
        if err < tol: break
    g = G(x); dx = np.c_[(-x[:, :N]+g[:, :N])/a, (x[:, N:]-g[:, N:])/b]; m = t <= 1
    e2 = (dx**2).sum(1); kap = (x-g)[0, :N]
    return it, err, np.sqrt((x**2).sum(1)).max()/eps, np.trapezoid(e2[m], t[m])/eps**2, np.sqrt(np.trapezoid(e2, t))/eps, np.sqrt((kap**2/a).sum()/2)/eps

if __name__ == "__main__":
    q, eps = 0.9, 0.01
    gam = q + 2*eps*3            # crude Lipschitz bound of G on the range of x
    for mode in ("kappa", "trace"):
        print(f"mode {mode}")
        print("  N   it    resid    sup|x|/eps   int_0^1|x'|^2/eps^2    ||x'||/eps   K=|A^-1/2 kappa|/sqrt2/eps   ||x'||/K   allowed [%.3f, %.1f]" % (1/(1+gam), 1/(1-gam)))
        for N in (3, 6, 9, 12, 15):
            it, err, s, I, n1, K = run(N, q, eps, mode)
            print(f"{N:3d} {it:4d}  {err:.1e}   {s:8.4f}   {I:14.4f}   {n1:14.4f}   {K:14.4f}   {n1/K:12.4f}")
