# Curated by Paata Ivanisvili
"""End-to-end test of the construction in constructor_A.md (floating point, evidence only, not a proof).

Graph: two vertices of degree 3 joined by three edges; in the upper bounded face a vertex with one loop (degree 2); in the lower
bounded face a vertex with two loops (degree 4).  So multiple edges, loops and nested components occur.

1. u_0 = prescribed ridge function near the graph (Section 4), biharmonic elsewhere, constant for |z| > 2.2.
2. u = max(u_in, eps*u_0 - tau), A = {u_in > eps*u_0 - tau} (Sections 4 and 5).
3. The measure (2 + Laplacian u)/(2 pi) outside A, 0 in A (this is the subtraction of p), on the disc |z| < 2.5 is replaced by equal
   point charges of size 1/N (error diffusion on a grid).  G = the polynomial with these zeros.
4. Critical points of U = (1/N) log|G| - |z|^2/2 near the graph and the ascending trajectories of its saddles.
"""
import ctypes, subprocess, sys, time
import numpy as np
from scipy import ndimage
from scipy.interpolate import CubicSpline, RectBivariateSpline
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

EPS, DELTA, N, H = 0.045, 0.05, float(sys.argv[1]) if len(sys.argv) > 1 else 40000.0, 0.004
C2, R1, RB, TUBE, RV, OUTER = 0.2, 2.5, 2.2, 0.075, 0.2, -0.2
TAU = C2 * DELTA**2
t0 = time.time()

C_SRC = r"""
void field(const double*ax,const double*ay,long n,double x,double y,double*o){
  double a1=0,b1=0,a2=0,b2=0;
  for(long i=0;i<n;i++){double dx=x-ax[i],dy=y-ay[i],q=1.0/(dx*dx+dy*dy),a=dx*q,b=-dy*q;a1+=a;b1+=b;a2+=a*a-b*b;b2+=2*a*b;}
  o[0]=a1;o[1]=b1;o[2]=a2;o[3]=b2;}
long diffuse(double*q,const unsigned char*ok,long m,long*cell,long cap,double*lost){
  long c=0;*lost=0;
  for(long i=0;i<m;i++){int d=(i%2==0)?1:-1;
    for(long s=0;s<m;s++){long j=d>0?s:m-1-s,k=i*m+j;if(!ok[k])continue;
      double v=q[k];long z=(long)(v+0.5);if(v<0)z=0;for(long r=0;r<z&&c<cap;r++)cell[c++]=k;
      double e=v-z,w[4]={7,3,5,1},W=0;long nb[4]={k+d,k+m-d,k+m,k+m+d};
      for(int r=0;r<4;r++){if(nb[r]<0||nb[r]>=m*m||!ok[nb[r]])w[r]=0;W+=w[r];}
      if(W==0){*lost+=e>0?e:-e;continue;}
      for(int r=0;r<4;r++)if(w[r]>0)q[nb[r]]+=e*w[r]/W;}}
  return c;}
"""
open('/tmp/e2e.c', 'w').write(C_SRC)
subprocess.check_call(['cc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', '-o', '/tmp/e2e.so', '/tmp/e2e.c'])
lib = ctypes.CDLL('/tmp/e2e.so')
dp = ctypes.POINTER(ctypes.c_double)
lib.field.argtypes = [dp, dp, ctypes.c_long, ctypes.c_double, ctypes.c_double, dp]
lib.diffuse.restype = ctypes.c_long
P = lambda a: a.ctypes.data_as(dp)

# ---------------------------------------------------------------- geometry
V = np.array([-1.4 + 0j, 1.4 + 0j, 0.5j, -0.8j])
DEG = np.array([3, 3, 2, 4])
ALPHA = np.array([0.0, np.pi, 0.0, np.pi / 4])
u = lambda a: np.exp(1j * a)
# every edge: start vertex, direction, list of (length, curvature), end vertex; straight near the vertices, then circular arcs
ra, rb = 0.4, 1.9
p0 = V[0] + 0.35 * u(2 * np.pi / 3)
c1 = p0 + ra * u(np.pi / 6)                                  # small circle, tangent to the ray at 120 degrees
yc = c1.imag - np.sqrt((rb - ra)**2 - c1.real**2)            # centre of the large circle, internally tangent, on the axis
turn = 2 * np.pi / 3 - (np.angle(c1 - 1j * yc) - np.pi / 2)  # angle turned on the small circle
big = 2 * np.pi / 3 * 2 - 2 * turn
ARC = [(0.35, 0), (ra * turn, -1 / ra), (rb * big, -1 / rb), (ra * turn, -1 / ra), (0.35, 0)]
EDGES = [(0, 0.0, [(2.8, 0)], 1), (0, 2 * np.pi / 3, ARC, 1), (0, -2 * np.pi / 3, [(l, -k) for l, k in ARC], 1),
         (2, 0.0, [(0.35, 0), (0.325 * np.pi, 1 / 0.325), (0.7, 0), (0.325 * np.pi, 1 / 0.325), (0.35, 0)], 2),
         (3, -np.pi / 4, [(0.3, 0), (0.45 * np.pi, 1 / 0.3), (0.3, 0)], 3), (3, 3 * np.pi / 4, [(0.3, 0), (0.45 * np.pi, 1 / 0.3), (0.3, 0)], 3)]


