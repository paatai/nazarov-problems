# Sanity checks for blind_reconstruction_C.md (illustration only, the proof does not use them).
import numpy as np
from scipy.special import jv, jn_zeros, gammaln
from scipy.ndimage import label
rng = np.random.default_rng(11)
j = jn_zeros(0, 1)[0]; j21 = jn_zeros(2, 1)[0]
print('2j =', 2*j, ' 2 j_{2,1} =', 2*j21)

# 1. c(r) = -J0/J2 increasing between zeros of J2; loop with diameter rho
r = np.linspace(1e-3, 60, 600001)
D = jv(1, r)**2-jv(0, r)*jv(2, r)
print('min of r^2 (J1^2-J0 J2) on (0,60]:', (r*r*D).min(), '; increasing:', bool(np.all(np.diff(r*r*D) >= -1e-12)))
rr = np.linspace(0.05, j21-1e-6, 200001); c = -jv(0, rr)/jv(2, rr)
print('c increasing on (0,j21):', bool(np.all(np.diff(c) > 0)))
for rho in (4.9, 6.0, 8.0, 10.0):
    a = np.interp(rho/2, rr, c)
    th = np.linspace(0, 2*np.pi, 721); rad = np.interp(a*np.cos(2*th), c, rr)
    P = np.c_[rad*np.cos(th), rad*np.sin(th)]
    dist = np.hypot(*(P[:, None, :]-P[None, :, :]).transpose(2, 0, 1))
    print(f'rho={rho}: a={a:.4f}, diameter of the first loop {dist.max():.5f}, J0(rho/2)={jv(0, rho/2):.4f}')

# 2. radial functions Lambda_k on the sphere: Lambda_k = sqrt((n-k)!/(n+k)!) |P_n^k|, checks of the bounds
def radial(n, x):
    # normalized associated Legendre functions with 2*sum_{k>=1}+k=0 square sum = 1
    m = n; out = np.zeros((n+1, len(x)))
    s = np.sqrt(1-x*x)
    # start at k=n, downward recurrence in k in log-safe form by computing each k by upward recurrence in degree
    for k in range(n+1):
        logp = 0.5*(gammaln(2*k+1))-k*np.log(2)-gammaln(k+1)
        with np.errstate(divide='ignore'):
            pkk = np.exp(logp+k*np.log(np.maximum(s, 1e-300)))
        if k == n: out[k] = pkk; continue
        p0 = pkk; p1 = x*np.sqrt(2*k+1)*pkk
        for l in range(k+2, n+1):
            p2 = ((2*l-1)*x*p1-np.sqrt((l-1)**2-k*k)*p0)/np.sqrt(l*l-k*k); p0, p1 = p1, p2
        out[k] = p1
    return out
for n in (60, 200):
    kap = np.sqrt(n*(n+1)); rad = np.linspace(0.01, np.pi*kap/2, 3000); La = radial(n, np.cos(rad/kap))
    print('n', n, 'normalization', np.ptp(La[0]**2+2*(La[1:]**2).sum(0)).round(10), end=' ')
    for K in (1, 3, 8):
        ok = rad >= 4*K
        print(f'| K={K}: sup d*Lambda_k^2 = {(La[:K+1, ok]**2*rad[ok]).max():.3f}', end=' ')
    k = np.arange(1, n+1)[:, None]; tail = (La[1:] <= (2*rad/k)**(np.sqrt(3)/2*k)*1.0000001) | (rad > k/2)
    print('| tail bound holds:', bool(tail.all()))

# 3. variance of the number of nodal domains with diameter <= rho/n for random spherical harmonics
def sample_counts(n, rho, N, q=9):
    nt = q*n//2*2; th = (np.arange(nt)+.5)*np.pi/nt; nph = 2*nt
    La = radial(n, np.cos(th)); ph = np.arange(nph)*2*np.pi/nph
    xyz = np.stack([np.sin(th)[:, None]*np.cos(ph), np.sin(th)[:, None]*np.sin(ph), np.cos(th)[:, None]*np.ones(nph)], -1)
    res = []
    for _ in range(N):
        a = rng.normal(size=n+1); b = rng.normal(size=n+1)
        co = np.zeros((nt, nph//2+1), complex)
        co[:, 0] = a[0]*La[0]*nph
        co[:, 1:n+1] = (np.sqrt(2)*(a[1:]-1j*b[1:])/2*nph*La[1:].T)
        f = np.fft.irfft(co, nph, axis=1)
        tot = 0
        for sg in (1, -1):
            lab, m = label(sg*f > 0)
            par = np.arange(m+1)
            def find(i):
                while par[i] != i: par[i] = par[par[i]]; i = par[i]
                return i
            for i in range(nt):
                p, q_ = lab[i, 0], lab[i, -1]
                if p and q_: par[find(p)] = find(q_)
            root = np.array([find(i) for i in range(m+1)]); lab = root[lab]
            flat = lab.ravel(); order = np.argsort(flat, kind='stable'); fl = flat[order]
            st = np.r_[0, np.flatnonzero(np.diff(fl))+1, len(fl)]
            pts = xyz.reshape(-1, 3)[order]
            for s0, s1 in zip(st[:-1], st[1:]):
                if fl[s0] == 0 or (s1-s0) > 40*q*q: continue
                P = pts[s0:s1]
                G = np.clip(P@P.T, -1, 1).min()
                if np.arccos(G) <= rho/n: tot += 1
        res.append(tot)
    return np.array(res)
for n in (16, 24, 36):
    for rho in (7.0,):
        x = sample_counts(n, rho, 300)
        print(f'n={n} rho={rho}: mean/n^2 = {x.mean()/n**2:.4f}, Var/n^2 = {x.var(ddof=1)/n**2:.4f}')
