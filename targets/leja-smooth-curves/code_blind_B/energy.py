"""Curated by Paata Ivanisvili
Evidence for Lemmas 2, 3, 4, 8(b), 9, 10, 12 of blind_reconstruction_B.md (nothing here is used in the proofs).

For Leja sequences on several sets, with f_m = phi_r * sigma_m on a grid in the good parameters:
  K = s + k (Lemma 2); s is applied exactly in the Fourier basis, the smooth kernel k by the trapezoidal rule on two shifted grids.
  E_m = -<K f_m, f_m>.
Printed: the size of int k(x,y) dmu(y) (Lemma 2(b)); min and max of E_m, m <= n; the largest [E_{m+1}-E_m+2M_m]/(1+log(1/r)) (Lemma 10);
the largest |e_m| and |e_m'| over r^2 lambda, e_m = K f_m - V_m (Lemma 9); sup|V_m'|/(lambda+1+L/r) (Lemma 8(b));
the largest |int psi d sigma_m|/(|psi|_{C^2} lambda) for trigonometric psi on single components (Lemma 4);
and the smallest eigenvalue of the form E on even trigonometric polynomials of mass 0, relative to the norm of H^{-1/2} (Lemma 3)."""
import numpy as np
from leja_smooth import SETS, Param


def leja(P, nmax):
    half = [np.pi if k == 'arc' else 2*np.pi for k in P.kind]
    G = [np.linspace(0, h, 6001 if h < 4 else 12000, endpoint=h < 4) for h in half]
    zz = np.concatenate([P.z(i, G[i]) for i in range(len(G))]); ii = np.concatenate([np.full(len(g), i) for i, g in enumerate(G)]); tt = np.concatenate(G)
    j = 0; pos = []; M = [0.]; U = np.zeros(len(zz)); nodes = []
    for n in range(nmax):
        pos.append((int(ii[j]), tt[j])); nodes.append(zz[j]); U = U+np.log(np.abs(zz-zz[j])+1e-300)-P.logc; j = int(np.argmax(U)); M.append(U[j])
    return pos, np.array(nodes), np.array(M)


def smooth_kernel(P, g):
    """k(x_a, y_b), x_a = 2 pi a/g, y_b = x_b + half a step, for all pairs of components"""
    N = len(P.f); x = 2*np.pi*np.arange(g)/g; y = x+np.pi/g; K = np.zeros((N*g, N*g))
    zx = [P.z(i, x) for i in range(N)]; zy = [P.z(i, y) for i in range(N)]
    for a in range(N):
        for b in range(N):
            B = np.log(np.abs(zx[a][:, None]-zy[b][None]))-P.logc
            if a == b:
                B -= np.log(np.abs(np.exp(1j*x)[:, None]-np.exp(1j*y)[None]))
                if P.kind[a] == 'arc':
                    B -= np.log(np.abs(np.exp(1j*x)[:, None]-np.exp(-1j*y)[None]))
            K[a*g:(a+1)*g, b*g:(b+1)*g] = B
    return K


