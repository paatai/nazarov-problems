# Curated by Paata Ivanisvili
# Independent check of the size of [w] for the three examples (n = 1).
# Example 1 (Section 6): direct grid, relative precision by cumulative sums from each left end point.
# Examples 2, 3 (Section 7): self-similar recursion. In a node of level k the quantity
#   K_Q = w(Q) sigma(Q)^{r-1}/|Q|^r is invariant under the normalization
#   w -> 2^k w, sigma -> sigma/(2^{k/(r-1)} l_k^{r'}), lengths in units of l_k.
import numpy as np, math

def clean(g):
    """sorted grid without (numerically) coinciding points"""
    x = np.array(sorted(g)); keep = [0]
    for i in range(1, len(x)):
        if x[i]-x[keep[-1]] > 1e-12*max(abs(x[i]), abs(x[keep[-1]])): keep.append(i)
    return x[keep]

def supK(x, w, s, r):
    """x: end points (sorted), w, s: masses of the cells; sup over all intervals [x_a,x_b]."""
    best = 0.0
    for a in range(len(w)):
        W = np.cumsum(w[a:]); S = np.cumsum(s[a:])
        L = x[a+1:]-x[a]
        K = W*S**(r-1)/L**r
        m = K.max()
        if m > best: best = m
    return best

def ex1(J, m, p, C2=3.0, pts=2, rho=.1):
    r = m*p; rp = r/(r-1); L0 = math.ceil(C2*math.log2(J)); de = J**(-2*rp)
    I = range(2, J-L0+1)
    g = set([0.0])
    for l in range(-3, J+4):
        for q in range(pts):
            t = 2.0**(-l+q/pts); g.add(t); g.add(-t)
    lo = math.log2(de/4); hi = math.log2(rho)
    ts = [2.0**(lo+(hi-lo)*i/ (pts*int(hi-lo+1))) for i in range(pts*int(hi-lo+1)+1)]+[2*rho]
    for i in I:
        c = -2.0**(-i); g.add(c)
        for t in ts: g.add(c+t*2.0**(-i)); g.add(c-t*2.0**(-i))
    x = clean(g); mid = .5*(x[1:]+x[:-1]); dx = np.diff(x)
    a = np.abs(mid)
    w0 = np.where(a <= 2.0**-J, 2.0**J, np.where(a <= 1, np.maximum(1/(J*a), 2.0**-J/a**2), 1/J))
    s0 = w0**(-1/(r-1)); s = s0.copy()
    for i in I:
        v = np.abs(mid+2.0**(-i))*2.0**i
        gg = np.where(v <= rho, (np.maximum(v, de)/rho)**(-1.5), 1.0); s *= gg
    w = s**(1-r)
    return supK(x, w*dx, s*dx, r)/J**(r+1), len(x)

def tree(J, m, p, kind, C2=2.0, pts=3, rho=.1):
    np.seterr(divide='ignore')
    r = m*p; rp = r/(r-1); s_ = max(2.0, p/(p-1))
    ev = {1, 2, 3, 4, J//2, J}   # remaining depths at which all intervals are tested
    L = math.ceil(C2*math.log2(J)); lam = 2.0**-L
    if kind == 2: chi = J**(1/s_); de = chi**(-2*rp)
    else: de = J**(-p)
    if de >= rho/2: return None
    # top level grid in units of l_k, node D = [-1/2,1/2], children at +-1/4 with radius lam/2
    g = {-.5, .5, 0.0}
    k = 0
    while 0.25*2.0**(-k/pts) > lam/2:
        t = 0.25*2.0**(-k/pts)
        for c in (-.25, .25): g.add(c+t); g.add(c-t)
        k += 1
    for c in (-.25, .25): g.add(c-lam/2); g.add(c+lam/2)
    lo = math.log2(de/4); hi = math.log2(rho); N = pts*int(hi-lo+1)
    for i in range(N+1):
        t = 2.0**(lo+(hi-lo)*i/N); g.add(t); g.add(-t)
    g.add(2*rho); g.add(-2*rho)
    x = clean(g); mid = .5*(x[1:]+x[:-1]); dx = np.diff(x)
    d = np.minimum(np.abs(mid-.25), np.abs(mid+.25)); child = d < lam/2*0.999
    JL = J*L; a = np.abs(mid)
    gg = np.where(a <= rho, (np.maximum(a, de)/rho)**(-1.5), 1.0)
    # u plays the role of the function w_0 of 7.1 (normalized), v = u^{-1/(r-1)} (kind 2)
    best = 0.0; Mu = None; Mv = None
    for j in range(0, J+1):           # j = remaining depth, level k = J-j
        if j == 0:                    # core: u = 2 * (1/2)^{-1}=4 (2^{-J+1}/(l_J/2) in units 2^{-J}, l_J)
            Mu = 4.0
            Mv = 4.0**(-1/(r-1)) if kind == 2 else 4.0**(1-r)
            continue
        if j == 1: u0 = np.maximum(1/(JL*d), (lam/2)/d**2)
        else: u0 = 1/(JL*d)
        peak = gg if j >= 2 else np.ones_like(gg)
        if kind == 2:                 # core of w, peaks of sigma
            sg = u0**(-1/(r-1))*peak; ww = sg**(1-r)
            W = ww*dx; S = sg*dx
            W[child] = Mu/2; S[child] = 2**(1/(r-1))*lam**rp*Mv
            Mu = W.sum(); Mv = S.sum()
            if j in ev: best = max(best, supK(x, W, S, r))
        else:                         # core of sigma, peaks of w = sigma_0^{1-r} g
            ww = u0**(1-r)*peak; sg = ww**(-1/(r-1))
            W = ww*dx; S = sg*dx
            # normalization: sigma -> 2^k sigma, w -> w/(2^{k(r-1)} l_k^r)
            W[child] = 2**(r-1)*lam**r*Mv; S[child] = Mu/2
            Mu = S.sum(); Mv = W.sum()
            if j in ev: best = max(best, supK(x, W, S, r))
    size = JL*chi**r if kind == 2 else JL**(r-1)*J**(p/2)
    return best/size, L, len(x)

if __name__ == "__main__":
    f = lambda t: None if t is None else float("%.3g" % t[0])
    for m, p in ((2, 2.0), (2, 3.0), (3, 1.5)):
        print("example 1, m,p =", m, p, [(J, f(ex1(J, m, p))) for J in (32, 64, 128)], flush=True)
    for m, p in ((2, 2.0), (2, 3.0), (2, 1.5), (3, 1.7)):
        print("example 2, m,p =", m, p, [(2**a, f(tree(2**a, m, p, 2))) for a in (6, 8, 10, 12, 14)], flush=True)
    for m, p in ((2, 2.0), (2, 1.5), (3, 1.2)):
        print("example 3, m,p =", m, p, [(2**a, f(tree(2**a, m, p, 3))) for a in (6, 8, 10, 12, 14)], flush=True)
