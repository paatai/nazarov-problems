# Numerics for the hostile audit A. Number of nodal components of random spherical harmonics of degree n
# (number of nodal domains minus 1, counted on a grid with 8 rows per half wave length unit pi/n) under three laws:
#   P   : all coefficients have variance 1;
#   P'  : variance C0/rho for the harmonics with |m| >= n cos(rho) (Section 6 of the audited file);
#   Q_s : variance 1+s for the harmonics with |m| >= n/2 (a test of the linear bound of Theorem 4).
# Usage: python3 sim_band.py n samples "rho,rho,..." "C0,C0,..." "s,s,..."
import sys, numpy as np
from scipy.special import gammaln
from scipy.ndimage import label
rng = np.random.default_rng(17)
def radial(n, x):
    out = np.zeros((n+1, len(x))); s = np.sqrt(1-x*x)
    for k in range(n+1):
        logp = 0.5*gammaln(2*k+1)-k*np.log(2)-gammaln(k+1)
        pkk = np.exp(logp+k*np.log(np.maximum(s, 1e-300)))
        if k == n: out[k] = pkk; continue
        p0 = pkk; p1 = x*np.sqrt(2*k+1)*pkk
        for l in range(k+2, n+1):
            p2 = ((2*l-1)*x*p1-np.sqrt((l-1)**2-k*k)*p0)/np.sqrt(l*l-k*k); p0, p1 = p1, p2
        out[k] = p1
    return out
def setup(n, q=8):
    nt = q*n//2*2; th = (np.arange(nt)+.5)*np.pi/nt
    return radial(n, np.cos(th)), nt
def count(n, La, nt, sd):
    nph = 2*nt; a = rng.normal(size=n+1)*sd; b = rng.normal(size=n+1)*sd
    co = np.zeros((nt, nph//2+1), complex); co[:, 0] = a[0]*La[0]*nph
    co[:, 1:n+1] = np.sqrt(2)*(a[1:]-1j*b[1:])/2*nph*La[1:].T
    f = np.fft.irfft(co, nph, axis=1); tot = 0
    for sg in (1, -1):
        lab, m = label(sg*f > 0); par = np.arange(m+1)
        def find(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        for i in range(nt):
            p, r = lab[i, 0], lab[i, -1]
            if p and r: par[find(p)] = find(r)
        tot += sum(1 for i in range(1, m+1) if find(i) == i)
    return tot-1
if __name__ == '__main__':
    fl = lambda i: [float(t) for t in sys.argv[i].split(',') if t] if len(sys.argv) > i else []
    n = int(sys.argv[1]); S = int(sys.argv[2]); La, nt = setup(n); k = np.arange(n+1)
    base = np.array([count(n, La, nt, np.ones(n+1)) for _ in range(S)])
    print(f'n={n}: E_P N/n^2 = {base.mean()/n**2:.4f} +- {base.std()/np.sqrt(S)/n**2:.4f}', flush=True)
    for rho in fl(3):
        for C0 in fl(4):
            mm = C0/rho; B = k >= n*np.cos(rho); sd = np.where(B, np.sqrt(mm), 1.)
            H = (2*B.sum())*.5*(mm-1-np.log(mm))
            x = np.array([count(n, La, nt, sd) for _ in range(S)])
            drop = 1-x.mean()/base.mean()
            print(f'  rho={rho} C0={C0}: relative drop of the mean {drop:.3f} (sin rho = {np.sin(rho):.3f}), entropy/(rho n) = {H/(rho*n):.2f}', flush=True)
    for s in fl(5):
        B = k >= n/2; sd = np.where(B, np.sqrt(1+s), 1.); H = (2*B.sum())*.5*(s-np.log(1+s)); eta = H/(2*n+1)
        x = np.array([count(n, La, nt, sd) for _ in range(S)])
        print(f'  factor 1+{s} on |m|>=n/2: eta = {eta:.4f}, (E_Q N-E_P N)/n^2 = {(x.mean()-base.mean())/n**2:.5f} +- {np.hypot(x.std(), base.std())/np.sqrt(S)/n**2:.5f}, ratio/eta = {(x.mean()-base.mean())/n**2/eta:.4f}', flush=True)
