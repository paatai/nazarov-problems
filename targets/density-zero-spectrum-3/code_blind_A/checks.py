# Sanity checks for blind_reconstruction_A.md.  No proof depends on them.
import numpy as np
rng = np.random.default_rng(1)
f = lambda x: np.where(x > 0, np.exp(-1/np.where(x > 0, x, 1)), 0.0)
step = lambda x: f(x)/(f(x)+f(1-x))                     # smooth, 0 for x<=0, 1 for x>=1
zeta = lambda x: step(2-np.abs(x))                      # 1 on [-1,1], 0 outside [-2,2]
bump = lambda x: f(1-x*x)
def kappa(x):                                           # sum over integer translates is 1, 0 outside [-1,1]
    return bump(x)/sum(bump(x-m-np.floor(x)) for m in (-1, 0, 1, 2))
kappa1 = lambda x: step((3-np.abs(x))/2)                # 1 on [-1,1], 0 outside [-3,3]
xg = np.linspace(-3, 3, 3001); k1 = kappa1(xg)
def psi(t):
    t = np.atleast_1d(t); out = np.empty(t.shape)
    for s in range(0, len(t), 4000):
        out[s:s+4000] = np.cos(np.outer(t[s:s+4000], xg))@k1*(xg[1]-xg[0])/(2*np.pi)
    return out

print('(1) expansion (2.1): maximal error at 200 random points of [-25,25]')
tg = np.arange(-150, 150, .05); psig = psi(tg)
def coeffs(ug, J, m_max):                               # c_{j,m}(u) for |j|<=J, |m|<=m_max from samples ug on tg
    s = np.linspace(-1, 1, 401); js = np.arange(-J, J+1); C = np.empty((2*J+1, 2*m_max+1), complex)
    for m in range(-m_max, m_max+1):
        uh = np.exp(-1j*np.outer(s+m, tg))@ug*.05
        C[:, m+m_max] = np.exp(1j*np.outer(js, s))@(uh*kappa(s))*(s[1]-s[0])/(2*np.pi)
    return C
t = rng.uniform(-25, 25, 200); J, m_max = 90, 14
Psi = np.array([psi(t-j) for j in range(-J, J+1)])
for name, u in (('t exp(-(t-.3)^2)', lambda t: t*np.exp(-(t-.3)**2)), ('psi', psi), ('u_T, T=4', lambda t: psi(t)*(1-zeta(t/4))), ('u_T, T=9', lambda t: psi(t)*(1-zeta(t/9)))):
    C = coeffs(u(tg), J, m_max); E = np.exp(1j*np.outer(np.arange(-m_max, m_max+1), t))
    print('    u = %-17s sup|u|=%.1e  error=%.1e' % (name, abs(u(tg)).max(), abs(np.einsum('jt,jm,mt->t', Psi, C, E)-u(t)).max()))

print('(2) tails: sum |c_{jm}(u_T)| (1+|j|)^2 (1+|m|)^2 for growing T (|j|<=130)')
print('   ', '  '.join('T=%d: %.1e' % (T, (abs(coeffs(psig*(1-zeta(tg/T)), 130, 8))*np.outer((1+abs(np.arange(-130, 131)))**2, (1+abs(np.arange(-8, 9)))**2)).sum()) for T in (3, 6, 12, 24, 48)))

print('(3) kernel: bounds (2.3), (2.4)')
def D(x, L):
    s = np.sin(x/2); small = abs(s) < 1e-9
    return np.where(small, 1.0, np.sin(L*x/2)/(L*np.where(small, 1, s)))
def mean(L, M):
    n = 4*L*M; return (D(2*np.pi*np.arange(n)/n, L)**(2*M)).mean()
for eps, M in ((.2, 3), (.05, 6), (.01, 10)):
    L = int(np.ceil(2*np.pi/eps)); n = 8*L*M; x = 2*np.pi*np.arange(n)/n; x = np.where(x > np.pi, x-2*np.pi, x); V = D(x, L)**(2*M); V /= V.mean()
    k = np.fft.fftfreq(n, 1/n); Vh = np.fft.fft(V); far = abs(x) >= eps; B = 2*np.pi*L*np.sqrt(M); r = []
    for d in range(4):
        W = np.fft.ifft(Vh*(1j*k)**d).real; r.append((abs(W).max()/(B*(2*M*L)**d), abs(W[far]).max()/(B*(2*M*L)**d*2.**(d-2*M))))
    print('    eps=%.2f L=%d M=%d: sup V=%.1f <= %.1f; quotients to the bounds for d=0..3:' % (eps, L, M, V.max(), B), ' '.join('%.1e/%.1e' % q for q in r))

