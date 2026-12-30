# Curated by Paata Ivanisvili
# N121, audit 3: Sections 2.1-2.6 of HIGHER_1.md on random polytopes (floating point, not a proof): formula (2.1), S(c-z) >= 2 pi A_lambda, (2.9)-type bounds, Proposition 4: A_lambda >= lower bound of H
# computed by the function LB of the program (shared library), for random boxes around (m,a,T,z).   Usage: seed seconds path_to_library
import sys, time, ctypes, numpy as np
from scipy.spatial import ConvexHull, QhullError
seed, Tm, lib = sys.argv[1], float(sys.argv[2]), sys.argv[3]; sys.argv = ["x", seed, "0"]; src = open(__file__.replace("test_h1_chain", "test_d3_polytopes")).read(); exec(src[:src.index("cube = np.array")])
Lb = ctypes.CDLL(lib); D10, D8 = ctypes.c_double*10, ctypes.c_double*8
for f in ("lib_LB", "lib_search"): getattr(Lb, f).restype = ctypes.c_double
Lb.lib_init(); e = lambda b: b*(.5/np.sqrt(1+b*b)-np.pi/12-np.arctan(b)/6); N = 1500; y = (np.arange(N)+.5)/N; NW = 180; om = (np.arange(NW)+.5)/NW*2*np.pi; Om = np.c_[np.cos(om), np.sin(om)]
sl = {k: 9. for k in ("(2.4)-(2.8): (S(c-z)-2pi A)/m^2", "Prop. 4: (A-LB)/m^2", "(c-z)/w")}; err = 0.; cnt = [0, 0, 0]; t0 = time.time()
while time.time()-t0 < Tm:
    n = rng.integers(4, 13); k = rng.integers(3); V = rng.normal(size=(n, 3))*(10**rng.uniform(-1, .2, 3) if k else 1)
    if k == 2: j = rng.integers(3, 9); t = 2*np.pi*np.arange(j)/j; h = 10**rng.uniform(-2, 0); V = np.vstack([[0, 0, 1.], np.c_[h*np.cos(t), h*np.sin(t), 0*t]])+rng.uniform(0, .3)*rng.normal(size=(j+1, 3)); 
    if k < 2 or rng.random() < .3: Q, _ = np.linalg.qr(rng.normal(size=(3, 3))); V = V @ Q
    V[:, 2] *= rng.choice([-1, 1]); V[:, 2] -= V[:, 2].min(); V /= V[:, 2].max()
    if rng.random() < .4: V = np.vstack([V, V[np.argmax(V[:, 2])]+np.c_[rng.normal(size=(3, 2))*10**rng.uniform(-1.5, .3), -10**rng.uniform(-4, -1.5, 3)]])     # wide near the top
    try: d = data(V)
    except (QhullError, ValueError): continue
    if d is None: continue
    c, cb, s, w, _ = d; H = ConvexHull(V); S = H.area; z = s[2]-w/3; E = set()
    for T in H.simplices:
        for a_, b_ in ((0, 1), (1, 2), (0, 2)): E.add(tuple(sorted((T[a_], T[b_]))))
    E = np.array(list(E)); A, B = V[E[:, 0]], V[E[:, 1]]; p = np.zeros(N); hh = np.zeros((N, NW))
    for i, x in enumerate(y):
        m_ = (A[:, 2]-x)*(B[:, 2]-x) < 0; t = (x-A[m_, 2])/(B[m_, 2]-A[m_, 2]); q = A[m_, :2]+t[:, None]*(B[m_, :2]-A[m_, :2]); q = q[np.argsort(np.arctan2(*(q-q.mean(0)).T[::-1]))]; p[i] = np.hypot(*(q-np.roll(q, 1, 0)).T).sum(); hh[i] = (q @ Om.T).max(0)
    phi = p/2/np.pi; low_ = V[np.argmin(V[:, 2]), :2]; top = V[np.argmax(V[:, 2]), :2]; a = np.linalg.norm(top-low_); bp = np.diff(np.vstack([(low_ @ Om.T)[None], (hh[1:]+hh[:-1])/2, (top @ Om.T)[None]]), axis=0)*N
    err = max(err, abs(1/3+e(bp).mean()-z)); m = phi.max(); T = y[phi.argmax()]; sl["(c-z)/w"] = min(sl["(c-z)/w"], (cb[2]-z)/w); cnt[0] += 1
    def AA(l): e0 = 1-np.sqrt(1-l*l); th = np.sqrt(1-l*l)/l; et = np.sqrt(1+a*a)-l-np.sqrt(1-l*l)*a if a > th else 0.; rho = 1-e0+np.where(y < z, e0*(1+4*(z-y)/(1-y)), 0); return (l*(y-z)*phi-.5*rho*phi**2-et*np.maximum(z-y, 0)*phi).mean()
    if not 0 < z < 1: continue
    for l in (1., rng.uniform(.1, 1)):
        if l == 1 or z <= 1/3: sl["(2.4)-(2.8): (S(c-z)-2pi A)/m^2"] = min(sl["(2.4)-(2.8): (S(c-z)-2pi A)/m^2"], (S*(cb[2]-z)-2*np.pi*AA(l))/m**2+1e-3)
    r = lambda: rng.random()*10**rng.uniform(-3, -.7); T1, T2 = max(0, T-r()-1/N), min(1, T+r()+1/N); T2 = 1. if T2 > .97 else T2; T1 = max(T1, .01) if T2 == 1 else T1; b = [m*(1-r()), m*(1+r()), max(0, a-r()), a+r(), T1, T2, max(1e-3, z-r()), min(.99, z+r())]; q = D10(); v = Lb.lib_search(D8(*b), q, 150)
    if v > -1e3*m*m: sl["Prop. 4: (A-LB)/m^2"] = min(sl["Prop. 4: (A-LB)/m^2"], (AA(q[1])-v)/m**2); cnt[1 if T2 < 1 else 2] += 1
print("%d polytopes; (2.1): largest error %.1e; boxes: case A %d, case B %d; smallest slacks:" % (cnt[0], err, cnt[1], cnt[2]), {k: float("%.4g" % x) for k, x in sl.items()})
