# Curated by Paata Ivanisvili
"""Hostile audit A, script 3: the truncated identity and the pointwise square-function bound on
two-dimensional AD-regular measures in R^4 (s = n = 2, codimension two).

For a finite measure nu, a point x and delta > 0 let nu' = nu restricted to {|y-x|>delta},
   Q_{x,delta} = 2 int |y-x|^{-3} [U(y)-U(x)-(y-x).grad U(y)] dnu'(y),   U(y) = int |y-z|^{-1} dnu'(z).
Claims tested:
 (1) Theorem 2':  | mean of Q_{x,delta} - 2 (s-1) mean of |R_delta nu|^2 | stays bounded as delta -> 0;
 (2) pointwise, for every x and delta (consequence of Theorem 2'(positivity) with explicit constants):
       S_1(x)^2 := int_0^oo | r^{-s} int psi_1((y-x)/r) dnu'(y) |^2 dr/r <= C_1 Q_{x,delta},   psi_1(u) = u exp(-|u|^2),
       S_0(x)^2 := the same with psi_0(u) = (s-2|u|^2) exp(-|u|^2)                <= C_0 Q_{x,delta},
     C_1 = sup_tau |Gamma((s+1+i tau)/2)|^2/(8 pi b_1(tau)) * (|S| normalization, see below), C_0 similarly;
     S_1 and S_0 have closed forms as double integrals.
 (3) behaviour as delta -> 0: bounded for planes, two transversal planes, a torus, a complex parabola;
     linear growth in log(1/delta) for a self-similar Cantor set of dimension 2.
The interaction of a cell with itself is included: near the diagonal B_x = (s+1) p^{-s-1} r^{1-s} [1-(s-1) cos^2 phi]
to leading order (phi = angle between y-x and y-z), averaged over the cell with the help of its tangent plane.
The discretization is validated on the flat annulus, where the exact value is known (script 5).
"""
import numpy as np, time
from scipy.special import gamma, loggamma
s = 2.0; d = 4
SELF = 2.9732095   # mean of 1/|a-b| for two random points of the unit square

def b(l, tau):
    i = 1j
    k = np.exp(loggamma((l+s+i*tau)/2)+loggamma((l-1-i*tau)/2)-loggamma((l+d-s-i*tau)/2)-loggamma((l+d+1+i*tau)/2))
    return np.pi**(d/2-1)*gamma((d+1-s)/2)/gamma((s-1)/2)*tau*np.imag(k)

S3 = 2*np.pi**2
tt = np.linspace(1e-4, 40, 40001)
# Y_{1i} = sqrt(d/|S|) w_i, Y_00 = |S|^{-1/2}; N^_Y for Y=w_i is sqrt(|S|/d) times the one of Y_{1i}
C1 = np.max(np.abs(np.exp(loggamma((s+1+1j*tt)/2))/2)**2/(2*np.pi*b(1, tt)))*S3/d
C0 = np.max(np.abs(np.exp(loggamma((s+1j*tt)/2))*tt/2)**2/(2*np.pi*b(0, tt)))*S3