if __name__ == '__main__':
    n = 200; g = 1024; h = 2*np.pi/g; k = np.fft.fftfreq(g, 1/g); half_shift = np.exp(1j*k*np.pi/g); half_shift[g//2] = 0
    for name in ('ellipse 2:1', 'non-convex curve', 'spiral arc', 'two hyperbola arcs', 'disc and parabolic arc'):
        P = Param(SETS[name]); N = len(P.f); pos, nodes, M = leja(P, n); lam = M.max(); KK = smooth_kernel(P, g)
        mu = np.concatenate([np.full(g, p/g) for p in P.p]); x = 2*np.pi*np.arange(g)/g; x0 = np.minimum(x, 2*np.pi-x)
        kap = np.concatenate([np.full(g, 2. if q == 'arc' else 1.) for q in P.kind])
        print(f'{name}: n={n}, lambda={lam:.3f}; max|int k dmu| = {np.abs(KK@mu).max():.1e}')
        # Lemma 3: matrix of the form on even trigonometric polynomials of degree <= 24
        kmax = 24; basis = []; norm = []
        for i in range(N):
            for q in range(kmax+1):
                for fn in ((np.cos,) if (P.kind[i] == 'arc' or q == 0) else (np.cos, np.sin)):
                    v = np.zeros((2, N*g)); v[0, i*g:(i+1)*g] = fn(q*x); v[1, i*g:(i+1)*g] = fn(q*(x+np.pi/g)); basis.append((v, i, q)); norm.append((1. if q == 0 else .5)/np.sqrt(1+q*q))
        V0 = np.array([b[0][0] for b in basis]); V1 = np.array([b[0][1] for b in basis]); F = -(V0@KK@V1.T)*h*h; F = (F+F.T)/2
        for l, (_, i, q) in enumerate(basis):
            if q:
                F[l, l] += (2 if P.kind[i] == 'arc' else 1)*2*np.pi**2*.5/q
        s = 1/np.sqrt(norm); A = F*s[:, None]*s[None]; mass = np.array([1. if q == 0 else 0. for _, i, q in basis])*s; mass /= np.linalg.norm(mass)
        Q = np.linalg.svd(mass[None])[2][1:]; print('    Lemma 3: smallest quotient E(f)/|f|^2_{H^-1/2} on even f of mass 0, degree <= %d: %.3f' % (kmax, np.linalg.eigvalsh(Q@A@Q.T).min()))
        for r in (.12, .06, .03, .015):
            ker = np.where(x0 < r, np.exp(-1/np.maximum(1-(x0/r)**2, 1e-12)), 0); kh = np.fft.fft(ker).real/ker.sum()     # Fourier coefficients of phi_r
            fh = np.zeros((N, g), complex); En = [0.]; es = 0.; ds = 0.; sl = 0.; L = 1+np.log(n)+np.log(1/r)
            for m, (i, th) in enumerate(pos, 1):
                fh[i] += (np.cos(k*th) if P.kind[i] == 'arc' else np.exp(-1j*k*th))*kh/(2*np.pi)
                gh = fh.copy(); gh[:, 0] -= m*np.array(P.p)/(2*np.pi)
                f0 = np.fft.ifft(gh, axis=1).real.ravel()*g; f1 = np.fft.ifft(gh*half_shift, axis=1).real.ravel()*g
                with np.errstate(divide='ignore', invalid='ignore'):
                    Sh = np.where(k == 0, 0, -np.pi/np.abs(k))*gh
                Sf = (np.fft.ifft(Sh, axis=1).real*g).ravel()*kap; Kf = Sf+KK@f1*h
                En.append(-(Kf*f0).sum()*h)
                if m in (5, 20, 60, n):
                    # e_m = k(phi_r*sigma_m) - phi_r*(k sigma_m): only the smooth kernel enters (the parts with s cancel exactly).
                    # k sigma_m is evaluated on a grid that avoids the nodes and is moved back by trigonometric interpolation.
                    dl = .37*h; e = np.zeros((N, g))
                    for q in range(N):
                        u = np.log(np.abs(P.z(q, x+dl)[:, None]-nodes[None, :m])).sum(1)-m*P.logc
                        for i2, t2 in pos[:m]:
                            if i2 == q:
                                u -= np.log(np.abs(np.exp(1j*(x+dl))-np.exp(1j*t2)))
                                if P.kind[q] == 'arc':
                                    u -= np.log(np.abs(np.exp(1j*(x+dl))-np.exp(-1j*t2)))
                        e[q] = (KK@f1*h)[q*g:(q+1)*g]-np.fft.ifft(np.fft.fft(u)*np.exp(-1j*k*dl)*kh).real
                    V = Kf.reshape(N, g)-e; dV = np.fft.ifft(1j*k*np.fft.fft(V, axis=1), axis=1).real
                    de = np.fft.ifft(1j*k*np.fft.fft(e, axis=1), axis=1).real
                    es = max(es, np.abs(e).max()); ds = max(ds, np.abs(de).max()); sl = max(sl, np.abs(dV).max())
            En = np.array(En); inc = En[1:]-En[:-1]+2*M[:n]
            print('    r=%.2f: E_m in [%.4f, %.3f], min over m>=1 %.3f; max(E_{m+1}-E_m+2M_m)/(1+log 1/r)=%.3f; |e_m|, |e_m\'| over r^2 lambda: %.3f, %.3f; sup|V_m\'|/(lambda+1+L/r)=%.3f'
                  % (r, En.min(), En.max(), En[1:].min(), inc.max()/(1+np.log(1/r)), es/(r*r*lam), ds/(r*r*lam), sl/(lam+1+L/r)))
        st = 0.
        for i in range(N):
            th = np.array([t if q == i else np.nan for q, t in pos])
            for q in range(1, 30):
                for fn in ((np.cos,) if P.kind[i] == 'arc' else (np.cos, np.sin)):
                    st = max(st, np.abs(np.cumsum(np.nan_to_num(fn(q*th), nan=0.))).max()/(q*q*lam))
            st = max(st, np.abs(np.cumsum(~np.isnan(th))-P.p[i]*np.arange(1, n+1)).max()/lam)
        print('    Lemma 4: largest quotient for trigonometric test functions %.3f' % st, flush=True)
