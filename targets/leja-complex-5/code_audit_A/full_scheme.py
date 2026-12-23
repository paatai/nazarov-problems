# Curated by Paata Ivanisvili
"""The complete reference scheme of Proposition 6 (Steps 1, 2, 4) with the sets Z_i on real sequences: G_j = Z(j) + discs B(x_l,delta), j < l <= m, l != k, with Z(j) = Gamma \\ D(y, K l_q) for j in [m-2q, m-q), q = 2^i,
q mu(D(y,l_q)) = h; Z = empty if K l_q > diam/4.  Z is represented by straight panels on Gamma (thickness 0 instead of 3 delta_1) with constant charge density, the discs by point charges.
Checked for each y:  M_m - V_m^(k)(y) = [M_m - int V_m dnu_m] + sum_{near j != k} (gamma_j - g_j(inf)) + sum_{far j}(-g_j(inf)) + [int log|z-x_k| dnu_k] + sum J_j  (error of the panels), and
the bound (5.5):  M_m - V_m^(k)(y) <= C0 + sum_near gamma_j + (1+log(2/tau)) sum_near p_j + sum_i theta_i * (max over Z_i of M_j - V_j, j = m-q_i), C0 = log(2/tau) + log D_*.  N = number of near j."""
from polymap import *
from leja_num import leja
from escape import ell
def panels(P, y, rho, h0=2e-4):                     # panels on Gamma outside D(y,rho): short near vertices and near the end points
    out = []
    for l in range(len(P.V)):
        w = (y-P.V[l])/P.D[l]; Lg = P.S[l][0][-1]; I = [(0.0, Lg)]
        if abs(w.imag) < rho:
            q = np.sqrt(rho**2-w.imag**2); I = [(max(0.0, a), min(Lg, b)) for a, b in ((0.0, w.real-q), (w.real+q, Lg)) if min(Lg, b)-max(0.0, a) > 1e-12]
        for a, b in I:
            n = max(6, int(12*np.log2(1+(b-a)/h0)/2)); t = np.linspace(-1, 1, n+1); s = 4.5; g = np.tanh(s*t/2)/np.tanh(s/2); x = a+(b-a)*(1+g)/2
            out += [(P.V[l]+P.D[l]*x[i], P.V[l]+P.D[l]*x[i+1]) for i in range(n)]
    return np.array(out) if out else np.zeros((0, 2), complex)
def plog(z, pan):                                   # mean of log|z - .| over each panel; z array (n), result (n, panels)
    a, b = pan[None, :, 0], pan[None, :, 1]; h = b-a; u = (z[:, None]-a)/h; v = u-1; H = np.abs(h)
    with np.errstate(divide='ignore', invalid='ignore'):
        f = lambda t: np.where(np.abs(t) > 0, t*np.log(np.where(np.abs(t) > 0, t, 1)), 0)
        r = np.where((np.abs(u.imag) < 1e-13) , np.real(u.real*np.log(np.maximum(np.abs(u.real), 1e-300))-v.real*np.log(np.maximum(np.abs(v.real), 1e-300)))-1, 0)
        s = u.imag; w = np.where(s >= 0, 1, -1); uc = np.where(w > 0, u, np.conj(u)); vc = np.where(w > 0, v, np.conj(v)); g = np.real(f(uc)-f(vc))-1
    return np.where(np.abs(u.imag) < 1e-13, r, g)+np.log(H)