def curve(e, ds=0.0005):
    a, th, segs, b = EDGES[e]
    z, P0, T0, S0, s0 = V[a], [], [], [], 0.0
    for l, k in segs:
        s = np.arange(0, l - ds / 2, ds)
        zz = (lambda x: z + u(th) * (x if k == 0 else (np.exp(1j * k * x) - 1) / (1j * k)))
        P0.append(zz(s)); T0.append(u(th + k * s) * np.ones(len(s))); S0.append(s0 + s)
        z = zz(l); th += k * l; s0 += l
    assert abs(z - V[b]) < 1e-12, (e, z, V[b])
    return np.concatenate(P0 + [[z]]), np.concatenate(T0 + [[u(th)]]), np.concatenate(S0 + [[s0]])


def step5(x):
    x = np.clip(x, 0, 1)
    return x**3 * (10 - 15 * x + 6 * x**2)


pts, tang, eid, arc, LEN, PHI = [], [], [], [], [], []
for e in range(6):
    g, T, L = curve(e)
    pts.append(g); tang.append(T); eid.append(np.full(len(g), e)); arc.append(L); LEN.append(L[-1])
    half = L[-1] / 2
    r = np.linspace(0, half, 4001)
    S = step5((r - RV) / 0.3)
    x = half - r                                           # phi' = 2 psi > 0 on the half-edge: psi = rho near the vertex,
    psi = r * (1 - S) + 0.5 * x / np.sqrt(1 + (x / 0.12)**2) * S   # linear near the saddle, bounded in between
    PHI.append((lambda sp: (sp.antiderivative(), sp))(CubicSpline(r, psi)))
    assert psi[1:-1].min() > 0
pts, tang, eid, arc = map(np.concatenate, (pts, tang, eid, arc))
LEN = np.array(LEN)
MID = [np.interp(LEN[e] / 2, arc[eid == e], pts[eid == e]) for e in range(6)]        # the points s_e
tree = cKDTree(np.round(np.c_[pts.real, pts.imag], 9))   # rounded: points equal up to 1e-16 crash the tree construction
print('edge lengths', np.round(LEN, 3), ' heights of the saddles in u_0',
      np.round([-2 * PHI[e][0](LEN[e] / 2) for e in range(6)], 3))


def coords(z):
    """nearest edge, arc length distance rho to the nearer end, normal coordinate, end vertex, distance to the graph"""
    d, i = tree.query(np.c_[z.real, z.imag], workers=1)
    e = eid[i]; w = (z - pts[i]) * np.conj(tang[i])
    t = np.clip(arc[i] + w.real, 0, LEN[e]); nn = w.imag
    first = t <= LEN[e] / 2
    ends = np.array([[x[0], x[3]] for x in EDGES])
    return e, np.where(first, t, LEN[e] - t), nn, np.where(first, ends[e, 0], ends[e, 1]), d


def phi(e, rho):
    f, f2 = np.zeros(len(e)), np.zeros(len(e))
    for k in range(6):
        m = e == k
        f[m] = -2 * PHI[k][0](rho[m]); f2[m] = -2 * PHI[k][1](rho[m], 1)
    return f, f2


