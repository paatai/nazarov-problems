# Curated by Paata Ivanisvili
# Addition to audit_hostile_A2.md: for 0 <= g in C_c^infty(R^n), n >= 3, q = 2/(n-2):   I(g) = int (-Delta g) W_g dx <= 0,   W_g(x) = int Gamma(x-y) (g(y)^q - g(x)^q)_+ dy.
# n = 3 (q = 2).  (1) radial g: I = (8 pi/3) (int g^3 r^2 dr - int g g'^2 r^4 dr), checked against the definition; <= 0 is Hardy's inequality.
# (2) not radial: sums of Gaussians on a 3d grid; W = 2 int_{g(x)}^infty t N_t(x) dt with N_t = Gamma * 1_{g>t} by zero-padded FFT, 48 levels.
import numpy as np
from scipy.fft import rfftn, irfftn
r = np.linspace(1e-6, 12, 240001); h = r[1]-r[0]; tr = lambda y: h*(y.sum()-(y[0]+y[-1])/2)
print('(1) radial: I by the formula, I by the definition, normalized by int g^3')
for name, g, g1 in [('exp(-r^2)', np.exp(-r**2), -2*r*np.exp(-r**2)), ('(1+r^2)^(-0.6) exp(-r/6)', (1+r**2)**-.6*np.exp(-r/6), (1+r**2)**-.6*np.exp(-r/6)*(-1.2*r/(1+r**2)-1/6))]:
    H = np.cumsum(g**2*r**2)*h-g**2*r**3/3; W = H/r; lap = np.gradient(r**2*g1, h)/r**2; n3 = 4*np.pi*tr(g**3*r**2)
    print('  ', name, 8*np.pi/3*(tr(g**3*r**2)-tr(g*g1**2*r**4))/n3, 4*np.pi*tr(-lap*W*r**2)/n3)
N = 72; L = 5.; x = (np.arange(N)+.5)*2*L/N-L; d = x[1]-x[0]; X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
k = np.fft.fftfreq(2*N, 1/(2*N))*d; A, B, C = np.meshgrid(k, k, k, indexing='ij'); R = np.sqrt(A*A+B*B+C*C); G = np.where(R > 0, 1/(4*np.pi*np.maximum(R, 1e-9)), 0); G[0, 0, 0] = 2.3800774/(4*np.pi*d)   # mean of 1/|y| over a unit cube centred at 0: 2.38008
Gh = rfftn(G)*d**3; conv = lambda f: irfftn(rfftn(f, s=(2*N,)*3)*Gh, s=(2*N,)*3)[:N, :N, :N]
print('(2) three-dimensional grid, I / int g^3')
rng = np.random.default_rng(5)
def test(par, name):
    g = np.zeros_like(X); lap = np.zeros_like(X)
    for a, c, s in par: q = ((X-c[0])**2+(Y-c[1])**2+(Z-c[2])**2)/s**2; e = a*np.exp(-q); g += e; lap += e*(4*q-6)/s**2
    T = g.max()*np.linspace(0, 1, 49)**1.5; mid = (T[1:]+T[:-1])/2; W = np.zeros_like(g)
    for t0, t1, t in zip(T[:-1], T[1:], mid): W += conv((g > t).astype(float))*np.clip(t1**2-np.maximum(g, t0)**2, 0, None)
    print('  ', name, round(float((-lap*W).sum()/(g**3).sum()), 4), flush=True)
test([(1, (0, 0, 0), 1.2)], 'one Gaussian (exact value %.4f)' % (8*np.pi/3*(tr(np.exp(-3*r**2)*r**2)-tr(4*r**2*np.exp(-3*r**2)*r**4))/(4*np.pi*tr(np.exp(-3*r**2)*r**2))))
test([(1, (-1.5, 0, 0), .8), (1, (1.5, 0, 0), .8)], 'two equal Gaussians')
test([(1, (0, 0, 0), .5), (.35, (.8, 0, 0), 1.7)], 'narrow on wide')
for i in range(5): test([(rng.uniform(.2, 1), rng.uniform(-2, 2, 3), rng.uniform(.5, 1.5)) for _ in range(int(rng.integers(3, 8)))], 'random sum %d' % i)
