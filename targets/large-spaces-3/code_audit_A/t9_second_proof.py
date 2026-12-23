"""The second proof (blind reconstruction): D(F) = sum (K alpha_j - |x_j|)_+^2, K = 4/c^2.  Checks of its Lemmas 1-3 and of the exponent in its Remark 3.3."""
import numpy as np, mpmath as mp
mp.mp.dps = 50; rng = np.random.default_rng(9); pos = lambda t: np.maximum(t, 0)
# Lemma 1: worst value of [mean of phi(x+-h)] - bound, relative to T^2+|h|^2
for cplx in (0, 1):
    n = 10**6; ph = lambda: np.exp(2j*np.pi*rng.random(n)) if cplx else rng.choice([-1., 1.], n)
    T = 1.0; x = 10**rng.uniform(-3, 1, n)*ph(); h = 10**rng.uniform(-3, 1.5, n)*ph(); f = lambda y: pos(T-np.abs(y))**2
    m = (f(x+h)+f(x-h))/2; a = m-f(x)-np.abs(h)**2; i = np.abs(x) <= T; b = (a+2*T*pos(np.abs(h)-np.abs(x)))[i]
    print('Lemma 1, E=%s: max of (left-right): (a) %.1e, (b) %.1e (must be <= 0)' % ('C' if cplx else 'R', a.max(), b.max()))
# Lemma 2 with an arbitrary answer f: |f|_2 <= 1, sum_B alpha|f| = c w^{1/2} exactly; the rest of f is aimed at the other indices; general K > 2/c^2, t = K c w^{1/2}
worst = np.inf
for _ in range(20000):
    c = rng.uniform(.02, 1); K = 4/c**2 if rng.random() < .5 else 2/c**2*(1+10**rng.uniform(-3, 1)); m = rng.integers(2, 30); al = 10**rng.uniform(-2, 0, m); k = rng.integers(1, m+1); B = np.arange(m) < k
    sg = np.exp(2j*np.pi*rng.random(m)); x = al*sg*np.where(B, rng.random(m)**rng.choice([.05, 1, 5]), rng.uniform(1, 1.3*K, m)); w = np.sum(al[B]**2)
    g = np.where(B, rng.random(m)**rng.choice([0, 1, 6]), 0)*al; g *= c*np.sqrt(w)/np.sum(al*g); 
    if np.linalg.norm(g) > 1: g = np.where(B, al, 0)*c/np.sqrt(w)
    r = np.where(B, 0, rng.random(m)**3*np.abs(x)); nr = np.linalg.norm(r); f = g*np.exp(2j*np.pi*rng.random(m))
    if nr > 0: f = f-r/nr*np.sqrt(1-np.linalg.norm(g)**2)*sg
    t = K*c*np.sqrt(w); D = lambda F: np.sum(pos(K*al-np.abs(F))**2); mu = K*(K*c*c-2); lhs = min(D(x+t*f), D(x-t*f)); worst = min(worst, (D(x)-lhs-mu*w)/(D(x)+t*t))
print('Lemma 2 (K=4/c^2 and every K>2/c^2): min of (decrease-mu w)/(D+t^2) = %.1e (must be >= 0 up to rounding)' % worst)
for c in (1, .5, .1): print('c=%.1f: exponents gamma: text %.2f, second proof 2 ln(4/c^2)/ln(3/2) = %.2f, limit 2+4 log2(1/c) = %.2f;  C(c) of the second proof %.1e' % (c, 2*np.log(2+16/c**2)/np.log(1.5), 2*np.log(4/c**2)/np.log(1.5), 2+4*np.log2(1/c), 16/3*np.exp(.5)*(9*np.log(16/3/c))**(np.log(4/c**2)/np.log(1.5))/c))