# ---------------------------------------------------------------- u_0 on a coarse grid
hc = 0.0125
xc = np.arange(-2.3, 2.3 + hc / 2, hc); mc = len(xc)
Z = (xc[None, :] + 1j * xc[:, None]).ravel()
e, rho, nn, vv, dist = coords(Z)
dv = abs(Z[:, None] - V[None, :]); near = dv.argmin(1); dn = dv.min(1)
w = phi(e, rho)[0] - nn**2
w = np.where(dn < RV, -dn**2, w)
known = (dist < TUBE) | (abs(Z) > RB)
val = np.where(dist < TUBE, w, OUTER)
idx = -np.ones(mc * mc, int); free = np.where(~known)[0]; idx[free] = np.arange(len(free))
ST = {(0, 0): 20, (0, 1): -8, (0, -1): -8, (1, 0): -8, (-1, 0): -8, (1, 1): 2, (1, -1): 2, (-1, 1): 2, (-1, -1): 2,
      (0, 2): 1, (0, -2): 1, (2, 0): 1, (-2, 0): 1}
rows, cols, vals, rhs = [], [], [], np.zeros(len(free))
for (i, j), c in ST.items():
    nb = free + i * mc + j; un = idx[nb] >= 0
    rows.append(np.where(un)[0]); cols.append(idx[nb[un]]); vals.append(np.full(un.sum(), float(c)))
    rhs -= np.where(un, 0, c * val[nb])
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols)))).tocsc()
sol = splu(A, permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True), diag_pivot_thresh=0.0).solve(rhs)
val[free] = sol
U0 = RectBivariateSpline(xc, xc, val.reshape(mc, mc), kx=3, ky=3)   # first argument y, second x
G0 = val.reshape(mc, mc); L0 = np.zeros_like(G0)
L0[1:-1, 1:-1] = (G0[2:, 1:-1] + G0[:-2, 1:-1] + G0[1:-1, 2:] + G0[1:-1, :-2] - 4 * G0[1:-1, 1:-1]) / hc**2
j0 = abs(L0).argmax()
print('u_0 solved, %d unknowns, %.0f s; Laplacian of u_0 between %.2f and %.2f (largest modulus at %.2f%+.2fi)' %
      (len(free), time.time() - t0, L0.min(), L0.max(), Z[j0].real, Z[j0].imag), flush=True)

# ---------------------------------------------------------------- u on the fine grid
xf = np.arange(-R1 - 3 * H, R1 + 3.5 * H, H); mf = len(xf)
u0 = U0(np.clip(xf, -2.3, 2.3), np.clip(xf, -2.3, 2.3))
uout = EPS * u0 - TAU
Zf = xf[None, :] + 1j * xf[:, None]
d_all = tree.query(np.c_[Zf.real.ravel(), Zf.imag.ravel()], distance_upper_bound=0.1)[0].reshape(mf, mf)
sel = d_all < 0.1
z = Zf[sel]; e, rho, nn, vv, dist = coords(z)
ph, ph2 = phi(e, rho)
ue = EPS * ph - (1 + 0.5 * EPS * ph2) * nn**2
dv = abs(z[:, None] - V[None, :]); vn = dv.argmin(1); dn = dv.min(1)
xi = (z - V[vn]) * np.exp(-1j * ALPHA[vn]) / DELTA
uv = DELTA**2 * (-0.5 * abs(xi)**2 + (0.5 - EPS) * ((1 + xi**DEG[vn])**(2.0 / DEG[vn])).real)
chi = np.where(dn < 0.25, 1 - step5((rho - 0.08) / 0.10), 0.0)
chi = np.where(dn < 0.08, 1.0, chi)
uin = np.where(chi > 0, ue + chi * (uv - ue), ue); uin = np.where(chi == 1, uv, uin)
Uin = np.full((mf, mf), -np.inf); Uin[sel] = uin
inA = Uin > uout
U = np.maximum(Uin, uout)
lap = np.zeros_like(U)
lap[1:-1, 1:-1] = (U[2:, 1:-1] + U[:-2, 1:-1] + U[1:-1, 2:] + U[1:-1, :-2] - 4 * U[1:-1, 1:-1]) / H**2
core = ndimage.binary_erosion(inA, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
disc = abs(Zf) < R1
mass = np.where(disc & ~core, (2 + lap) * H * H / (2 * np.pi), 0.0)
assert 2 + EPS * L0.min() > 0
print('hypothesis of Section 4: min(2 + eps*Laplacian u_0) = %.2f > 0;  on A: max|2 + Laplacian u_1| = %.2f' %
      (2 + EPS * L0.min(), abs(2 + lap[core]).max()))
neg = disc & ~core & (2 + lap < 0)
assert inA[neg].all()
print('grid nodes with negative mass: %d, all in A at its edge, total mass %.1e (dropped)' % (neg.sum(), mass[neg].sum()))
print('width of A: max distance to the graph %.4f, zero-free core contains all points at distance < %.4f' %
      (d_all[core].max(), d_all[~core & sel].min()))
ok = mass > 0
lab, nc = ndimage.label(ok)
print('components of the complement of A:', nc, ' total mass', round(mass.sum(), 4), '(R1^2 = %.4f)' % R1**2)

# ---------------------------------------------------------------- equal zeros
q = np.ascontiguousarray((N * mass).ravel()); okb = np.ascontiguousarray(ok.ravel().astype(np.uint8))
cap = int(N * mass.sum() * 1.05) + 100
cell = np.zeros(cap, dtype=np.int64); lost = ctypes.c_double(0)
cnt = lib.diffuse(P(q), okb.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)), ctypes.c_long(mf),
                  cell.ctypes.data_as(ctypes.POINTER(ctypes.c_long)), ctypes.c_long(cap), ctypes.byref(lost))
