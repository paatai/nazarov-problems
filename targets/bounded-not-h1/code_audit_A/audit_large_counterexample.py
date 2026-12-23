# Curated by Paata Ivanisvili
# Audit of constructor_A.md (N180): the word "small" cannot be dropped in the converse.
# A = diag(1; -2^-n), n = 1..N  (injective, A_+ has rank one, so Ran A_+ is closed),
# B(x,x)_0 = 0,  B(x,x)_n = x_0 x_n + eps_n x_0^2   (bounded bilinear, eps in l^2).
# x_0 = R e^{-t}, R > 1;  x_n' = 2^n[(1-x_0) x_n - eps_n x_0^2].  With Phi(t) = t - R(1-e^{-t}) the bounded solution is
#   x_n(t) = 2^n eps_n int_t^oo exp(-2^n (Phi(tau)-Phi(t))) x_0(tau)^2 dtau,   eps_n chosen so that x_n(0) = 2^{-n/2}.
# Expected: sup|x| bounded, exponential decay, int_0^1 |x'|^2 grows linearly in N.
# All exponentials are scaled by exp(2^n min Phi) to avoid overflow; only ratios enter.
import numpy as np

R = 4.0
Phi = lambda t: t - R*(1-np.exp(-t))
tmin = np.log(R)                 # minimum of Phi

def grid(n):
    lam = 2.0**n
    near0 = np.concatenate([[0.0], np.geomspace(1e-4/lam, 1.0, 4000)])
    c = np.linspace(-12, 12, 6001)/np.sqrt(lam)
    nearm = tmin + c[(tmin + c > 0)]
    far = np.linspace(0, 60, 60001)
    return np.unique(np.concatenate([near0, nearm, far]))

def mode(n):
    """returns t, x_n(t), x_n'(t), log eps_n"""
    lam = 2.0**n
    t = grid(n); x0 = R*np.exp(-t); ph = Phi(t)
    # J(t) = int_t^oo exp(-lam(Phi(tau)-Phi(t))) x0^2 dtau by backward recursion with exact linear-exponential cells
    J = np.zeros_like(t); J_log = np.full_like(t, -np.inf)   # log J
    for i in range(len(t)-2, -1, -1):
        h = t[i+1]-t[i]; s = lam*(ph[i+1]-ph[i])
        cell = 0.5*(x0[i]**2 + x0[i+1]**2)*h*(1-s/2+s*s/6 if abs(s) < 1e-6 else (1-np.exp(-s))/s if s < 700 else 1/s) if s > -700 else 0.0
        a = np.log(cell) if cell > 0 else -np.inf
        b = J_log[i+1] - s
        J_log[i] = np.logaddexp(a, b)
    log_eps = -0.5*n*np.log(2) - np.log(lam) - J_log[0]
    xn = np.exp(log_eps + np.log(lam) + J_log)
    dxn = lam*((1-x0)*xn - np.exp(log_eps)*x0**2)
    return t, xn, dxn, log_eps

if __name__ == "__main__":
    tot = 0.0; ts = np.linspace(0, 12, 2401); acc = np.zeros_like(ts); s_eps = 0.0
    print(" n   x_n(0)*2^(n/2)   log10(eps_n)   int_0^1|x_n'|^2   partial sum   sup_t (sum_{m<=n} x_m^2)^(1/2)")
    for n in range(1, 21):
        t, xn, dxn, le = mode(n)
        m = t <= 1.0
        e = np.trapezoid(dxn[m]**2, t[m]); tot += e
        acc += np.interp(ts, t, xn)**2
        print(f"{n:3d}   {xn[0]*2**(n/2):10.6f}   {le/np.log(10):14.3f}   {e:12.5f}   {tot:12.5f}   {np.sqrt(acc.max()):10.5f}")
    # residual of the integrated equation x_n(t) - x_n(0) = int_0^t x_n' and an independent backward ODE solve
    from scipy.integrate import solve_ivp
    for n in (1, 3, 5):
        t, xn, dxn, le = mode(n)
        F = np.r_[0.0, np.cumsum(0.5*(dxn[1:]+dxn[:-1])*np.diff(t))]
        e = np.exp(le); lam = 2.0**n
        f = lambda s, y: lam*((1-R*np.exp(-s))*y - e*R*R*np.exp(-2*s))
        T = 12.0; sol = solve_ivp(f, (T, 0.0), [np.interp(T, t, xn)], rtol=1e-11, atol=1e-300, method="DOP853", t_eval=[1.0, 0.1, 0.0])
        print(f"n={n}: max|x_n(t)-x_n(0)-int x_n'| = {np.abs(xn-xn[0]-F).max():.1e};  backward ODE / formula at t=1, 0.1, 0:",
              [f"{float(a/np.interp(b, t, xn)):.6f}" for a, b in zip(sol.y[0], (1.0, 0.1, 0.0))])
    print("decay: |x_-(t)| e^{t} at t = 3,6,9,12:", [float(np.sqrt(np.interp(s, ts, acc))*np.exp(s)) for s in (3, 6, 9, 12)])
    print("limit of int_0^1|x_n'|^2 predicted by the free decay with rate 2^n (R-1):", (R-1)/2)
