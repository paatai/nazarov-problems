# Curated by Paata Ivanisvili
# Independent check of the two constructions on finite trees (hostile audit A).
# The operator X is built entrywise from its definition; the commutator and the averages of
# U^n X U^{-n} are then computed from the MATRIX of X (geometric sums by explicit summation or by
# repeated doubling), never from the closed Fejer formula, which is compared afterwards.
import numpy as np, sys
from one_scale import Hinv
L = np.longdouble


def tree(Ms):
    dig = np.array(np.meshgrid(*[np.arange(m) for m in Ms], indexing='ij')).reshape(len(Ms), -1)
    return dig                                             # dig[i, w] = digit i of the point w


def build(Ms, lam, kind):
    lam = [L(x) for x in lam]
    dig = tree(Ms); n = dig.shape[1]
    m = [L(1)]
    for M in Ms:
        m.append(m[-1]/M)
    kap = [lam[i]/m[i] for i in range(len(Ms))]            # kappa_i = lambda_i / m_{i-1}
    t = np.zeros((n, n), dtype=L)                           # t(w',w) = x(w)-x(w')
    x = np.zeros(n, dtype=L)
    for i, M in enumerate(Ms):
        if kind == 1:
            s = Hinv((np.arange(1, M+1)-.5)/M).astype(L)
        else:
            s = ((np.arange(1, M+1)-L(M+1)/2)/M).astype(L)
        sv = s[dig[i]]
        t += lam[i]*(sv[None, :]-sv[:, None]); x += lam[i]*sv
    if kind == 1:
        a = np.zeros(n, L); b = np.zeros(n, L); c = np.zeros(n, L)
        for i, M in enumerate(Ms):
            s = Hinv((np.arange(1, M+1)-.5)/M).astype(L)
            y = (s*(-1.0)**np.arange(1, M+1))[dig[i]]
            r = np.sqrt(kap[i])
            c += kap[i]*(-y**4/2-y**3+y**2/2+2*y) - r*b*(y*y+y)   # b is the partial sum b_i^-
            a += r*(y*y+y); b += r*(y*y-y)
        k = c[None, :]-c[:, None]+b[:, None]*(a[None, :]-a[:, None])
    else:
        F = np.zeros(n, np.clongdouble); G = F.copy(); p = F.copy()
        for i, M in enumerate(Ms):
            th, vt = L(M)**-L(.5), L(M)**-L(.25)
            f = np.exp(1j*th*(dig[i]+1)); g = np.exp(1j*vt*(dig[i]+1)); r = np.sqrt(kap[i])
            p -= r*(f*F.conj()-g*G.conj()); F += r*f; G += r*g
        k = F[None, :]*F.conj()[:, None]-G[None, :]*G.conj()[:, None]+p[None, :]+p.conj()[:, None]
    z = np.exp(1j*x)
    tt = t.copy(); np.fill_diagonal(tt, 1)
    # z(w)-z(w') = z(w') (e^{it}-1) = z(w') e^{it/2} 2i sin(t/2)
    X = k/(z[:, None]*np.exp(.5j*tt)*2j*np.sin(tt/2))
    np.fill_diagonal(X, 0)
    return dict(X=X/n, k=k, t=t, z=z, n=n, kap=kap, m=m, dig=dig)


def geo(t, N):
    """S = sum_{j=0}^{N-1} e^{i j t}, by binary doubling (no closed formula)."""
    w = np.exp(1j*t); S = np.zeros_like(w); P = np.ones_like(w)    # P = w^{count}
    for bit in bin(N)[2:]:
        S = S+P*S; P = P*P                                         # double
        if bit == '1':
            S = S+P; P = P*w                                       # append one term
    return S


def averages(o, N):
    """A_N^+ (n=0..N-1, U^{-n} X U^n) and A_N^- (n=1..N, U^n X U^{-n}) as matrices."""
    S = geo(o['t'], N)
    Ap = o['X']*S/N                       # (U^{-n}XU^n)(w',w) = X (z(w)/z(w'))^n = X e^{int}
    Am = o['X']*(np.conj(S)-1+np.exp(-1j*N*o['t']))/N
    return Ap, Am


def pair(A, f, g):                        # (A f, g) in L^2(P); f, g functions on the tree
    n = len(f)
    return complex((np.conj(g)*(A@f)).sum()/n)


def fejer(o, N):
    t = o['t'].copy(); np.fill_diagonal(t, 1)
    F = (np.sin(N*t/2)/np.sin(t/2))**2/N
    np.fill_diagonal(F, N)
    return F


def norm(X, it=400):                       # power iteration: a lower bound, relative error about 1e-3 here
    X = X.astype(complex); v = np.random.default_rng(1).normal(size=X.shape[1])+0j
    for _ in range(it):
        v = X.conj().T@(X@v); nv = np.linalg.norm(v); v /= nv
    return nv**.5


