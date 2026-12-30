# Curated by Paata Ivanisvili
# Lemma 3(ii) and Theorem F(c) for the comb of two atoms (S = A_1 u A_2), three twigs T_jk at every atom, on the level |q_j| = g.
# F = Cc nu' = m (z-Z0)/((z-x1)(z-x2)) * prod_k ((z-b_k)/(z-a_k))^(1/2): a_k free end, b_k foot of the twig k, Z0 the critical point.
# Unknown: x1, x2, Z0, a_k, b_k (15 complex numbers).  Equations (all holomorphic): charge of every twig = p_k; W(a_k) = prescribed value
# (level and v-coordinate of the centre of T_jk); W(Z0) unchanged; residue at x1 = m1 - sum p; normalization W = m log z + O(z^-2).
import numpy as np
gl = np.polynomial.legendre.leggauss(60)
def seg(f, A, B):                      # int_A^B f, straight
    x, w = gl; return (B-A)/2*np.sum(w*f((A+B)/2+(B-A)/2*x))
def seg_sing(f, A, B):                 # int_A^B f with an inverse square root singularity at B
    x, w = gl; s = (x+1)/2; return np.sum(w/2*f(B+(A-B)*s**2)*2*s)*(B-A)
class Conf:
    def __init__(c, m1, m2, D=1.0):
        c.m1, c.m2, c.m = m1, m2, m1+m2; c.x1, c.x2 = -m2*D/c.m, m1*D/c.m; c.Z = (m1*c.x2+m2*c.x1)/c.m
        c.W0 = lambda z, path: c.W(lambda t: m1/(t-c.x1)+m2/(t-c.x2), path+[z], False)
    def W(c, F, path, sing=True):      # W at the last point: m log z + int_oo^z (F - m/z), along path[0], path[1], ...
        P = path[0]; x, w = gl; s = (x+1)/2; ww = s/P
        val = c.m*np.log(P)+np.sum(w/2*(F(1/ww)-c.m*ww)*(-1/ww**2))/P
        for A, B in zip(path[:-2], path[1:-1]): val += seg(F, A, B)
        A, B = path[-2], path[-1]; return val+(seg_sing(F, A, B) if sing else seg(F, A, B))
    def q(c, j, z):
        m1, m2 = c.m1, c.m2; d = c.x1-c.x2
        return (z-c.x1)*((z-c.x2)/d)**(m2/m1) if j == 1 else (z-c.x2)*((z-c.x1)/(-d))**(m1/m2)
    def zq(c, j, y):                   # inverse of q_j near x_j
        x = c.x1 if j == 1 else c.x2; z = x+y
        for _ in range(60):
            h = 1e-6; f = c.q(j, z)-y; z = z-f/((c.q(j, z+h)-c.q(j, z-h))/(2*h))
        return z
    def path(c, j, th, rho):           # from oo to x_j + rho e^{i th} along a circle about x_j; start on the far side of the other atom
        x = c.x1 if j == 1 else c.x2; t0 = np.pi if j == 1 else 0.0
        while th-t0 > np.pi: th -= 2*np.pi
        while th-t0 < -np.pi: th += 2*np.pi
        ts = np.linspace(t0, th, 12); return [x+3*np.exp(1j*t0)]+[x+rho*np.exp(1j*t) for t in ts]
def solve(c, g, s, t, guess=None):
    """s[j][k] angles, t[j][k] >0; returns x1', x2', Z0', a, b, c1', c2'"""
    J = [1, 1, 1, 2, 2, 2]; S = np.r_[s[0], s[1]]; p = g*np.r_[t[0], t[1]]; m = c.m
    z0 = np.array([c.zq(j, g*np.exp(1j*a)) for j, a in zip(J, S)]); xj = np.array([c.x1 if j == 1 else c.x2 for j in J])
    F0 = lambda z: c.m1/(z-c.x1)+c.m2/(z-c.x2)
    rho = 0.35; paths = [c.path(j, np.angle(z-x), rho) for j, z, x in zip(J, z0, xj)]
    tgt = np.array([c.W0(z, P) for z, P in zip(z0, paths)]); pz = [3j, 1.0j+c.Z]; tz = c.W0(c.Z, pz)
    def mk(X):
        x1, x2, Z = X[:3]; a = X[3:9]; b = X[9:]
        Phi = lambda z: m*(z-Z)*np.prod([np.sqrt((z-bb)/(z-aa)) for aa, bb in zip(a, b)], axis=0)
        return x1, x2, Z, a, b, Phi, (lambda z: Phi(z)/((z-x1)*(z-x2)))
    circ = np.exp(2j*np.pi*(np.arange(64)+.5)/64)
    def eq(X):
        x1, x2, Z, a, b, Phi, F = mk(X); r = [x1+x2-Z+np.sum(a-b)/2, Phi(x1)/(x1-x2)-(c.m1-p[:3].sum())]
        for k in range(6):
            mid = (a[k]+b[k])/2; R = 1.6*abs(a[k]-b[k])/2+0.12*g; z = mid+R*circ; r.append(np.mean(F(z)*(z-mid))-p[k]); r.append(c.W(F, paths[k]+[a[k]])-tgt[k])
        r.append(c.W(F, pz+[Z], False)-tz); return np.array(r)
    E = F0(z0); X = np.r_[c.x1, c.x2, c.Z, z0+p/E, z0-p/E].astype(complex) if guess is None else guess.copy()
    for it in range(40):
        r = eq(X); n = len(X); JJ = np.empty((n, n), complex)
        for i in range(n): h = 1e-7*max(1e-3, abs(p[0]/E[0])); Y = X.copy(); Y[i] += h; Z_ = X.copy(); Z_[i] -= h; JJ[:, i] = (eq(Y)-eq(Z_))/(2*h)
        d = np.linalg.solve(JJ, r); X = X-d
        if np.abs(d).max() < 1e-12: break
    x1, x2, Z, a, b, Phi, F = mk(X); lg = lambda x: .5*np.sum(1/(x-b)-1/(x-a))
    c1 = Phi(x1)/(x1-x2)*(1/(x1-Z)-1/(x1-x2)+lg(x1)); c2 = Phi(x2)/(x2-x1)*(1/(x2-Z)-1/(x2-x1)+lg(x2))
    return X, c1, c2, np.abs(eq(X)).max(), F
if __name__ == "__main__":
    c = Conf(1.0, 0.6); s = [np.array([0.4, 0.4+2*np.pi/3, 0.4+4*np.pi/3]), np.array([1.1, 1.1+2*np.pi/3, 1.1+4*np.pi/3])]
    t = [np.array([.5, .9, .7]), np.array([.8, .4, .6])]; c10, c20 = c.m2/(c.x1-c.x2), c.m1/(c.x2-c.x1)
    lim = [c10-np.sum(t[0]*np.exp(-1j*s[0])), c20-np.sum(t[1]*np.exp(-1j*s[1]))]
    print("Lemma 3(ii): two atoms m = 1, 0.6; a_j = 1; limits c_j - sum t e^{-is}:", np.round(lim, 6))
    for g in (.04, .02, .01, .005, .0025):
        X, c1, c2, res, F = solve(c, g, s, t); print(f"  g={g:<7} c1'={c1:.6f} c2'={c2:.6f}  |c'-limit|/g = {abs(c1-lim[0])/g:.3f}, {abs(c2-lim[1])/g:.3f}   residual {res:.1e}")
