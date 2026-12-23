# Curated by Paata Ivanisvili
# Floating point check (evidence only) of Theorem 2 in constructor_A.md (N013): rank <= 4, one-sided example.
# f_i=exp(i theta_i w_i), g_i=exp(i vartheta_i w_i); kernel = f fbar' - g gbar' + p + pbar'.
import numpy as np
def b_exact(M, th, vt, phi):
    n = np.arange(1, M); w = (1-n/M)/n
    # sum over +-n of (1-|n|/M) e^{inx}/n = 2i sum w sin(nx)
    return 2j*(np.sin(np.outer(phi+th, n))@w-np.sin(np.outer(phi+vt, n))@w)
print("Lemma 4(c), M=4096, theta=M^-1/2, vartheta=M^-1/4, tau=1/M/50: averages of b over R tau in [0,Phi]")
M = 4096; th, vt, tau = M**-.5, M**-.25, 1/M/50
for Phi in (th/2, vt, 1.0, 3.0, 7.0):
    N = int(np.ceil(Phi/tau)); R = np.arange(N); sub = R[::max(1, N//6000)]
    print("  Phi=%.4f  future mean |b| = %.3f   past mean b = %s" % (Phi, np.abs(b_exact(M, th, vt, sub*tau)).mean(), np.round(b_exact(M, th, vt, -sub*tau).mean(), 3)))
def build(Ms, th, vt, eps=1e-2):
    L = len(Ms); m = np.cumprod([1.0]+[1.0/M for M in Ms]); lam = [0.1]
    for i in range(1, L): lam.append((eps*lam[-1]/Ms[i-1])**2*m[i])
    kap = np.array([lam[i]/m[i] for i in range(L)]); sq = np.sqrt(kap)
    dig = np.array(np.meshgrid(*[np.arange(1, M+1) for M in Ms], indexing='ij')).reshape(L, -1); n = dig.shape[1]
    f = [np.exp(1j*th[i]*dig[i]) for i in range(L)]; g = [np.exp(1j*vt[i]*dig[i]) for i in range(L)]
    d = lambda v: v[None, :]-v[:, None]; t = sum(lam[i]*d(dig[i])/Ms[i] for i in range(L)); k = np.zeros((n, n), complex)
    first = np.full((n, n), L)
    for i in range(L-1, -1, -1): first[dig[i][None, :] != dig[i][:, None]] = i
    F, G = sum(sq[i]*f[i] for i in range(L)), sum(sq[i]*g[i] for i in range(L)); p = np.zeros(n, complex); Fl = np.zeros(n, complex); Gl = np.zeros(n, complex)
    for i in range(L): p -= sq[i]*(f[i]*Fl.conj()-g[i]*Gl.conj()); Fl = Fl+sq[i]*f[i]; Gl = Gl+sq[i]*g[i]
    k = F[None, :]*F.conj()[:, None]-G[None, :]*G.conj()[:, None]+p[None, :]+p.conj()[:, None]
    ideal = sum(np.where(first == i, kap[i]*(f[i][None, :]*f[i].conj()[:, None]-g[i][None, :]*g[i].conj()[:, None]), 0) for i in range(L))
    z = np.exp(1j*sum(lam[i]*(dig[i]-(Ms[i]+1)/2)/Ms[i] for i in range(L))); np.fill_diagonal(t, 1)
    X = k/(z[:, None]*np.expm1(1j*t))/n; np.fill_diagonal(X, 0); np.fill_diagonal(t, 0)
    return lam, t, k, X, z, [np.abs(k-ideal)[first == i].max()/kap[i] for i in range(L)]
Ms = [60, 40]; th = [.12, .15]; vt = [.6, .7]
lam, t, k, X, z, err = build(Ms, th, vt); n = len(z); sv = np.linalg.svd(k/n, compute_uv=False)
print("two levels", Ms, "||X||=%.4f" % np.linalg.norm(X, 2), " singular values of K:", " ".join("%.1e" % v for v in sv[:6]), " relative kernel error per level:", ["%.1e" % e for e in err])
Xz = X*z[None, :]*z.conj()[None, :]*z[None, :]
def avg(N, sign):   # mean over n of w^{sign n}, w=e^{it}
    with np.errstate(all='ignore'):
        a = np.where(t == 0, 1.0, np.expm1(1j*sign*N*t)/(N*np.expm1(1j*sign*t)))
    if sign < 0: a = a*np.exp(-1j*t)
    return (a*X*z[None, :]).sum()/n
for i in range(2):
    for name, N in (("theta/2", th[i]/2), ("vartheta", vt[i]), ("1", 1.0), ("2 pi", 2*np.pi)):
        N = N*Ms[i]/lam[i]; print("   level %d, N tau = %-8s future %s   past %s" % (i+1, name, np.round(avg(N, 1), 3), np.round(avg(N, -1), 3)))