def report(Ms, lam, kind, Ns, extra=True):
    o = build(Ms, lam, kind); n = o['n']; z = o['z']; one = np.ones(n, complex)
    X = o['X'].astype(complex)
    print('\nkind', kind, 'M', Ms, 'lambda', [float(x) for x in lam], 'kappa', [float(x) for x in o['kap']])
    print('  |X| =', norm(X), ' |X| truncated:', [float(norm(np.where(first_diff(o['dig']) <= j, X, 0))) for j in range(len(Ms))])
    # commutator from the matrix of X in extended precision
    K = o['X']*z[None, :]-z[:, None]*o['X']
    sv = np.linalg.svd(K.astype(complex), compute_uv=False)
    print('  singular values of XU-UX:', sv[:6], ' error against the kernel k:', float(abs(K-o['k']/n).max()*n))
    print('  max |k on the diagonal| =', float(abs(np.diag(o['k'])).max()))
    for N in Ns:
        Ap, Am = averages(o, N)
        D = Ap-Am                                              # D_N
        DF = np.conj(z)[None, :]*fejer(o, N)*o['k']/n          # formula of the report
        # C_N of the conjecture: (1/N) sum_{n=1}^N (U^nXU^-n - U^-n X U^n)
        CN = Am-(Ap+(o['X']*np.exp(1j*N*o['t'])-o['X'])/N)
        print('  N=%d: (A+z,1)=%s (A-z,1)=%s (C_N z,1)=%s  E_N=%.5f  |D_N-formula|=%.1e' % (
            N, np.round(pair(Ap, z, one), 4), np.round(pair(Am, z, one), 4), np.round(pair(CN, z, one), 4),
            float((fejer(o, N)*o['k']).sum().real/n**2), float(abs(D-DF).max()*n)))
    return o


def first_diff(dig):
    n = dig.shape[1]; fd = np.full((n, n), dig.shape[0])
    for i in range(dig.shape[0]-1, -1, -1):
        fd = np.where(dig[i][None, :] != dig[i][:, None], i, fd)
    return fd


def lam_ok(Ms, lam, kind=1):
    """check (4.1)-(4.4) (kind 1) or (4.2),(6.3) (kind 2) for the truncated sequences"""
    k = len(Ms); m = [1.]
    for M in Ms:
        m.append(m[-1]/M)
    kap = [lam[i]/m[i] for i in range(k)]
    ok = True
    for i in range(k):
        Lam = sum(lam[i+1:]); sig = sum(x**.5 for x in kap[i+1:]); e = 2.**-(i+1); M = Ms[i]
        if kind == 1:
            N = np.ceil(M**.5/lam[i])
            c = [4*Lam <= lam[i]/M, Lam <= e*m[i+1], sig <= .25, sig*M/lam[i] <= e, Lam*M**2/lam[i]**2 <= e,
                 N*sig <= e, N*N*Lam <= e, sum((Ms[j]/lam[j])**2 for j in range(i)) <= e*N]
        else:
            tau = lam[i]/M; Np = np.ceil(1/tau)
            c = [8*Lam <= tau, Lam <= e*m[i+1], sig <= .25, Np*Lam <= e, sig*M/lam[i] <= e, Lam*M**2/lam[i]**2 <= e,
                 all(Np*lam[j]/Ms[j] <= Ms[j]**-.5/2 for j in range(i+1, k))]
        ok &= all(c)
    return ok


if __name__ == '__main__':
    l1 = 1/16
    for Ms, l2 in (([40], []), ([40, 40], [1e-8]), ([12, 12, 12], [2e-7, 1e-20])):
        lam = [l1]+l2
        if len(Ms) == 3:
            lam = [l1, 2e-7, 2e-15]          # 3 levels: weaker separation at the last level (precision)
        print('parameters satisfy (4.1)-(4.4):', lam_ok(Ms, lam))
        Ns = [int(np.ceil(M**.5/x)) for M, x in zip(Ms, lam)]
        gaps = [int(20*(M/x)**1.0) for M, x in zip(Ms, lam)]
        report(Ms, lam, 1, sorted(Ns+gaps))
    for Ms, l2 in (([60], []), ([40, 40], [1e-8]), ([12, 12, 12], [2e-7, 2e-15])):
        lam = [l1]+l2
        print('parameters satisfy (4.2),(6.3):', lam_ok(Ms, lam, 2))
        N1 = [int(np.ceil(M**-.25*M/x)) for M, x in zip(Ms, lam)]
        N2 = [int(np.ceil(M/x)) for M, x in zip(Ms, lam)]
        report(Ms, lam, 2, sorted(N1+N2+[5*x for x in N2]))
