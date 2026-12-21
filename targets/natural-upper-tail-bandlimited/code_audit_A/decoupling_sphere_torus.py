# Curated by Paata Ivanisvili
# Audit of Lemmas 5.3, 5.4 on S^2 and T^2: joint covariance determinants of (F, grad F) at points of several boxes.
# Questions: antipodal boxes; both parities / one parity; irregular coefficients (long-range correlations);
# annular bands without low frequencies (does the one-box bound -log det <= 12 sum ell + C k r survive?).
import mpmath as mp, numpy as np, math, itertools, time
mp.mp.dps = 50
rng = np.random.default_rng(3); t0 = time.time()

# ---------- sphere: K(x,y) = sum_l a_l P_l(x.y); jets by derivatives of the zonal function ----------
def zonal(a, u):
    # returns k, k', k'' at u = x.y in [-1,1], by the three-term recurrences (differentiated)
    p0, p1 = mp.mpf(1), u; d0, d1 = mp.mpf(0), mp.mpf(1); e0, e1 = mp.mpf(0), mp.mpf(0)
    k = a[0]*p0; kd = mp.mpf(0); kdd = mp.mpf(0)
    if len(a) > 1: k += a[1]*p1; kd += a[1]*d1
    for l in range(1, len(a)-1):
        p2 = ((2*l+1)*u*p1-l*p0)/(l+1)
        d2 = ((2*l+1)*(p1+u*d1)-l*d0)/(l+1)
        e2 = ((2*l+1)*(2*d1+u*e1)-l*e0)/(l+1)
        k += a[l+1]*p2; kd += a[l+1]*d2; kdd += a[l+1]*e2
        p0, p1, d0, d1, e0, e1 = p1, p2, d1, d2, e1, e2
    return k, kd, kdd
def dot(x, y): return sum(p*q for p, q in zip(x, y))
def frame(x):
    e = [mp.mpf(1), 0, 0] if abs(x[0]) < 0.8 else [mp.mpf(0), 1, 0]
    c = dot(e, x); v = [e[i]-c*x[i] for i in range(3)]; n = mp.sqrt(dot(v, v)); v = [q/n for q in v]
    w = [x[1]*v[2]-x[2]*v[1], x[2]*v[0]-x[0]*v[2], x[0]*v[1]-x[1]*v[0]]
    return v, w
def gram_sphere(P, a, T):
    # gradient in natural units: (1/T) d/d(tangent)
    n = len(P); G = mp.matrix(3*n, 3*n); fr = [frame(p) for p in P]
    for i in range(n):
        for j in range(n):
            u = dot(P[i], P[j]); u = max(min(u, mp.mpf(1)), mp.mpf(-1)); k, kd, kdd = zonal(a, u)
            G[3*i, 3*j] = k
            for q in range(2):
                G[3*i, 3*j+1+q] = kd*dot(P[i], fr[j][q])/T; G[3*i+1+q, 3*j] = kd*dot(fr[i][q], P[j])/T
                for s in range(2):
                    G[3*i+1+q, 3*j+1+s] = (kdd*dot(fr[i][q], P[j])*dot(P[i], fr[j][s])+kd*dot(fr[i][q], fr[j][s]))/T**2
    return G
def logdet(G): return mp.log(abs(mp.det(G)))
def chart_pt(c, s, T):
    v, w = frame(c); a = s[0]/T; b = s[1]/T; r = mp.sqrt(1-a*a-b*b)
    return [r*c[i]+a*v[i]+b*w[i] for i in range(3)]
def box_pts(r, k, mode):
    if mode == 'generic': q = [(r*math.sqrt(rng.random()), 2*math.pi*rng.random()) for _ in range(k)]; return [(mp.mpf(a*math.cos(t)), mp.mpf(a*math.sin(t))) for a, t in q]
    if mode == 'cluster': return [(mp.mpf(0.02*r*rng.normal()), mp.mpf(0.02*r*rng.normal())) for _ in range(k)]
    if mode == 'line': return [(mp.mpf(-r+2*r*(i+0.5)/k), mp.mpf(0)) for i in range(k)]
def ell(S, r): return sum(mp.log(4*r/mp.sqrt((p[0]-q[0])**2+(p[1]-q[1])**2)) for p, q in itertools.combinations(S, 2))
def coeffs(T, kind, alpha=0.0):
    a = []
    for l in range(int(T)+1):
        g = 1.0 if l >= alpha*T else 0.0
        if kind == 'odd degrees x 0.05' and l % 2: g *= 0.05
        if kind == 'even only' and l % 2: g = 0.0
        if kind == 'random in [0.1,1]': g *= rng.uniform(0.1, 1)
        a.append(mp.mpf(g*(2*l+1)/(4*math.pi)/T**2))
    return a