def analyse(P, w, h, deltas, idx, SELF=SELF, tangent=None, X0=None, W0=None):
    """P points, w weight of a cell, h its side (array or number), tangent = (T1,T2) orthonormal tangent vectors
    of the cells (None: isotropic cells in R^4), X0 = list of base points (default: the points P[idx]),
    W0 = weights of the base points (the means over x are then exact means over the discrete measure)"""
    out = []
    N = len(P)
    h = np.broadcast_to(np.asarray(h, float), (N,)); base = [P[i] for i in idx] if X0 is None else X0
    for dl in deltas:
        q = []; e = []; r1 = []; r0 = []
        for x0 in base:
            Y = P-x0; p2 = (Y**2).sum(1); m = p2 > dl*dl; Y = Y[m]; p2 = p2[m]; p = np.sqrt(p2)
            cos2 = 0.25 if tangent is None else (((Y*tangent[0][m]).sum(1)**2+(Y*tangent[1][m]).sum(1)**2)/(2*p2))
            selfU = (s+1)/2*w*SELF/h[m]*(1-(s-1)*cos2)
            G = Y@Y.T; D2 = p2[:, None]+p2[None, :]-2*G; np.fill_diagonal(D2, np.inf); D2 = np.maximum(D2, 1e-14)
            iD = 1/np.sqrt(D2)
            U = w*iD.sum(1); U0 = w*(1/p).sum()
            # -(y).grad U = (s-1) sum y.(y-z)/|y-z|^{3}
            yg = w*((p2[:, None]-G)*iD**3).sum(1)
            Q = 2*w*(p**-3*(U+yg-U0+selfU)).sum()
            R = w*(Y/p[:, None]**3).sum(0)
            A = p2[:, None]+p2[None, :]
            s1 = 0.5*gamma(s+1)*w*w*(G/A**3).sum()
            # S_0: int r^{-2s-1} (s-2p^2/r^2)(s-2q^2/r^2) exp(-(p^2+q^2)/r^2) dr
            pq = p2[:, None]*p2[None, :]
            s0 = w*w*0.5*(s*s*gamma(s)/A**s-2*s*gamma(s+1)*A/A**(s+1)+4*gamma(s+2)*pq/A**(s+2)).sum()
            q.append(Q); e.append(R@R); r1.append(s1/Q); r0.append(s0/Q)
        ww = np.ones(len(q)) if W0 is None else np.asarray(W0, float); ww = ww/ww.sum()
        out.append((dl, ww@np.array(q), 2*(s-1)*(ww@np.array(e)), np.max(r1)/C1, np.max(r0)/C0, np.min(q)))
    return out

def show(name, res, t0):
    print(name)
    for r in res:
        print("   delta=%.4f  mean Q=%9.4f  2(s-1)mean|R|^2=%9.4f  difference=%8.4f  max S_1^2/(C_1 Q)=%.3f  max S_0^2/(C_0 Q)=%.3f  min Q=%.3f" % (r[0], r[1], r[2], r[1]-r[2], r[3], r[4], r[5]))
    print("   (%.0f s)" % (time.time()-t0), flush=True)

def const(v, n):
    return np.tile(np.array(v, float), (n, 1))

