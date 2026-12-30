# Curated by Paata Ivanisvili
# Numerical test of Proposition 2 (n=1, m=2): D = R^{(1)}-R^{(2)}, kernel K(s,t)=(t-s)... with K(1,1)=0.
# The part of the form with separated points is bounded from above with |K| (positive kernel), its norm is found by
# alternating maximization; compared with J^m = J^2.  The sparse form is compared with J^{m+1} = J^3.
import numpy as np, sys
def cells(J, C2=1.0):
    rho = .01; de = J**-2.0; L0 = int(np.ceil(C2*np.log2(J))); idx = list(range(2, J-L0+1))
    E = []   # (left, right, center of the singular point or 0, scale)
    def add(a, b, c, s): E.append((a, b, c, s))
    # around 0: octaves; the balls B_i^* = B(a_i, 2^{-i-2}) are cut out and refined around a_i
    for l in range(-3, J+3):
        hi = 2.0**-l; lo = hi/2
        for t0, t1 in ((1, 1.5), (1.5, 2)): add(-lo*t1, -lo*t0, 0, lo)
    add(-2.0**-(J+3), 2.0**-(J+3), 0, 2.0**-(J+3))
    for l in range(-3, J+3):          # positive octave (2^{-l-1/2}, 2^{-l+1/2}) approximately: use [0.75,1.5) 2^{-l}
        a = 2.0**-l
        if l in idx:
            r = .25; rs = [r]
            while rs[-1] > de*rho/2 and rs[-1] > 1e-9:
                rs.append(rs[-1]/2)
            rs = [x for x in rs]
            for r1, r0 in zip(rs[:-1], rs[1:]):
                add(a*(1+r0), a*(1+r1), a, a*r0); add(a*(1-r1), a*(1-r0), a, a*r0)
            add(a*(1-rs[-1]), a*(1+rs[-1]), a, a*rs[-1]); add(a*1.25, a*1.5, 0, a)
        else:
            add(a*.75, a, 0, a); add(a, a*1.5, 0, a)
    add(2.0**-(J+3), 2.0**-(J+3)*1.5, 0, 2.0**-(J+3))
    return np.array(E), idx, de, rho
def run(J, q):
    m = 2; P = 1/(1/q[0]+1/q[1]); r = m*P; al = 1+P/2
    E, idx, de, rho = cells(J); a, b = E[:, 0], E[:, 1]; x = (a+b)/2; ln = b-a; sc = E[:, 3]
    def sig0(y):
        A = np.maximum(np.abs(y), 2.0**-J); return np.where(A > 1, 1/J, np.maximum(1/(J*A), 2.0**-J/A**2))
    g0, w0 = np.polynomial.legendre.leggauss(8)
    cen = E[:, 2]; Y = x[:, None]+ln[:, None]/2*g0
    lead = np.where(cen > 0, cen, 1)
    z = np.abs(Y-cen[:, None])/lead[:, None]
    G = np.where((cen[:, None] > 0) & (z <= rho), (np.maximum(z, de)/rho)**-al, 1.0)
    I = lambda F: (F*w0).sum(1)*ln/2
    s1 = I(sig0(Y)*G**(-1/(q[0]-1))); s2 = I(sig0(Y)*G**(-1/(q[1]-1))); w = I(sig0(Y)**(1-r)*G)
    N = len(x); X = x[:, None, None]; 
    # differences computed with care at the same peak
    rel = x-cen; dif = np.where(cen[:, None] == cen[None, :], rel[:, None]-rel[None, :], x[:, None]-x[None, :])
    S = np.empty((N, N, N), np.float32)
    for i in range(N):
        u = dif[i]; U, V = u[:, None], u[None, :]; R2 = U*U+V*V
        d = np.abs(dif)                        # |y_1-y_2|
        with np.errstate(divide='ignore', invalid='ignore'):
            k = d/R2**1.5
        k[(np.maximum(np.abs(U), np.abs(V)) < sc[i]/2)] = 0; k[~np.isfinite(k)] = 0
        S[i] = k*(w[i]**(1/P))                 # scaled; the measure w is put into the output variable
    f1 = np.random.rand(N)+.1; f2 = np.random.rand(N)+.1; best = 0
    Pp = P/(P-1)
    res = []
    for start in range(3):
        f1 = np.random.rand(N)+.1; f2 = np.random.rand(N)+.1; old = 0
        for it in range(60):
            f1 /= (s1*f1**q[0]).sum()**(1/q[0]); f2 /= (s2*f2**q[1]).sum()**(1/q[1])
            F1 = (s1*f1).astype(np.float32); F2 = (s2*f2).astype(np.float32)
            T = (S @ F2) @ F1                     # values of w^{1/P} T(f)(x)
            nr = (T.astype(float)**P).sum()**(1/P)
            h = (T/nr).astype(float)**(P-1); hh = h.astype(np.float32)
            A1 = np.tensordot(hh, S @ F2, axes=(0, 0)).astype(float); f1n = np.maximum(A1, 1e-300)**(1/(q[0]-1))
            f1n /= (s1*f1n**q[0]).sum()**(1/q[0]); F1 = (s1*f1n).astype(np.float32)
            A2 = np.tensordot(np.outer(hh, F1), S, axes=([0, 1], [0, 1])).astype(float); f2n = np.maximum(A2, 1e-300)**(1/(q[1]-1))
            f1, f2 = f1n, f2n
            if abs(nr-old) < 1e-4*nr: break
            old = nr
        res.append(nr)
    # sparse operator: nested intervals R_i, |R_i| = 2^{3-i}
    M = np.array([[(abs(t) < 2.0**(2-i)) for t in x] for i in idx], float)/np.sqrt(1.0)
    f1 = np.ones(N); f2 = np.ones(N); L = np.array([2.0**(3-i) for i in idx])
    for it in range(200):
        f1 /= (s1*f1**q[0]).sum()**(1/q[0]); f2 /= (s2*f2**q[1]).sum()**(1/q[1])
        a1 = M @ (s1*f1)/L; a2 = M @ (s2*f2)/L; T = M.T @ (a1*a2); ns = (w*T**P).sum()**(1/P); h = (T/ns)**(P-1)
        a3 = M @ (w*h)/L
        f1 = (M.T @ (a2*a3*L/L))**(1/(q[0]-1)) if False else np.maximum(M.T @ (a2*a3), 1e-300)**(1/(q[0]-1))
        f1 /= (s1*f1**q[0]).sum()**(1/q[0]); a1 = M @ (s1*f1)/L
        f2 = np.maximum(M.T @ (a1*a3), 1e-300)**(1/(q[1]-1))
    return N, len(idx), max(res), ns
if __name__ == "__main__":
    for q in ((4., 2.), (4., 4.)):
        print("q =", q, " columns: J, cells, number of peaks, norm(|D|, separated)/J^2, norm(sparse)/J^3, quotient/J")
        for J in (8, 12, 16, 24, 32):
            N, k, nt, ns = run(J, q); print("  %3d %5d %3d   %.4f   %.5f   %.5f" % (J, N, k, nt/J**2, ns/J**3, ns/nt/J), flush=True)
