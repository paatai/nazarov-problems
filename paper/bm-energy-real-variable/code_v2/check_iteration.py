# Curated by Paata Ivanisvili
# Version 2 of the paper, Section 4: the iteration of Lemma 4.1 for odd functions on a periodic grid (evidence only).
# k = Omega/x; on x > 0: F <- max(F, P_eps*F - eps*eta/x), then eps = 2^j h, j = 9,...,0 (the solutions increase as eps decreases).
# Printed: J_eps(F) <= J_eps(k) at every level; b = int_X g/x and the bound (4.4); min of x(g-P_eps*g)/(eps*eta), which should be >= -1, see (4.5);
# min over eps = 2^j h of (u-P_eps*u)/(eps*(eta+b)) for u = x g, which should be >= -C, see Lemma 4.2 and Lemma 2.1.
import numpy as np
rng = np.random.default_rng(3)
L = 32.0; n = 2**12; h = 2*L/n; x = (np.arange(n)-n//2+0.5)*h
D = 2*np.pi*np.abs(np.fft.fftfreq(n, d=h)); pos = x > 0
Peps = lambda f, e: np.real(np.fft.ifft(np.exp(-e*D)*np.fft.fft(f)))
E = lambda f: 2*np.pi*np.sum(f*np.real(np.fft.ifft(D*np.fft.fft(f))))*h
J = lambda f, e, eta: .5*np.sum(f*(f-Peps(f, e)))*h/e+2*eta*np.sum((f/x)[pos])*h

def solve(k, eta, eps, it=6000, tol=1e-10):
    F = k.copy(); mono = True; tot = 0
    for j in range(9, -1, -1):
        e = eps*2**j
        for m in range(it):
            G = Peps(F, e)-e*eta/x; N = np.where(pos, np.maximum(F, G), np.minimum(F, G)); d = np.max(np.abs(N-F)); F = N; tot += 1
            if d < tol*2**j: break
        mono &= J(F, e, eta) <= J(k, e, eta)*(1+1e-9)
    return F, tot, mono

spike = lambda c, r, H, B: H*np.minimum(1, np.maximum(0, np.log(r/np.maximum(np.abs(np.abs(x)-c), 1e-12)))/B)
tent = lambda c, w: np.maximum(0, 1-np.abs(np.abs(x)-c)/w)
r = np.zeros(n)
for i in range(12):
    c = np.exp(rng.uniform(np.log(1.2), np.log(20))); r += rng.uniform(.2, 1)*c**.5*spike(c, c*.2, 1.0, rng.uniform(1, 5))
tests = {'tent': 3*tent(4, 1.0), 'steep tent': 2*tent(2, .05), 'log spike': 4*spike(6, 1.5, 1.0, 6), 'two spikes': 6*spike(8, 2, 1.0, 5)+1.5*spike(3, .5, 1.0, 4),
         'plateau': 1.0*((np.abs(x) > 5) & (np.abs(x) < 7)), 'random': r}
for name, Om in tests.items():
    k = Om/x; Ek = E(k); a = np.sum((k/x)[pos])*h
    for fac in (3.0, 1.0, 0.3):
        eta = fac*(2*a+np.sqrt(Ek))*.25; g, m, mono = solve(k, eta, h); b = np.sum((g/x)[pos])*h; u = x*g
        c1 = np.min((x*(g-Peps(g, h))/(h*eta))[pos]); c2 = min(np.min((u-Peps(u, h*2**j))/(h*2**j*(eta+b))) for j in range(0, 8))
        print(f"{name:11s} eta={eta:6.3f} steps={m:6d} J ok={mono} b={b:7.4f} <= {a+Ek/(8*np.pi*eta):7.4f}  min x(g-Pg)/(eps eta)={c1:6.3f}  min (u-Pu)/(eps(eta+b))={c2:6.2f}  g>=k: {np.all((g-k)[pos] >= -1e-12)}")