print('(4) measure of {|t|<=2T, dist(lam t, 2 pi Z)<=2 eps} against 8 T eps')
for T, eps, lam in ((3, .04, 1.), (3, .04, 7.3), (10, .01, 1.), (10, .01, 1234.5)):
    kk = np.arange(-int(3*T*lam/2/np.pi)-2, int(3*T*lam/2/np.pi)+3); lo = np.maximum((2*np.pi*kk-2*eps)/lam, -2*T); hi = np.minimum((2*np.pi*kk+2*eps)/lam, 2*T)
    print('    T=%d eps=%.2f lam=%.1f: %.4f <= %.4f' % (T, eps, lam, np.maximum(hi-lo, 0).sum(), 8*T*eps))

print('(5) two generations of the construction on |t|<T=10 (the tail pieces vanish there); frequencies chosen at random in a long range')
T, eps, M, lam = 10., .05, 6, 97.31
L = int(np.ceil(2*np.pi/eps)); mu0 = 2*np.pi; m0 = mean(L, M)
V0 = lambda x: D(x, L)**(2*M)/m0
wrap = lambda x: (x+np.pi) % (2*np.pi)-np.pi
n = 2**14; x = wrap(2*np.pi*np.arange(n)/n); H = V0(x)*(1-zeta(x/eps)); Hh = np.fft.fft(H)/n; k = np.rint(np.fft.fftfreq(n, 1/n)).astype(int)
t = rng.uniform(-T, T, 20000); ps = psi(t); F = np.exp(1j*mu0*t)*ps*V0(lam*t); inS = abs(wrap(lam*t)) <= 2*eps
print('    root: eps=%.2f M=%d degree=%d; share of S=%.4f; sup|F_1|=%.1f, sup off S=%.2e' % (eps, M, (L-1)*M, inS.mean(), abs(F).max(), abs(F[~inS]).max()))
order = np.argsort(-abs(Hh)); order = order[abs(Hh[order]) > 1e-15]; print('    children with |H_n|>1e-15: %d, largest |H_n|=%.1e, sum=%.1e' % (len(order), abs(Hh).max(), abs(Hh).sum()))
e2, M2 = 2e-5, 12; L2 = int(np.ceil(2*np.pi/e2)); m2 = 1/(L2*np.sqrt(M2))*np.sqrt(6/(2*np.pi)/2)     # Gaussian approximation of the mean, corrected below
xx = np.linspace(-6*np.pi/L2, 6*np.pi/L2, 200001); m2 = (D(xx, L2)**(2*M2)).sum()*(xx[1]-xx[0])/(2*np.pi)
for count, i in enumerate(order, 1):
    l2 = rng.uniform(1e7, 1e8); y = wrap(l2*t); F += Hh[i]*np.exp(1j*(mu0+k[i]*lam)*t)*ps*(D(y, L2)**(2*M2)/m2-1); inS |= abs(y) <= 2*e2
    if count in (1, 100, 500, len(order)):
        print('    after %4d children: share of S=%.4f; sup|F|=%.1f, sup off S=%.2e, L1 mean=%.4f' % (count, inS.mean(), abs(F).max(), abs(F[~inS]).max(), abs(F).mean()))

print('(6) estimate (3.1), part with H, 60 digits: 625 * sum |H_n| (1+|n|)^4 for eps=0.5, L=13')
from mpmath import mp, mpf, mpc, sin as msin, exp as mexp, pi as mpi
mp.dps = 60
def fft(a):
    n = len(a)
    if n == 1: return a
    e, o = fft(a[::2]), fft(a[1::2]); w = mexp(-2j*mpi/n); z = mpc(1); lo, hi = [], []
    for x, y in zip(e, o): lo.append(x+z*y); hi.append(x-z*y); z *= w
    return lo+hi
mf = lambda x: mexp(-1/x) if x > 0 else mpf(0)
mz = lambda x: mf(2-abs(x))/(mf(2-abs(x))+mf(abs(x)-1))
def weighted(M, eps=mpf(1)/2, L=13, n=4096):
    xs = [2*mpi*i/n if i <= n//2 else 2*mpi*i/n-2*mpi for i in range(n)]
    V = [mpf(1) if x == 0 else (msin(L*x/2)/(L*msin(x/2)))**(2*M) for x in xs]; b = sum(V)/n
    Hh = fft([v/b*(1-mz(x/eps)) for v, x in zip(V, xs)]); return 625*sum(abs(h)/n*(1+min(i, n-i))**4 for i, h in enumerate(Hh) if min(i, n-i) < 3*n//8)
for M in (5, 10, 20, 30, 40): print('    M=%d: %s' % (M, mp.nstr(weighted(M), 3)))