print("(S) S^2, T = 60: boxes at c and -c (antipodal), radii 3 and 2, k = 3 and 2 points")
print("    log det Gamma - sum_i log det Gamma_i   [Lemma 5.4: >= -C sum k_i r_i = -C*13]")
T = 60
for kind, al in (('flat', 0.0), ('flat', 0.8), ('odd degrees x 0.05', 0.0), ('random in [0.1,1]', 0.5), ('even only', 0.0)):
    a = coeffs(T, kind, al); row = []
    for mode in ('generic', 'cluster', 'line'):
        c = [mp.mpf(0), mp.mpf(0), mp.mpf(1)]; cm = [-q for q in c]
        S1, S2 = box_pts(3, 3, mode), box_pts(2, 2, mode); P1 = [chart_pt(c, s, T) for s in S1]; P2 = [chart_pt(cm, s, T) for s in S2]
        d1, d2, d12 = (logdet(gram_sphere(Q, a, T)) for Q in (P1, P2, P1+P2)); row.append(float(d12-d1-d2))
    # exact antipodes, one point each
    dA = logdet(gram_sphere([c, cm], a, T))-2*logdet(gram_sphere([c], a, T))
    print("    %-20s alpha=%.1f  generic %8.3f  cluster %8.3f  line %8.3f | exact antipodes %8.3f" % (kind, al, *row, float(dA)))
print("(S1) one box on S^2 (T = 60): (-log det Gamma - 12 sum ell)/(k r)   [Lemma 5.3: bounded above], annular band alpha = 0.8 and full band")
for al in (0.0, 0.8):
    a = coeffs(T, 'flat', al)
    for r in (1, 3, 5):
        k = r; row = []
        for mode in ('generic', 'cluster', 'line'):
            S = box_pts(r, k, mode); c = [mp.mpf(0), mp.mpf(0), mp.mpf(1)]
            row.append(float((-logdet(gram_sphere([chart_pt(c, s, T) for s in S], a, T))-12*ell(S, r))/(k*r)))
        print("    alpha=%.1f r=k=%d: generic %7.2f cluster %7.2f line %7.2f" % (al, r, *row))

# ---------- torus: K(d) = T^-2 sum_k g(k) cos(k.d/T) ----------
def gram_torus(P, g, T):
    n = len(P); ks = np.array([[i, j] for i in range(-int(T), int(T)+1) for j in range(-int(T), int(T)+1)]); w = g(ks/T)
    ks = ks[w > 0]; w = w[w > 0]; G = mp.matrix(3*n, 3*n); K = [(mp.mpf(int(k[0]))/T, mp.mpf(int(k[1]))/T, mp.mpf(float(v))/T**2) for k, v in zip(ks, w)]
    # columns: rows of the factor A with Gamma = A A^*
    A = mp.matrix(3*n, 2*len(K))
    for i, p in enumerate(P):
        for q, (kx, ky, v) in enumerate(K):
            ph = kx*p[0]+ky*p[1]; c, s = mp.cos(ph), mp.sin(ph); rt = mp.sqrt(v)
            A[3*i, 2*q] = rt*c; A[3*i, 2*q+1] = rt*s
            A[3*i+1, 2*q] = -rt*kx*s; A[3*i+1, 2*q+1] = rt*kx*c; A[3*i+2, 2*q] = -rt*ky*s; A[3*i+2, 2*q+1] = rt*ky*c
    return A*A.T
print("(T) T^2, T = 14, coefficients equal to 1 only on two opposite balls of radius 0.25 T (centre 0.7 e_1 T), else 0 or 0.2-irregular")
T = 14
def g_two(x): return ((np.hypot(np.abs(x[:, 0])-0.7, x[:, 1]) <= 0.25)*1.0)
def g_irr(x): return np.where(np.hypot(np.abs(x[:, 0])-0.7, x[:, 1]) <= 0.25, 1.0, 0.0)+5.0*((np.abs(x[:, 0]) < 1e-9) & (np.abs(x[:, 1]) < 0.3))
for name, g in (('two balls', g_two), ('two balls + a heavy line of low modes', g_irr)):
    for D in (8, 20, 40):
        S1, S2 = box_pts(2, 2, 'generic'), box_pts(1, 1, 'generic'); P1 = [(s[0], s[1]) for s in S1]; P2 = [(s[0]+D, s[1]) for s in S2]
        d1, d2, d12 = (logdet(gram_torus(Q, g, T)) for Q in (P1, P2, P1+P2))
        print("    %-38s D=%2d: log det - sum = %8.4f; one box: (-log det - 12 ell)/(k r) = %.2f" % (name, D, float(d12-d1-d2), float((-d1-12*ell(S1, 2))/4)))
print("time %.0fs" % (time.time()-t0))
