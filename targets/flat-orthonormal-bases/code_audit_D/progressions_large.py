# Curated by Paata Ivanisvili
# Hostile audit D of N187, Theorem U for arithmetic progressions xi_k = delta k on J = (-1,2), N up to 800 (double precision; the Gram matrix is well
# conditioned for delta > 2 pi/3), and for progressions with random holes.  Printed: mean over j of sup_J d |v_j(s)|^2, averaged over s = 0, 1/4, ..., 1,
# and the maximum over these s.  The statement claims a bound that does not depend on N or delta.
import numpy as np, time
t0 = time.time()
def run(name, xi):
    N = len(xi); xi = np.sort(xi)-np.mean(xi); d = xi[:, None]-xi[None, :]; G = 3*np.sinc(1.5*d/np.pi); e, U = np.linalg.eigh(G); R, S = (U/np.sqrt(e))@U.T, (U*np.sqrt(e))@U.T
    D = S@(xi[:, None]*R)+0j; f = lambda x: np.exp(1j*np.outer(x-0.5, xi))@R; ea, eb = f(np.array([-1.0]))[0], f(np.array([2.0]))[0]; Qa, Qb = np.outer(ea.conj(), ea), np.outer(eb.conj(), eb)
    h = 2*np.pi/(12*(abs(xi).max()+1)); g = np.concatenate([np.arange(-1+h/2, 2, h), -1+np.logspace(-5, -1, 80), 2-np.logspace(-5, -1, 80)]); dd = np.minimum(g+1, 2-g); E = f(g); out = []; far = []
    for s in np.linspace(0, 1, 5):
        A = D+(s+0.5j)*Qb+(s-0.5j)*Qa; assert abs(A-A.conj().T).max() < 1e-8*abs(A).max(); A = (A+A.conj().T)/2; lam, V = np.linalg.eigh(A); v2 = abs(E@V)**2
        out.append((dd[:, None]*v2).max(0).mean()); far.append(v2[(g >= 0) & (g <= 1)].max(0).mean())
    print('%-34s N=%3d cond(G)=%.0e: avg_s %.3f, max_s %.3f; of sup_I |v_j(s)|^2: avg_s %.3f' % (name, N, e[-1]/e[0], np.mean(out), max(out), np.mean(far)), flush=True)
for N in (50, 100, 200, 400, 800):
    for dl in (2.2, 3.0, 3.8, 5.0): run('step %.1f' % dl, dl*np.arange(N))
rng = np.random.default_rng(3)
for N in (100, 400): run('step 2.6, random half of 2N', 2.6*np.sort(rng.permutation(2*N)[:N])); run('step 3.4 with noise 0.3', 3.4*np.arange(N)+0.3*rng.normal(size=N))
print('time %.0f s' % (time.time()-t0))