cell = cell[:cnt]
ax, ay = xf[cell % mf].copy(), xf[cell // mf].copy()
dup = np.r_[False, cell[1:] == cell[:-1]]          # two zeros in one cell: separate them a little
ax[dup] += H / 3
Neff = cnt / mass.sum()
faces = [int((lab.ravel()[cell] == k).sum()) for k in range(1, nc + 1)]
print('zeros: %d (N = %.1f), per component %s, lost rounding mass %.2f/N' % (cnt, Neff, faces, lost.value))
dz = tree.query(np.c_[ax, ay])[0].min()
print('smallest distance of a zero to the graph %.4f = %.1f / sqrt(N)   (%.0f s)' % (dz, dz * np.sqrt(Neff), time.time() - t0), flush=True)

out = np.zeros(4)


def grad(z):
    lib.field(P(ax), P(ay), cnt, z.real, z.imag, P(out))
    return complex(out[0], -out[1]) / Neff - z, complex(out[2], -out[3]) / Neff     # gradient, K = conj(S2)/N


def newton(z):
    for _ in range(30):
        g, K = grad(z)
        dz = (g - K * np.conj(g)) / (1 - abs(K)**2)
        if abs(dz) > 0.01: dz *= 0.01 / abs(dz)
        z += dz
        if abs(dz) < 1e-13: break
    g, K = grad(z)
    return z, abs(g), K


good = True
vstar = []
for i, v in enumerate(V):
    zz, r, K = newton(v)
    vstar.append(zz)
    is_max = abs(K) < 1
    good &= is_max and abs(zz - v) < DELTA / 4
    print('vertex %d, degree %d: maximum at distance %.4f, eigenvalues %.3f, %.3f, residual %.0e' % (i, DEG[i], abs(zz - v), -1 + abs(K), -1 - abs(K), r))
vstar = np.array(vstar)
for k, E in enumerate(EDGES):
    s, r, K = newton(complex(MID[k]))
    saddle = abs(K) > 1
    dirn = np.sqrt(-K / abs(K) + 0j)
    ends, dev, Ulen = [], 0, []
    for sg in (1, -1):
        zz = s + sg * 0.002 * dirn; h = 0.004; steps = 0
        path = [zz]
        while steps < 3000:
            f = lambda y: (lambda g: g / abs(g))(grad(y)[0])
            k1 = f(zz); k2 = f(zz + h / 2 * k1); k3 = f(zz + h / 2 * k2); k4 = f(zz + h * k3)
            zz += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); steps += 1; path.append(zz)
            if abs(zz - vstar).min() < 0.006: break
        path = np.array(path)
        d, i = tree.query(np.c_[path.real, path.imag])
        own = eid[i] == k
        far = abs(path[:, None] - V[None, :]).min(1) > DELTA
        good &= bool(own[far].all())
        dev = max(dev, d.max()); ends.append(int(abs(zz - vstar).argmin()) if abs(zz - vstar).min() < 0.006 else None)
    want = sorted([E[0], E[3]])
    fine = saddle and None not in ends and sorted(ends) == want and dev < dz
    good &= bool(fine)
    print('edge %d (%d-%d): saddle at distance %.4f, eigenvalues %.3f, %.3f; ascending branches end at %s; max distance to the graph %.4f; %s'
          % (k, want[0], want[1], abs(s - MID[k]), -1 + abs(K), -1 - abs(K), ends, dev, 'as required' if fine else 'NOT as required'), flush=True)
print('RESULT:', 'the graph is realised as claimed' if good else 'FAILURE', ' (%.0f s)' % (time.time() - t0))
