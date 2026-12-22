# Curated by Paata Ivanisvili
# Blind reconstruction A, test 3: simulation of the gradient basins of the Gaussian entire function.
# Checked: |B(a)| = pi; P{|z-a_z| > R} = E|B_z \ D(a_z,R)|/pi (Section 7(a)); E X_z = pi. Evidence only (R is small).
import numpy as np, sys, time
rng = np.random.default_rng(11); n = 230; W = 6.0; h = .12; t0 = time.time()
sq = np.sqrt(np.arange(1, n+1))
def grad(z, xi):          # conj(f'/f) - z ; and log|f| - |z|^2/2
    t = np.exp(-abs(z)**2/2).astype(complex); f = xi[0]*t; d = xi[1]*sq[0]*t
    for k in range(1, n): t = t*z/sq[k-1]; f += xi[k]*t; d += xi[k+1]*sq[k]*t
    return np.conj(d/f)-z, abs(f)
def newton(z, xi):
    for _ in range(6): g, _f = grad(z, xi); z = z-1/np.conj(g+z)
    return z
x = np.arange(-W, W+1e-9, h); G = (x[:, None]+1j*x[None]).ravel(); inner = 3.0
Rs = (1.25, 1.5, 1.75, 2.0); L = []; Rr = []; areas = []; Xc = []
for rep in range(int(sys.argv[1])):
    xi = (rng.normal(size=n+1)+1j*rng.normal(size=n+1))/np.sqrt(2)
    z = G.copy(); act = np.arange(len(z)); step = .05
    for it in range(1500):
        w = z[act]; g, u = grad(w, xi); s = np.minimum(step, .25*abs(g)/(1+abs(g)**2)+.004); v = -g/abs(g)
        g2, _ = grad(w+.5*s*v, xi); w2 = w-s*g2/abs(g2); z[act] = w2
        far = abs(w2) > 9.5; done = (abs(g) > 40) | far; act = act[~done]
        if len(act) == 0: break
    ok = abs(z) < 9.4; a = np.full(len(z), 1e9+0j); a[ok] = newton(z[ok], xi)
    lab = np.round(a.real, 4)+1j*np.round(a.imag, 4)
    ins = (abs(G.real) <= inner) & (abs(G.imag) <= inner); good = ins & (abs(a) < 1e3)
    L.append([np.mean(abs(G[good]-a[good]) > R) for R in Rs])
    for q in np.unique(lab[(abs(lab.real) < 2.5) & (abs(lab.imag) < 2.5)]):
        B = G[lab == q]; areas.append(len(B)*h*h)
        if abs(B.real).max() < W-.2 and abs(B.imag).max() < W-.2: Rr.append([np.sum(abs(B-q) > R)*h*h/np.pi for R in Rs])
        m = np.floor(B.real)+1j*np.floor(B.imag); c, k = np.unique(m, return_counts=True); Xc.append((rng.random(len(c)) < k*h*h).sum())
L = np.array(L); Rr = np.array(Rr); areas = np.array(areas)
print('realizations %d, basins %d; area/pi: mean %.4f, standard deviation %.3f (grid %.2f)' % (len(L), len(areas), areas.mean()/np.pi, areas.std()/np.pi, h))
print('mean of X over basins: %.3f (pi = 3.142); distribution P{X >= N}, N = 1..9:' % np.mean(Xc), ' '.join('%.3f' % np.mean(np.array(Xc) >= N) for N in range(1, 10)))
for i, R in enumerate(Rs): print('R = %.2f: P{|z-a_z| > R} = %.5f +- %.5f ; E|B minus D(a,R)|/pi = %.5f +- %.5f' % (R, L[:, i].mean(), L[:, i].std()/np.sqrt(len(L)), Rr[:, i].mean(), Rr[:, i].std()/np.sqrt(len(Rr))))
print('time %.0f s' % (time.time()-t0), file=sys.stderr)
