"""Numerical evidence (not proof) for Lemmas 8.12, 8.13, 8.16(c) at N = 13: direct evaluation of the Poisson
extensions of U, W, V and their gradients at points of the cones S_z, in coordinates s = (t - zhat)/lambda_N."""
import numpy as np
from math import atan2, pi, log, sqrt
N = 13
c0 = 3.0**-6
al = log(2)/log(3)
ka = 0.01
lam = 8.0**-N
eps = c0**2*9.0**-N/16
ellS = c0/4*3.0**-N            # dip half-width in s units (ell_N / lambda_N)
uN = eps/16
aN = ka*N**2*lam
bN = ka*2**(-N/2)
rho = c0/8
Xi_over = 4/pi*(4*ka/c0*N**2*(3/8)**N + ka*2**(-N/2) + 4*ka*4.0**-N)   # Xi_N / 8^N
g1 = 2*pi*rho**2/225
g2 = pi*c0**2*rho/384*6.0**-N
g3 = g1/6 + g2/3
tb = 1 - 25*pi/192
td = 2/(2 + 25*pi/(512*sqrt(2)) + pi/16)
Cup = (14/13)**2*8/(2-al)*(7*c0/24)**(al-2)

# Cantor measure at generation G as point masses (centres of the Cantor intervals)
G = 12
left = np.array([0.0])
for _ in range(G):
    left = np.concatenate([left, left + 2*3.0**-(_+1)]) if False else left
def cantor_left(G):
    L = np.array([0.0])
    for j in range(1, G+1):
        L = np.concatenate([L, L + 2*3.0**-j])
    return L
CL = cantor_left(G)
CC = CL + 0.5*3.0**-G           # centres
CM = np.full(CC.shape, 2.0**-G)  # masses

def Hom(x):                      # unnormalised Hilbert transform of omega (point-mass approx), x off E
    return np.sum(CM/(x - CC))

def atom_position(k, j):
    """zero of H omega in the j-th gap of generation k (bisection)"""
    # gap of generation k: middle third of the j-th Cantor interval of generation k
    Lk = cantor_left(k)[j]
    a = Lk + 3.0**-(k+1); b = Lk + 2*3.0**-(k+1)
    lo, hi = a + 1e-9*(b-a), b - 1e-9*(b-a)
    for _ in range(200):
        m = 0.5*(lo+hi)
        if Hom(m) > 0: lo = m
        else: hi = m
    return 0.5*(lo+hi), a, b

# all atoms of Z_{<N}: positions approximated by gap centres except the ones we test (exact zeros)
atoms = []
for k in range(N):
    Lk = cantor_left(k)
    for j, l0 in enumerate(Lk):
        atoms.append((k, l0 + 1.5*3.0**-(k+1)))
atoms = np.array(atoms)

def P_int(a, b, xi, eta):
    """Poisson extension of 1_[a,b] (a<b, may be +-inf) and its gradient"""
    if a == -np.inf and b == np.inf:
        return 1.0, 0.0, 0.0
    if a == -np.inf:
        p = atan2(eta, xi - b)/pi
        dxi = -eta/((b-xi)**2+eta**2)/pi
        deta = -(b-xi)/((b-xi)**2+eta**2)/pi
        return p, dxi, deta
    if b == np.inf:
        p = atan2(eta, a - xi)/pi
        dxi = eta/((a-xi)**2+eta**2)/pi
        deta = (a-xi)/((a-xi)**2+eta**2)/pi
        return p, dxi, deta
    p = atan2((b-a)*eta, eta**2 + (a-xi)*(b-xi))/pi
    dxi = (eta/((a-xi)**2+eta**2) - eta/((b-xi)**2+eta**2))/pi
    deta = ((a-xi)/((a-xi)**2+eta**2) - (b-xi)/((b-xi)**2+eta**2))/pi
    return p, dxi, deta

def build_g(z):
    """intervals (a,b,value) of g = U - u_N in s-coordinates around zhat = T_N(z)"""
    iv = []
    # own copy: A_N minus dips has value a_N - u_N; dips value 0
    Ls = (-1/16 - z, 17/16 - z)
    A = (Ls[0] - 1.0, Ls[1] + 1.0)
    Bh = 2.0**(-N-2)/lam
    B = (Ls[0] - Bh, Ls[1] + Bh)
    dips = np.sort((atoms[:, 1] - z))
    edges = [A[0]]
    for d in dips:
        edges += [d - ellS, d + ellS]
    edges.append(A[1])
    for i in range(0, len(edges), 2):
        iv.append((edges[i], edges[i+1], aN - uN))
    iv.append((B[0], A[0], bN - uN)); iv.append((A[1], B[1], bN - uN))
    # other copies M != N: A_M (value a_M, dips ignored), B_M minus A_M (b_M); kappa elsewhere
    zt = 2.0**-N + lam*z        # physical zhat
    segs = [(B[0], B[1])]
    for M in list(range(1, N)) + list(range(N+1, 70)):
        lM = 8.0**-M
        L0 = (2.0**-M - lM/16 - zt)/lam; L1 = (2.0**-M + 17*lM/16 - zt)/lam
        A0, A1 = L0 - lM/lam, L1 + lM/lam
        B0, B1 = L0 - 2.0**(-M-2)/lam, L1 + 2.0**(-M-2)/lam
        iv.append((A0, A1, ka*M**2*lM - uN))
        if M >= 2:
            iv.append((B0, A0, ka*2**(-M/2) - uN)); iv.append((A1, B1, ka*2**(-M/2) - uN))
        segs.append((B0, B1))
    segs.sort()
    # kappa region: complement of union of B's (B's disjoint)
    prev = -np.inf
    for (s0, s1) in segs:
        iv.append((prev, s0, ka - uN)); prev = s1
    iv.append((prev, np.inf, ka - uN))
    return iv

