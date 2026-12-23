# Curated by Paata Ivanisvili
# Audit of Lemma 5.4: one big box surrounded by a crowd of unit boxes, and two big boxes, on R^2 (band = unit disc or annulus 0.8 <= |xi| <= 1).
# Reported: (log det Gamma - sum_i log det Gamma_i) / sum_i k_i r_i.  Lemma 5.4 says: bounded below by an absolute constant once the
# relative distance d(c_i,c_i')/(r_i+r_i') exceeds an absolute L.
import mpmath as mp, math, numpy as np, time
mp.mp.dps = 60; rng = np.random.default_rng(2); t0 = time.time()
def jets(rho2, a):
    # K(x) = c int_{a<|xi|<1} cos(x.xi) d xi ; K = G0(rho), K_i = x_i G1, K_ij = delta G1 + x_i x_j G2 ; G_k from J_{1+k}(R rho) R^{1+k}/rho^{1+k}
    rho = mp.sqrt(rho2)
    def part(R):
        if rho < mp.mpf('1e-28'): return [R**2/2, -R**4/8, R**6/48]
        return [R*mp.besselj(1, R*rho)/rho, -(R/rho)**2*mp.besselj(2, R*rho), (R/rho)**3*mp.besselj(3, R*rho)]
    p = part(mp.mpf(1)); q = part(mp.mpf(a)) if a > 0 else [0, 0, 0]; c = 2/(1-mp.mpf(a)**2); return [c*(x-y) for x, y in zip(p, q)]
def gram(P, a):
    n = len(P); G = mp.matrix(3*n, 3*n)
    for i in range(n):
        for j in range(i, n):
            v = (P[i][0]-P[j][0], P[i][1]-P[j][1]); g0, g1, g2 = jets(v[0]**2+v[1]**2, a); B = [[g0, -v[0]*g1, -v[1]*g1], [v[0]*g1, 0, 0], [v[1]*g1, 0, 0]]
            for p in range(2):
                for q in range(2): B[p+1][q+1] = -((g1 if p == q else 0)+v[p]*v[q]*g2)
            for p in range(3):
                for q in range(3): G[3*i+p, 3*j+q] = B[p][q]; G[3*j+q, 3*i+p] = B[p][q]
    return G
def logdet(G):
    L = mp.cholesky(G); return 2*sum(mp.log(L[i, i]) for i in range(G.rows))
def box(c, r, k, mode='generic'):
    if mode == 'line': return [(mp.mpf(c[0]-r+2*r*(i+.5)/k), mp.mpf(c[1])) for i in range(k)]
    q = [(r*math.sqrt(rng.random()), 2*math.pi*rng.random()) for _ in range(k)]; return [(mp.mpf(c[0]+x*math.cos(t)), mp.mpf(c[1]+x*math.sin(t))) for x, t in q]
for a in (0.0, 0.8):
    for L in (1.2, 2.0, 4.0):
        r = 5; R0 = L*(r+1); boxes = [(box((0, 0), r, r, 'line'), r)]; cnt = 0
        for ring in range(2):                                             # two rings of unit boxes at mutual distance >= 2L
            R = R0+ring*2*L; m = int(math.pi/math.asin(min(1, L/R)))
            for j in range(min(m, 11)): t = 2*math.pi*(j+.3*ring)/min(m, 11); boxes.append((box((R*math.cos(t), R*math.sin(t)), 1, 1), 1)); cnt += 1
        S = sum(len(b)*rr for b, rr in boxes); d = logdet(gram([p for b, _ in boxes for p in b], a))-sum(logdet(gram(b, a)) for b, _ in boxes)
        two = [(box((0, 0), 4, 4), 4), (box((L*8, 0), 4, 4), 4)]; d2 = logdet(gram(two[0][0]+two[1][0], a))-sum(logdet(gram(b, a)) for b, _ in two)
        print("alpha=%.1f L=%.1f: big box r=5 + %d unit boxes: %8.3f /%d = %7.3f | two boxes r=4: %8.3f /32 = %7.3f" % (a, L, cnt, float(d), S, float(d)/S, float(d2), float(d2)/32), flush=True)
print("time %.0fs" % (time.time()-t0))
