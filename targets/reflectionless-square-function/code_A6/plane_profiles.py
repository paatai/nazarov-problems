# Curated by Paata Ivanisvili
# NOTE_integrated_positivity.md, experiment (a): densities f>=0 on a 2-plane, invariant in one direction -> 1D profile f(x); T(f)=int (k*f)(w*f) f dx with k=sgn|x|^{1-s}, w=sgn|x|^{1-s-kappa(x)} (variable exponent)
import numpy as np
rng = np.random.default_rng(0)
def fields(f, h, m1, m2, x0):   # exact cell integrals of odd kernels sgn(x)|x|^-m/(..) on a uniform grid; piecewise linear f via cell-centred values
    n = len(f); r = (np.arange(1, n))*h; w = r**(-m1)/(1+(r/x0)**(m2-m1)); return w
def T(f, h, i, m1, m2, x0):
    n = len(f); r = np.arange(1, n)*h; k = r**(-i); w = r**(-m1)/(1+(r/x0)**(m2-m1))
    K = np.zeros((n, n)); 
    for a, v in ((K, k),):
        idx = np.subtract.outer(np.arange(n), np.arange(n)); a[idx > 0] = v[idx[idx > 0]-1]; a[idx < 0] = -v[-idx[idx < 0]-1]
    Wm = np.zeros((n, n)); Wm[idx > 0] = w[idx[idx > 0]-1]; Wm[idx < 0] = -w[-idx[idx < 0]-1]
    return K, Wm
def run(s, k1, k2, n=160, L=40., x0=1., trials=6, steps=3000):
    h = L/n; i = s-1; K, W = T(np.ones(n), h, i, s+k1-1, s+k2-1, x0); best = 1e9
    # smoothing at scale ~2 cells: f = g*g*gauss
    x = np.arange(-6, 7); G = np.exp(-x**2/(2*2.0**2)); G /= G.sum()
    for t in range(trials):
        g = np.abs(rng.normal(size=n))**2*np.exp(-((np.arange(n)-n/2)/(n/5))**2)
        lr = 0.05
        for it in range(steps):
            u = np.convolve(g**2, G, 'same'); Ek, Ew = K@u*h, W@u*h; num = np.sum(Ek*Ew*u)*h; den = (np.sum(u**3)*h)
            gu = (Ek*Ew+K.T@(Ew*u)*h+W.T@(Ek*u)*h)*h; gd = 3*u*u*h; gr = (gu*den-num*gd)/den**2; gg = np.convolve(gr, G, 'same')*2*g
            g = g-lr*gg/np.sqrt(np.mean(gg**2)+1e-30)*np.sqrt(np.mean(g**2)); 
            if it == steps//2: lr *= 0.2
        best = min(best, num/den)
    return best, u
if __name__ == '__main__':
    for s, k1, k2 in ((1.4, 1.1, 1.1), (1.4, 1.1, 1.55), (1.49, 1.0, 1.5), (1.49, 0.3, 1.5)):
        b, u = run(s, k1, k2); print('s=%.2f k1=%.2f k2=%.2f: min T/int f^3 = %.5f' % (s, k1, k2, b), flush=True)