def U_ext(iv, xi, eta):
    p = uN; gx = 0.0; ge = 0.0
    for a, b, val in iv:
        q, dx, de = P_int(a, b, xi, eta)
        p += val*q; gx += val*dx; ge += val*de
    return p, gx, ge

def W_ext(z, k, xi, eta):
    sz = (2/9)**k
    q, dx, de = P_int(-eps, eps, xi, eta)
    p = sz/(2*eps)*q; gx = sz/(2*eps)*dx; ge = sz/(2*eps)*de
    for (kk, zz) in atoms:
        d = zz - z
        if abs(d) < 1e-12: continue
        m = (2/9)**kk
        dz = complex(xi - d, eta)
        p += m*eta/abs(dz)**2/pi
        h = m/(pi*dz**2)          # derivative of (m/pi)/(d - zeta)
        gx += -(h.imag) if False else 0.0
        # gradient of eta/|zeta-d|^2 * m/pi
        X, Y = xi - d, eta
        r2 = X*X + Y*Y
        gx += m/pi*(-2*X*Y/r2**2)
        ge += m/pi*((X*X - Y*Y)/r2**2)
    return p, gx, ge

def V_ext(z, xi, eta, own_only=False):
    X = xi + z - CC; Y = eta
    r2 = X*X + Y*Y
    p = np.sum(CM*Y/r2)/pi
    gx = np.sum(CM*(-2*X*Y)/r2**2)/pi
    ge = np.sum(CM*(X*X - Y*Y)/r2**2)/pi
    if own_only: return p, gx, ge
    zt = 2.0**-N + lam*z
    for M in list(range(1, N)) + list(range(N+1, 70)):
        lM = 8.0**-M
        c = (2.0**-M + lM/2 - zt)/lam
        m = lM/lam
        Xm = xi - c; r2 = Xm*Xm + Y*Y
        p += m*Y/r2/pi; gx += m*(-2*Xm*Y)/r2**2/pi; ge += m*(Xm*Xm - Y*Y)/r2**2/pi
    return p, gx, ge

worst = {}
def upd(key, val):
    worst[key] = min(worst.get(key, np.inf), val)

tests = [(0, 0), (1, 0), (2, 1)]
for (k, j) in tests:
    if k == 0:
        z, a, b = 0.5, 1/3, 2/3
    else:
        z, a, b = atom_position(k, j)
    # replace the approximate position of this atom in the list by the exact zero
    idx = np.argmin(np.abs(atoms[:, 1] - z) + 10*(atoms[:, 0] != k))
    atoms[idx, 1] = z
    iv = build_g(z)
    Gz = 3.0**-(k+1)
    print(f"atom k={k}: z={z:.12f}, gap=({a:.6f},{b:.6f}), delta_z/|G|={min(z-a,b-z)/Gz:.4f}, #intervals={len(iv)}")
    rmin, rmax = 4*eps, rho*Gz
    for r in np.geomspace(rmin, rmax, 25):
        for th in (pi/4, pi/3, pi/2, 2*pi/3, 3*pi/4):
            xi, eta = r*np.cos(th), r*np.sin(th)
            Uv, Ux, Ue = U_ext(iv, xi, eta)
            Wv, Wx, We = W_ext(z, k, xi, eta)
            Vv, Vx, Ve = V_ext(z, xi, eta)
            VN, _, _ = V_ext(z, xi, eta, own_only=True)
            sz = (2/9)**k
            main = sz/(pi*r*r)
            gU = np.hypot(Ux, Ue)
            upd("U <= u_N + Xi eta  (margin ratio)", (uN + Xi_over*eta)/Uv)
            upd("|grad U| <= Xi  (margin ratio)", Xi_over/gU if gU > 0 else np.inf)
            gWt = np.hypot(Wx + Ux, We + Ue)
            upd("|grad W~| / [(1-g1)/2 s/(pi r^2)]", gWt/(0.5*(1-g1)*main))
            upd("W~ / [(16/25) s eta/(pi r^2)]", (Wv + Uv)/(16/25*main*eta))
            upd("[3(1+g3) s eta/(pi r^2)] / W~", 3*(1+g3)*main*eta/(Wv + Uv))
            gVt = np.hypot(Vx + Ux, Ve + Ue)
            upd("|grad V~| / [theta_b 192/(625pi)(9/2)^k]", gVt/(tb*192/(625*pi)*4.5**k))
            upd("[(2/theta_d) P[V_N]] / V~", (2/td)*VN/(Vv + Uv))
            upd("P[V_N] / [(16/25)(9/2)^k eta/pi]", VN/(16/25*4.5**k*eta/pi))
            upd("[C_up (9/2)^k eta/pi] / P[V_N]", Cup*4.5**k*eta/pi/VN)
            upd("actual U/V (inverse, i.e. V/U)", Vv/Uv)
            upd("actual |grad V|/|grad U|", np.hypot(Vx, Ve)/gU)
for key, val in worst.items():
    print(f"  min over all cone points of {key}: {val:.4g}")