def octant(n):
    """indices (i,j) and weights of a fundamental domain of the n x n grid under the symmetries of the square"""
    I = []; w = []
    for i in range(n//2):
        for j in range(i, n//2):
            I.append(i*n+j); w.append(4.0 if i == j else 8.0)
    return np.array(I), np.array(w)

if __name__ == "__main__":
    t0 = time.time()
    print("constants C_1 = %.5f, C_0 = %.5f" % (C1, C0))
    print("E-limit for smooth surfaces: 2|S^1|(h(0)-h(delta))/delta = 8 pi (pi-2) = %.4f per unit of area (difference as delta->0)" % (8*np.pi*(np.pi-2)))
    dls = [0.5, 0.25, 0.125]
    n = 32; h = 2.0/n; g = (np.arange(n)+0.5)*h-1.0
    X, Y = np.meshgrid(g, g, indexing='ij'); X = X.ravel(); Y = Y.ravel(); Z = 0*X
    nn = 48; hh = 2.0/nn; gg = (np.arange(nn)+0.5)*hh-1.0; XX, YY = np.meshgrid(gg, gg, indexing='ij'); XX = XX.ravel(); YY = YY.ravel()
    disc = XX**2+YY**2 < 1; pd = np.c_[XX, YY, 0*XX, 0*XX][disc]; T = (const([1, 0, 0, 0], len(pd)), const([0, 1, 0, 0], len(pd)))
    show("validation: flat unit disc, x = centre; exact values 17.727, 35.136, 45.656", analyse(pd, hh*hh, hh, dls, None, tangent=T, X0=[np.zeros(4)]), t0)
    I, w8 = octant(n)
    pl = np.c_[X, Y, Z, Z]; T = (const([1, 0, 0, 0], n*n), const([0, 1, 0, 0], n*n))
    show("flat square [-1,1]^2, mean over all x", analyse(pl, h*h, h, dls, I, tangent=T, W0=w8), t0)
    two = np.r_[np.c_[X, Y, Z, Z], np.c_[Z, Z, X, Y]]; k2 = n*n
    T = (np.r_[const([1, 0, 0, 0], k2), const([0, 0, 1, 0], k2)], np.r_[const([0, 1, 0, 0], k2), const([0, 0, 0, 1], k2)])
    show("two transversal squares, mean over all x", analyse(two, h*h, h, dls, I, tangent=T, W0=w8), t0)
    m = 46; a = 2*np.pi*(np.arange(m)+0.5)/m; A, B = np.meshgrid(a, a, indexing='ij'); A = A.ravel(); B = B.ravel(); O = 0*A
    tor = np.c_[np.cos(A), np.sin(A), np.cos(B), np.sin(B)]/2
    T = (np.c_[-np.sin(A), np.cos(A), O, O], np.c_[O, O, -np.sin(B), np.cos(B)])
    show("torus S^1 x S^1 (radius 1/2; all points are equivalent)", analyse(tor, (np.pi/m)**2, np.pi/m, dls, [0], tangent=T), t0)
    # complex parabola w = z^2 over the unit disc, density dx dy; rotations z->e^{ia}z, w->e^{2ia}w are isometries
    zz = (XX+1j*YY)[disc]; J = np.sqrt(1+4*np.abs(zz)**2)
    par = np.c_[zz.real, zz.imag, (zz**2).real, (zz**2).imag]
    T = (np.c_[1+0*J, 0*J, 2*zz.real, 2*zz.imag]/J[:, None], np.c_[0*J, 1+0*J, -2*zz.imag, 2*zz.real]/J[:, None])
    rad = [k for k in range(len(zz)) if abs(zz[k].imag-hh/2) < 1e-9 and zz[k].real > 0]
    show("graph of z^2 over the unit disc (density dx dy), radial mean over x", analyse(par, hh*hh, hh*J, dls, rad, tangent=T, W0=np.abs(zz[rad])), t0)
    # Cantor set: 16 maps of ratio 1/4 in R^4, dimension 2; 35 orbits under reflections and permutations of coordinates
    c = np.array([[i, j, k, l] for i in (0, 1) for j in (0, 1) for k in (0, 1) for l in (0, 1)], float)*0.75
    P = np.zeros((1, 4))
    for g_ in range(3):
        P = (P[:, None, :]/4+c[None, :, :]).reshape(-1, 4)
    P = P+0.5/64
    key = {}
    for k in range(4096):
        q = tuple(sorted(np.round(np.minimum(P[k], 1-P[k])*64*2).astype(int))); key.setdefault(q, [k, 0]); key[q][1] += 1
    idx = [v[0] for v in key.values()]; wo = [v[1] for v in key.values()]
    # mean of 1/|a-b| for the Cantor measure of side 1: M = E[1/|a-b| ; different first cells] + (1/16)*4*M
    lab = np.floor(P/0.5+1e-9).astype(int)@np.array([8, 4, 2, 1]); M = 0.
    for i0 in range(0, 4096, 256):
        DD = np.sqrt(((P[i0:i0+256, None, :]-P[None, :, :])**2).sum(2)); ok = lab[i0:i0+256, None] != lab[None, :]
        M += (ok/np.where(ok, DD, 1)).sum()/4096.**2
    M *= 4/3
    print("Cantor set, 16 maps of ratio 1/4, generation 3 (4096 cells of side 1/64), %d orbits; mean of 1/|a-b| = %.4f" % (len(idx), M))
    show("   mean over all x", analyse(P, 1/4096., 1/64., [0.6, 0.15, 0.6/16], idx, SELF=M, W0=wo), t0)
