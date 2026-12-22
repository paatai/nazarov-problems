# Curated by Paata Ivanisvili
# Hostile audit D of N187, Theorem U for one point of multiplicity N on J = (-1,1) (polynomials of degree < N), exact matrices in the Legendre basis, N up to 1024.
# The statement claims that avg_s N^{-1} sum_j sup_J d |v_j(s)|^2 is bounded; K(a,a)+K(b,b) = N^2 here.
import numpy as np, time
t0 = time.time()
for N in (8, 32, 128, 512, 1024):
    k = np.arange(N); r = np.sqrt(2*k+1); D = np.zeros((N, N), complex); D[np.triu_indices(N, 1)] = 1; D *= -1j*np.outer(r, r)*((k[None, :]-k[:, None]) % 2)
    eb = r/2**.5; ea = eb*(-1.0)**k; Qb, Qa = np.outer(eb, eb), np.outer(ea, ea)
    th = np.concatenate([np.linspace(0, np.pi, 24*N+1)[1:-1], np.logspace(-3, 0, 60)/N, np.pi-np.logspace(-3, 0, 60)/N]); x = np.cos(th); d = np.minimum(1-x, 1+x)
    P = np.zeros((N, len(x))); P[0] = 1; P[1] = x
    for n in range(1, N-1): P[n+1] = ((2*n+1)*x*P[n]-n*P[n-1])/(n+1)
    P *= eb[:, None]; out = []; far = []
    for s in np.linspace(0, 1, 5 if N > 300 else 21):
        A = D+(s+0.5j)*Qb+(s-0.5j)*Qa; assert abs(A-A.conj().T).max() < 1e-9*abs(A).max()
        lam, V = np.linalg.eigh(A); v2 = np.zeros((N, len(x)))
        W = (V.T@P); v2 = W.real**2+W.imag**2; out.append((v2*d).max(1).mean()); far.append((v2[:, abs(x) < 1/3]).max(1).mean())
    print('N=%4d: mean over j of sup_J d|v_j(s)|^2: avg_s %.3f, max_s %.3f;  of sup_{|x|<1/3} |v_j(s)|^2: avg_s %.3f' % (N, np.mean(out), max(out), np.mean(far)), flush=True)
print('time %.0f s' % (time.time()-t0))
