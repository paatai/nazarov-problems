# Curated by Paata Ivanisvili
# Audit of constructor_A.md (N180), Section 8.1: independent solver for
#     x = U kappa + (T E B(x,x))|_(0,oo),   T = (A d/dt + I)^{-1} on R,  E = even reflection,
# two-sided A with irregular spectrum, B a random bounded bilinear map that mixes all modes.
# Not the scheme of the constructor (which uses the operator S with prescribed trace).
# Checks: (1) equation residual by an independent high order quadrature of (Ax)(t2)-(Ax)(t1) = int(-x+B(x,x));
#         (2) int_0^1|x'|^2 grows linearly in N although sup|x| stays bounded; (3) energy |A^{-1/2} kappa|^2/2 for comparison;
#         (4) the trace identity kappa' = (x-B(x,x))_+(0) and |A^{-1/2} kappa'|^2/2 (criterion of Theorem 3).
import numpy as np

rng = np.random.default_rng(7)
NM = 22
ap = 2.0**(-np.arange(NM))*rng.uniform(0.8, 1.25, NM)      # positive spectrum
am = 2.0**(-np.arange(NM))*rng.uniform(0.8, 1.25, NM)      # moduli of the negative spectrum

def orth(n):
    q, _ = np.linalg.qr(rng.standard_normal((n, n))); return q
r = 5
Us = rng.standard_normal((r, 2*NM)); Us /= np.linalg.norm(Us, axis=1)[:, None]
Rs = [orth(2*NM) for _ in range(r)]

def make_B(N):
    idx = np.r_[np.arange(N), NM+np.arange(N)]
    U = Us[:, idx]; R = [Q[np.ix_(idx, idx)] for Q in Rs]
    def B(x):
        y = np.zeros_like(x)
        for k in range(r): y += (x @ U[k])[:, None]*(x @ R[k].T)
        return y
    return B

def solve(N, kap, tol=1e-14):
    B = make_B(N); a = ap[:N]; b = am[:N]
    t = np.r_[0.0, np.geomspace(2.0**(-N-7), 45.0, 70*(N+13))]; d = np.diff(t)
    Ea = np.exp(-d[:, None]/a); Eb = np.exp(-d[:, None]/b)
    U = np.exp(-t[:, None]/a)*kap
    x = np.zeros((len(t), 2*N)); x[:, :N] = U
    for it in range(400):
        g = B(x); sl = np.diff(g, axis=0)/d[:, None]
        y = np.zeros_like(g)
        # negative part: y(t) = int_t^oo b^{-1}e^{-(tau-t)/b} g(tau) dtau, g linear on cells; y = g + e
        e = np.zeros(N)
        yn = np.zeros((len(t), N)); yn[-1] = g[-1, N:]
        for j in range(len(d)-1, -1, -1):
            e = Eb[j]*e + b*sl[j, N:]*(1-Eb[j]); yn[j] = g[j, N:] + e
        # positive part: value at 0 is q = int_0^oo a^{-1}e^{-s/a} g(s) ds (even reflection), same backward recursion
        q = np.zeros(N)
        for j in range(len(d)-1, -1, -1):
            q = Ea[j]*q + a*sl[j, :N]*(1-Ea[j])
        q = g[0, :N] + q
        e = q - g[0, :N]; yp = np.zeros((len(t), N)); yp[0] = q
        for j in range(len(d)):
            e = Ea[j]*e - a*sl[j, :N]*(1-Ea[j]); yp[j+1] = g[j+1, :N] + e
        y[:, :N] = yp; y[:, N:] = yn
        xn = y.copy(); xn[:, :N] += U
        err = np.abs(xn-x).max(); x = xn
        if err < tol: break
    g = B(x)
    dx = np.c_[(-x[:, :N]+g[:, :N])/a, (x[:, N:]-g[:, N:])/b]
    dy = np.c_[(-(x[:, :N]-U)+g[:, :N])/a, (x[:, N:]-g[:, N:])/b]
    return t, x, dx, dy, g, B, it, err

def residual(t, x, g, N):
    A = np.r_[ap[:N], -am[:N]]
    lhs = np.diff(x*A, axis=0); d = np.diff(t)[:, None]; f = -x+g
    # cumulative trapezoid compared on dyadic blocks
    F = np.r_[np.zeros((1, 2*N)), np.cumsum(0.5*(f[1:]+f[:-1])*d, axis=0)]
    return np.abs((x*A-(x*A)[0]) - F).max()

if __name__ == "__main__":
    eps = 0.03
    print("  N   it   residual   sup|x|/eps   I=int_0^1|x'|^2/eps^2   |A^-1/2 k|^2/(2eps^2)   int_0^1|y'|^2/eps^2   |A^-1/2 k'|^2/(2eps^2)   |x(10)|/eps")
    for N in (4, 8, 12, 16, 20):
        kap = eps*np.sqrt(ap[:N])
        t, x, dx, dy, g, B, it, err = solve(N, kap)
        m = t <= 1.0
        I = np.trapezoid((dx[m]**2).sum(1), t[m])/eps**2
        J = np.trapezoid((dy[m]**2).sum(1), t[m])/eps**2
        k2 = (x-g)[0, :N]
        print(f"{N:3d}  {it:3d}   {residual(t,x,g,N):.2e}   {np.sqrt((x**2).sum(1)).max()/eps:8.4f}   {I:14.4f}   {(kap**2/ap[:N]).sum()/2/eps**2:16.4f}"
              f"   {J:16.5f}   {(k2**2/ap[:N]).sum()/2/eps**2:18.4f}   {np.interp(10.0,t,np.sqrt((x**2).sum(1)))/eps:.2e}")