def run(name, P, m, tau, rule, K, h, seed=4):
    z, X, idx, out = leja(P, m+1, 0, tau, rule, seed); rng = np.random.default_rng(seed); diam = max(abs(a-b) for a in P.V for b in P.V); dl = 1e-10; D = np.abs(X[:, None]-X[None])+np.eye(m+1); LD = np.log(D)
    Mj = np.zeros(m+1); L = np.zeros(len(z))
    for j in range(m):
        with np.errstate(divide='ignore'): L += np.log(np.abs(z-X[j]))
        Mj[j+1] = L.max()
    Vj = np.zeros((m+1, m+1))
    for j in range(1, m+1): Vj[j] = Vj[j-1]+LD[j-1]
    ys = [(P.V[0]+1e-6, None), (P.V[1]*(1+1e-5), None)]+[(z[rng.integers(len(z))]+1e-6j, None) for _ in range(3)]+[(X[k], k) for k in (0, 1, m//2, m-1)]
    R = []
    for y, k in ys:
        qi = [2**i for i in range(20) if 2**i < m]; lq = [ell(P, y, q, h) for q in qi]; zone = {}
        for i, q in enumerate(qi): zone[i] = panels(P, y, K*lq[i]) if K*lq[i] <= diam/4 else np.zeros((0, 2), complex)
        block = lambda j: -1 if j == m-1 else int(np.ceil(np.log2(m-j)))-1            # m-2q <= j < m-q
        rad = lambda i: K*lq[i] if i >= 0 and len(zone[i]) else np.inf
        def solve(i, S):
            pan = zone[i] if i >= 0 else np.zeros((0, 2), complex); n, p = len(S), len(pan); A = np.zeros((n+p+1, n+p+1)); mid = pan.mean(axis=1) if p else np.zeros(0, complex); xs = X[S]
            A[:n, :n] = LD[np.ix_(S, S)]; A[range(n), range(n)] = np.log(dl)
            if p: A[:n, n:n+p] = plog(xs, pan); A[n:n+p, :n] = np.log(np.abs(mid[:, None]-xs[None])); A[n:n+p, n:n+p] = plog(mid, pan)
            A[:-1, -1] = 1; A[-1, :-1] = 1; b = np.concatenate([np.log(np.abs(xs-y)), np.log(np.abs(mid-y)), [1.0]]); return np.linalg.solve(A, b), pan
        def intV(j, S, s, pan):                                                       # int V_j dnu
            r = (s[:len(S)]*Vj[j, S]).sum()
            if len(pan): r += (s[len(S):-1]*plog(X[:j], pan).sum(axis=0)).sum() if j else 0.0
            return r
        S = [m]; s, pan = solve(-1, S); lhs = Mj[m]-sum(np.log(abs(y-X[i])) for i in range(m) if i != k); tot = Mj[m]-intV(m, S, s, pan); bound = np.log(2/tau)+np.log(diam+1); N = 0; gs = 0; ps = 0; th = 0; J_ = 0
        for j in range(m-1, -1, -1):
            i = block(j); near = abs(X[j]-y) < rad(i)                                 # s, pan, S describe G_j (valid for Z(j))
            pot = lambda x: (s[:len(S)]*np.log(np.maximum(np.abs(x-X[S]), dl))).sum()+((s[len(S):-1]*plog(np.array([x]), pan)[0]).sum() if len(pan) else 0.0)
            if j == k: tot += pot(X[j])
            else:
                gam = -np.log(abs(y-X[j]))+pot(X[j])+s[-1]; tot += (gam if near else 0.0)-s[-1]; R_far = abs(gam) if not near else 0
                if near: gs += gam
            N += near
            if j >= 1:
                i2 = block(j-1); r2 = rad(i2); S2 = [l for l in S+([j] if j != k else []) if abs(X[l]-y) < r2]                       # G_{j-1}
                if near and j != k: q0, _ = solve(i, S+[j]); p = q0[len(S)]; ps += p
                s2, pan2 = solve(i2, S2); J = intV(j, S, s, pan)-intV(j, S2, s2, pan2); tot += J
                if i2 != i and len(pan2):
                    old = rad(i); far_new = s2[len(S2):-1].sum() if len(pan) == 0 else s2[len(S2):-1][np.abs(pan2.mean(axis=1)-y) < old].sum()
                    worst = Mj[j]-plog(X[:j], pan2).sum(axis=0).min(); th += max(far_new, 0)*max(worst, 0); J_ += max(far_new, 0)
                s, pan, S = s2, pan2, S2
        bound += gs+(1+np.log(2/tau))*ps+th; R.append((abs(lhs-tot), lhs, bound, N, gs, ps, th, J_))
    R = np.array(R); print("%-9s m=%d tau %.1f %-4s K=%2d h=%.1f | error %.1e | M-V(y): %s | bound (5.5): %s | N: %s of %d | sum gamma near <= %.1f, sum p <= %.2f, sum theta <= %.2f, theta-cost <= %.1f"
        % (name, m, tau, rule, K, h, R[:, 0].max(), " ".join("%.1f" % x for x in R[:, 1]), " ".join("%.0f" % x for x in R[:, 2]), " ".join("%d" % x for x in R[:, 3]), m, R[:, 4].max(), R[:, 5].max(), R[:, 7].max(), R[:, 6].max()), flush=True)
if __name__ == "__main__":
    for name, P in (("square", square(6000)), ("rhombus", star(2, .97, 6000)), ("bent", bent(.5, 6000))):
        for m, tau, rule, K, h in ((128, 1.0, 'max', 2, 2.0), (128, 1.0, 'max', 4, 2.0), (256, 1.0, 'max', 4, 2.0), (256, .1, 'left', 4, 2.0)): run(name, P, m, tau, rule, K, h)
