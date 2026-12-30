# Curated by Paata Ivanisvili
# Lemma 13.13 and 13.14 on examples: (E+) with p on the boundary and kappa<1/n, and with p interior (ellipse), (E0), (E-).
# For random x in C, z in K: h((1-r)x+rz) <= r, and mes(A_0 cap [x,z]) >= (1-delta)|x-z| with equality only near extremal needles.
import numpy as np
rng = np.random.default_rng(11)
def gauge_boundary(w, p, inK):         # j(w) = min{rho: w in p+rho(K-p)} by bisection on the ray
    lo, hi = 0.0, 1.0
    if np.linalg.norm(w-p) < 1e-14: return 0.0
    for _ in range(60):
        mid = (lo+hi)/2
        if mid > 0 and inK(p+(w-p)/mid): hi = mid
        else: lo = mid
    return hi
def sample(inK, box, n):
    out = []
    while len(out) < n:
        w = rng.uniform(box[0], box[1])
        if inK(w): out.append(w)
    return np.array(out)
def run(name, h, inK, box, extremal, delta, trials=400):
    bad = 0; mn = 9; closest = None
    P = sample(inK, box, 4000); H = np.array([h(w) for w in P]); Cc = P[H <= 0]
    for _ in range(trials):
        x = Cc[rng.integers(len(Cc))]; z = P[rng.integers(len(P))]
        r = np.linspace(0, 1, 401); g = np.array([h((1-q)*x+q*z) for q in r])
        if np.any(g > r+1e-9): bad += 1
        frac = np.mean(g <= 1-delta)
        d = extremal(x, z)
        if frac < mn: mn, closest = frac, d
    # extremal needles themselves
    print('%-34s violations of h<=r: %d; smallest share of A_0 on random segments: %.4f (1-delta=%.2f), its distance from N: %.3f; share of C: %.3f' % (name, bad, mn, 1-delta, closest, len(Cc)/len(P)))
s = 0.6; delta = 0.4
# (E+) disc |w-e2|<=1, p=0 on the boundary
inD = lambda w: w[0]**2+(w[1]-1)**2 <= 1+1e-12
p = np.zeros(2); h1 = lambda w: (gauge_boundary(w, p, inD)-s)/(1-s)
def ext1(x, z):
    j = gauge_boundary(z, p, inD); return abs(j-1)+np.linalg.norm(x-s*z)
run('(E+) disc, p on the boundary', h1, inD, (np.array([-1, 0]), np.array([1, 2])), ext1, delta)
# closed form of j for the disc through 0: w/rho on |v-e2|<=1  <=>  rho >= |w|^2/(2 w2)
W = sample(inD, (np.array([-1, 0]), np.array([1, 2])), 300)
print('   j against |w|^2/(2 w_2): %.2e' % max(abs(gauge_boundary(w, p, inD)-(w@w)/(2*w[1])) for w in W))
# masses for kappa=1/3: density w2^(1/kappa-2)=w2 ; mu(sK)=s^3
M = 400000; r = np.sqrt(rng.random(M)); th = 2*np.pi*rng.random(M); X = np.c_[r*np.cos(th), 1+r*np.sin(th)]; wt = X[:, 1]
jj = (X**2).sum(1)/(2*X[:, 1])
for lam in (0, .3, .6, 1-delta):
    rho = s+lam*(1-s); print('   kappa=1/3: mu(h<=%.2f)=%.4f  Q=%.4f' % (lam, (wt*(jj <= rho)).sum()/wt.sum(), rho**3))
# (E+) ellipse, interior p, kappa=1/2
inE = lambda w: w[0]**2/4+w[1]**2 <= 1; pe = np.array([.7, .3]); h2 = lambda w: (gauge_boundary(w, pe, inE)-s)/(1-s)
ext2 = lambda x, z: abs(gauge_boundary(z, pe, inE)-1)+np.linalg.norm(x-pe-s*(z-pe))
run('(E+) ellipse, p interior', h2, inE, (np.array([-2, -1]), np.array([2, 1])), ext2, delta)
# (E0) psi=y^2, a=1, window t>=-6
a = 1.0; h3 = lambda w: 1+(w[1]+w[0]**2)/a; in0 = lambda w: abs(w[0]) <= 1 and w[1] <= -w[0]**2
ext3 = lambda x, z: abs(x[0]-z[0])+abs(h3(x))+abs(h3(z)-1)
run('(E0) psi=y^2', h3, in0, (np.array([-1, -4]), np.array([1, 0])), ext3, delta)
# (E-) alpha=2-y^2, S=2, window t<=4
S = 2.0; al = lambda y: 2-y*y; Hh = lambda w: w[1]*al(w[0]/w[1]); h4 = lambda w: (S-Hh(w))/(S-1)
inm = lambda w: w[1] > 0 and abs(w[0]/w[1]) <= 1 and Hh(w) >= 1
ext4 = lambda x, z: abs(h4(x))+abs(h4(z)-1)+abs(x[0]/x[1]-z[0]/z[1])
run('(E-) alpha=2-y^2', h4, inm, (np.array([-4, .4]), np.array([4, 4])), ext4, delta)
