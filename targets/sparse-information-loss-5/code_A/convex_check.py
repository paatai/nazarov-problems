# Curated by Paata Ivanisvili
# Is J[f] = mean Re(f^m + i(y - d_1 U_f))^{1/m} (torus T^n) convex in f >= 0?  And is D^2J[f](d_j f, d_j f) >= 0?
# U_f = pi^{-1/2} int_0^infty (u(x,s)^m - mean) s^{-1/2} ds (only d_1 U_f matters), u = heat extension.
import numpy as np, sys

class Mod:
    def __init__(S, n, G, m):
        S.n, S.G, S.m = n, G, m
        k1 = np.fft.fftfreq(G, 1.0/G); S.K = np.meshgrid(*([k1]*n), indexing='ij')
        S.k2 = sum(k*k for k in S.K)
        x, w = np.polynomial.legendre.leggauss(60)
        lo, hi = np.log(1e-5), np.log(16.0)
        tau = 0.5*(hi-lo)*x+0.5*(hi+lo); wt = 0.5*(hi-lo)*w
        S.s = np.exp(tau); S.om = wt*np.sqrt(S.s)/np.sqrt(np.pi); S.om0 = 2*np.sqrt(1e-5)/np.sqrt(np.pi)
        S.heat = np.exp(-S.k2[None]*S.s.reshape((-1,)+(1,)*n)); S.ax = tuple(range(-n, 0))
    def F(S, x): return np.fft.fftn(x, axes=S.ax)
    def I(S, x): return np.real(np.fft.ifftn(x, axes=S.ax))
    def J2(S, f, g, y):
        """J, DJ(g), D^2J(g,g) by exact differentiation"""
        m = S.m; q = 1.0/m
        u = S.I(S.F(f)[None]*S.heat); h = S.I(S.F(g)[None]*S.heat)
        T = lambda a, a0: -S.I(1j*S.K[0]*S.F(np.tensordot(S.om, a, axes=(0, 0))+S.om0*a0))
        F0 = f**m+1j*(y+T(u**m, f**m))
        F1 = m*f**(m-1)*g+1j*T(m*u**(m-1)*h, m*f**(m-1)*g)
        F2 = m*(m-1)*(f**(m-2)*g*g+1j*T(u**(m-2)*h*h, f**(m-2)*g*g))
        # Re(P+iV)^q with P>0 : principal branch
        G0 = F0**q; G1 = q*F0**(q-1); G2 = q*(q-1)*F0**(q-2)
        return G0.real.mean(), (G1*F1).real.mean(), (G1*F2+G2*F1**2).real.mean()

def randf(S, rng, amp, dec, kmax):
    c = S.F(rng.normal(size=(S.G,)*S.n))*(S.k2 > 0)*(S.k2 <= kmax**2)/(1+S.k2)**dec
    a = S.I(c); return a*amp/a.std()

if __name__ == '__main__':
    n, G, m, trials = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    kmax = G//8
    S = Mod(n, G, m); rng = np.random.default_rng(0)
    worst = [9, 9]
    for it in range(trials):
        amp = rng.choice([0.5, 1.0, 1.5, 2.0]); f = np.exp(randf(S, rng, amp, rng.choice([0, 0.5, 1]), kmax)); f /= f.mean()
        y = rng.choice([0, 0.3, 1, 3, 10])*1.0
        size = 0
        # translation directions
        for j in range(n):
            g = S.I(1j*S.K[j]*S.F(f)); J, d1, d2 = S.J2(f, g, y); r = d2/np.mean(g*g/f)
            if r < worst[0]: worst[0] = r; print('it %d transl. j=%d y=%.1f amp=%.1f: D2J/int(g^2/f) = %.4f' % (it, j, y, amp, r), flush=True)
        for l in range(4):
            g = randf(S, rng, 1.0, rng.choice([0, 0.5, 1]), kmax)*(f if l % 2 else 1)
            J, d1, d2 = S.J2(f, g, y); r = d2/np.mean(g*g/f)
            if r < worst[1]: worst[1] = r; print('it %d general y=%.1f amp=%.1f: D2J/int(g^2/f) = %.4f' % (it, y, amp, r), flush=True)
    print('n=%d m=%d worst: translations %.4f, general %.4f' % (n, m, worst[0], worst[1]))
