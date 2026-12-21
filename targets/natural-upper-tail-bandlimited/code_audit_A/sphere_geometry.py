# Curated by Paata Ivanisvili
# Audit of section 9 (sphere): (a) Jacobian of the chart w.r.t. the measure mu = dvol(x) db, value 1 at 0 and size on |w|<1/8;
# (b) |Im chi_c(s)| <= 1.13 |Im s|/T and d(x(chi_c(s)),c) <= 1.03|s|; (c) (G3)(d): lower bound |1 - z.c| >= 0.1 (D/T)^2 and
# |Im theta| <= |Im z| up to the antipode, adversarially minimised; (d) tube inequality (G2) for one and for many overlapping balls.
import numpy as np, math
from numpy.polynomial import legendre as L
rng = np.random.default_rng(11)
def chart(w, m):   # c = e_{m+1}, O_c = first m coordinates, w = s/T complex
    return np.concatenate([w, np.sqrt(1-(w*w).sum(-1, keepdims=True)+0j)], axis=-1)
def coords(z):     # (x,b) as a point of R^{m+1} x R^{m+1}
    a = z.real; b = z.imag; return a/np.linalg.norm(a), b
def jac(w, m, h=1e-6):
    # density of chi^* mu w.r.t. Lebesgue: differential of w -> (x,b) in orthonormal frames of T_x S^m x T_x S^m
    z = chart(w, m); x, b = coords(z); cols = []
    for j in range(m):
        for dw in (1, 1j):
            e = np.zeros(m, complex); e[j] = dw*h; x1, b1 = coords(chart(w+e, m)); x0, b0 = coords(chart(w-e, m)); cols.append(((x1-x0)/(2*h), (b1-b0)/(2*h)))
    q, _ = np.linalg.qr(np.column_stack([x, rng.normal(size=(m+1, m))])); E = q[:, 1:]
    M = np.array([np.concatenate([E.T@dx, E.T@db]) for dx, db in cols]); return abs(np.linalg.det(M))
for m in (2, 3, 4):
    J0 = jac(np.zeros(m, complex), m); vals = []; r1 = 0; r2 = 0
    for _ in range(4000):
        w = rng.normal(size=m)+1j*rng.normal(size=m); w *= 0.125*rng.random()**(1/(2*m))/np.linalg.norm(w); vals.append(jac(w, m)); z = chart(w, m)
        r1 = max(r1, np.linalg.norm(z.imag)/np.linalg.norm(w.imag)); x = z.real/np.linalg.norm(z.real); r2 = max(r2, math.acos(min(1, x[-1]))/np.linalg.norm(w))
    print("m=%d: J(0)=%.6f, J on |w|<1/8 in [%.3f, %.3f]; max |Im chi|/|Im w| = %.4f (<=1.13); max angle/|w| = %.4f (<=1.03)" % (m, J0, min(vals), max(vals), r1, r2))
# (c) adversarial: z = chi_{c'}(s), |s| = D/8 (at most T/8), minimise |1-z.c|/(D/T)^2, maximise |Im theta|/|Im z|
best = 9e9; worst = 0
for _ in range(400000):
    ph = math.pi*(1-rng.random()**3) if rng.random() < 0.5 else math.pi*rng.random()
    if ph < 1e-3: continue
    w = rng.normal(size=2)+1j*rng.normal(size=2)*rng.choice([0.1, 1, 10]); w *= min(ph/8, 0.125)/np.linalg.norm(w)
    zc = math.cos(ph)*np.sqrt(1-(w*w).sum()+0j)+math.sin(ph)*w[0]          # z.c with c at angle ph from c' in the direction e_1
    im = np.linalg.norm(chart(w, 2).imag); th = np.arccos(zc)
    best = min(best, abs(1-zc)/ph**2); worst = max(worst, abs(th.imag)-im)
print("(c) min |1-z.c|/(D/T)^2 = %.4f (used: >= 0.1, except near the antipode where 1-a.c >= 1); max(|Im theta|-|Im z|) = %.2e (<= 0)" % (best, worst))
# (d) (G2) on S^2 by Monte Carlo: LHS / (sup overlap * ||h||^2) for extremal h (reproducing kernels at complex points) and overlapping families
T = 25; A = 3.0; deg = np.arange(T+1); al = (2*deg+1)/(4*math.pi)
def K(u): return L.legval(u, al)           # kernel of the degree<=T space (norm L^2(vol))
def lhs_ball(c, O, rho, hfun, n=4000):
    u = rng.normal(size=(n, 4)); u = u/np.linalg.norm(u, axis=1)[:, None]*(rho*rng.random(n)**0.25)[:, None]; s = (u[:, :2]+1j*u[:, 2:])/T
    z = s@O.T+np.sqrt(1-(s*s).sum(1)+0j)[:, None]*c; v = math.pi**2/2*rho**4
    return v*np.mean(np.abs(hfun(z))**2*np.exp(-2*A*np.linalg.norm(u[:, 2:], axis=1)))
def frame(c):
    q, _ = np.linalg.qr(np.column_stack([c, rng.normal(size=(3, 2))])); q[:, 0] = c; return q[:, 1:]
rat = []
for trial in range(12):
    y = rng.normal(size=3); y /= np.linalg.norm(y); Y = np.exp(1j*0)*y
    h = lambda z: K(z@Y); nh = T**2*K(np.array(1.0))         # ||h||^2_{L^2(v)} = T^2 K(y,y)
    rat.append(lhs_ball(y, frame(y), 3.0, h)/nh)
N = 60; cs = rng.normal(size=(N, 3)); cs /= np.linalg.norm(cs, axis=1)[:, None]; rh = rng.choice([1.0, 2.0, 3.0], N); th = 1/rh**2
y = cs[0]; h = lambda z: K(z@y); tot = sum(t*lhs_ball(c, frame(c), r, h, 1500) for c, r, t in zip(cs, rh, th))
g = rng.normal(size=(20000, 3)); g /= np.linalg.norm(g, axis=1)[:, None]; ov = max(sum(t*(T*np.arccos(np.clip(g@c, -1, 1)) <= 2*r) for c, r, t in zip(cs, rh, th)))
print("(d) one ball at the peak: LHS/||h||^2 = %.3f; %d overlapping balls: LHS/(Theta ||h||^2) = %.4f" % (np.mean(rat), N, tot/(ov*T**2*K(np.array(1.0)))))
