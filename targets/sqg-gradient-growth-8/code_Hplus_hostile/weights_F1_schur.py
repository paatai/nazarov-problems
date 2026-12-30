# Curated by Paata Ivanisvili
# (1) weights q_Z of (Q3), q_Y of (Q4); (2) monotonicity of the kernel used for (F1); (3) Schur tests of Lemma 6.1.
import numpy as np
from scipy import integrate
rng = np.random.default_rng(5)
def chi1(s): return np.clip(2-s, 0, 1)                      # =1 for s<=1, =0 for s>=2 (Lipschitz model)

# (1) q_Z = chi(x/X)chi(y/X)w + (1-chi(x/X))(X/x)^(1/2)chi(8x/R)chi(y/X) + 8(1-chi(y/X))(1+log(y/X))chi(8y/R)chi(8x/R)
for ratio in [1e2, 1e4, 1e6]:
    X, R = 1.0, ratio
    r = 10**rng.uniform(-3, np.log10(R/8), 400000); t = rng.random(400000)*np.pi/2
    x, y = r*np.cos(t), r*np.sin(t)
    a, bb = chi1(x/X), chi1(y/X); w = 5-(x-y)/X
    q = a*bb*w+(1-a)*np.sqrt(X/np.maximum(x, 1e-300))*chi1(8*x/R)*bb+8*(1-bb)*(1+np.log(np.maximum(y, 1e-300)/X))*chi1(8*y/R)*chi1(8*x/R)
    print("R0/X = %g: min q_Z (R0/X)^(1/2) on Q_{R0/8} = %.3f, max q_Z/(1+log(R0/X)) = %.3f" % (ratio, (q*np.sqrt(ratio)).min(), q.max()/(1+np.log(ratio))))
s = np.linspace(-2, 60, 2000001); g = np.minimum(1, np.exp(-s))
phi = np.where(s < 0, -s+1, np.exp(-np.maximum(s, 0)))
print("q_Y/l: max on s>=-2:", phi.max(), " min on s<=1:", phi[s <= 1].min(), " (1/e = %.4f)" % np.exp(-1), " max phi/g:", (phi/g).max())

# (2) Dirichlet heat kernel of (0,pi): d/dx p_t(x,x') >= 0 for x <= min(x', pi/2)
k = np.arange(1, 400)
worst = np.inf
for _ in range(4000):
    T = 10**rng.uniform(-3, 1); xp = rng.uniform(0.02, np.pi-0.02); xx = rng.uniform(0, min(xp, np.pi/2))
    d = np.sum(k*np.exp(-k*k*T)*np.cos(k*xx)*np.sin(k*xp)); sc = np.sum(k*np.exp(-k*k*T))
    worst = min(worst, d/sc)
print("(F1): min of d_x p_t(x,x') / scale for x <= min(x',pi/2):", worst)

# (3) Lemma 6.1 (i): int r^-1 min(1,xx'/r^2)(x/x')^(1/2) dz' = C x;  one-dimensional kernels of (ii)
def inner(xp):
    f = lambda v: min(1, xp/((1-xp)**2+v*v))/np.hypot(1-xp, v)
    return 2*integrate.quad(f, 0, 50, points=[abs(1-xp), 1], limit=400)[0]*xp**-.5+2*xp**.5*integrate.quad(lambda v: v**-3, 50, np.inf)[0]
C = integrate.quad(lambda q: inner(q*q)*2*q, 1e-6, 1, limit=400, epsrel=1e-4)[0]+integrate.quad(inner, 1, 200, limit=400, epsrel=1e-4)[0]
print("Lemma 6.1 (i): C =", C, "(finite; tail of order 200^(-1/2) omitted)")
best = 0
for h in 10.0**np.arange(-8, 1):
    u = np.exp(np.linspace(np.log(h*1e-3), np.log(1e3), 6000)); du = np.gradient(u); H = h+u
    for x0 in 10.0**np.arange(np.log10(h)-2, 1.5, .5):
        H0 = h+x0
        A = np.sum(np.where(H >= 4*H0, np.sqrt(H0/H)/u, 0)*du); B = np.sum(np.where(H <= H0/4, np.sqrt(H/H0)/x0, 0)*du)
        A2 = np.sum(np.where(H <= H0/4, np.sqrt(H0/H)*u/x0**2, 0)*du); B2 = np.sum(np.where(H >= 4*H0, np.sqrt(H/H0)*x0/u**2, 0)*du)
        best = max(best, A, B, A2, B2)
print("Lemma 6.1 (ii): largest row/column integral of the one-dimensional kernels, h from 1e-8 to 1:", best)
