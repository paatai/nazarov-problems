# Curated by Paata Ivanisvili
# own test of Lemmas 6.1-6.3 with discrete measures nu (limits of functions): (E1), (E2), (E3), and the logarithmic inequality
import numpy as np
b = np.load('b.npy'); c = np.load('c.npy'); NT = len(b)-1; kap = np.array([1, 2, 5, 13, 37.])
a = np.zeros((5, NT+1)); a[0] = b+c.sum(1); a[0, 0] = 1
for j in range(4): a[j+1] = -c[:, j]
M = 1024; rho = .97*np.exp(2j*np.pi*np.arange(M)/M); A = np.array([np.polynomial.polynomial.polyval(1/rho, a[j]) for j in range(5)])
al = 7/5; be = 2*2**.5-(1+2**.5)*al
def Hs(x, t, ys, ms):                      # H and s for i = 1, m = 2
    aa = x-ys[:, None]; bb = x-ys[None, :]; w = (ms[:, None]*ms[None, :]).ravel(); aa = np.broadcast_to(aa, (len(ys),)*2).ravel(); bb = np.broadcast_to(bb, (len(ys),)*2).ravel()
    r2 = aa*aa+bb*bb; H = s = 0
    for j in range(5):
        D = r2[:, None]-2*rho*(aa*bb)[:, None]+(1-rho**2)*kap[j]*t*t
        H = H+(D**-.5*A[j]).mean(1).real; s = s+((1-rho**2)*kap[j]*t*D**-1.5*A[j]).mean(1).real
    return (w*H).sum()/(2*np.pi**.5), (w*s).sum()/(2*np.pi**.5), (w*t*(r2+t*t)**-1.5).sum()
def T1(x, ys, ms):                          # original kernels: a = x-y_3, d = y_3-y_2
    a_ = x-ys[:, None]; d = ys[:, None]-ys[None, :]; return ((al*a_+be*d)*(a_*a_+d*d)**-1.5*ms[:, None]*ms[None, :]).sum()/(2*np.pi**.5)
rng = np.random.default_rng(5); lap = []; e1 = []; e3 = []
for trial in range(40):
    k = rng.integers(1, 6); ys = np.sort(rng.uniform(-1, 1, k)); ms = rng.exponential(1, k)
    for _ in range(12):
        x = rng.uniform(-1.5, 1.5); t = 10**rng.uniform(-1.5, .5); h = 2e-3*t
        H0, s, base = Hs(x, t, ys, ms); L = (Hs(x+h, t, ys, ms)[0]+Hs(x-h, t, ys, ms)[0]+Hs(x, t+h, ys, ms)[0]+Hs(x, t-h, ys, ms)[0]-4*H0)/h**2
        lap.append(L*t*t/abs(H0)); e1.append(s/base*2*np.pi**.5)
    x = rng.uniform(-1.5, 1.5)
    if min(abs(x-ys)) > .05:
        t = 1e-4; V = -(Hs(x+1e-4, t, ys, ms)[0]-Hs(x-1e-4, t, ys, ms)[0])/2e-4; e3.append(abs(V-T1(x, ys, ms))/abs(T1(x, ys, ms)))
print('(E2) smallest t^2 Laplace(H)/H over 480 points: %.3g' % min(lap)); print('(E1) smallest s/(base/(2 sqrt pi)): %.4f (needed: 0.005)' % min(e1)); print('(E3) largest relative error of V at t=1e-4: %.1e (%d points)' % (max(e3), len(e3)))
def TM(x, ys, ms, m):                       # i = M: c_m * sum of kernels (x-y_l)/S^{(m+1)/2}
    g = np.array(np.meshgrid(*[ys]*m, indexing='ij')).reshape(m, -1); w = np.prod(np.array(np.meshgrid(*[ms]*m, indexing='ij')).reshape(m, -1), 0)
    z = x[:, None, None]-g[None]; S = (z**2).sum(1); return z.sum(1), S, w
from math import gamma, pi
for name, m in (('i=1, m=2', 2), ('i=M, m=2', 2), ('i=M, m=3', 3)):
    worst = 9
    for trial in range(30):
        k = rng.integers(1, 5); ys = np.sort(rng.uniform(-1, 1, k)); ms = rng.exponential(1, k); xl = rng.uniform(-1.2, .8); h = 10**rng.uniform(-1.2, .3); xr = xl+h*rng.uniform(.3, 3)
        N = 4000; x = xl+(xr-xl)*(np.arange(N)+.5)/N; xc = xl+(xr-xl)*(np.arange(60)+.5)/60
        if name == 'i=1, m=2': f = np.array([T1(u, ys, ms) for u in x]); s = np.array([Hs(u, h, ys, ms)[1] for u in xc])
        else:
            cm = .5*(4*pi)**(-m/2)*4**((m+1)/2)*gamma((m+1)/2); z, S, w = TM(x, ys, ms, m); f = cm*(w*z*S**(-(m+1)/2)).sum(1); z, S, w = TM(xc, ys, ms, m); s = cm*h*(w*(S+h*h)**(-(m+1)/2)).sum(1)
        for v0 in np.concatenate([-f[rng.integers(0, N, 6)], [0]]):
            lhs = np.log(abs(f+v0)+1e-300).mean()*(xr-xl); rhs = np.log(s).mean()*(xr-xl)-pi*h; worst = min(worst, (lhs-rhs)/h)
    print('Lemma 6.1,', name, ': smallest (left - right)/h = %.3f (must be >= 0)' % worst)
