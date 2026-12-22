# Curated by Paata Ivanisvili
# Numerical check (evidence only) of the proof in AUDIT.md that the argument theta of k_l lies in (0,pi) for d <= 11, 3 < s < d-3-kappa, 0 <= kappa < 2.
# theta(a0;A,B;t) = int_0^A [Theta(a0+u)-Theta(a0+B+u)]du, Theta(a) = Im psi(a+it), a0 = (l-1+kappa/2)/2, A = (s+1)/2, B = (d+1-s-kappa)/2, t = xi/2.
import numpy as np
from scipy.special import loggamma
def L(a, t): return np.where(a > 0, loggamma(np.where(a > 0, a, 1)+1j*t).imag, loggamma(a+1+1j*t).imag-np.angle(a+1j*t))   # Im log Gamma(a+it), continuous in a > -1
def theta(a0, A, B, t): return L(a0+A, t)-L(a0, t)-L(a0+A+B, t)+L(a0+B, t)
t = np.geomspace(1e-5, 1e4, 3001); w1 = w2 = 9e9
for de in np.linspace(0, .5, 101):                                                     # l = 0, a0 = -1/2+delta, delta = kappa/4
    low = np.arctan(t/(4+de))+np.arctan(t/(5+de))+1.25*np.arctan(t/(3+de))-1.25*np.arctan(t/(1.5+de))
    w1 = min(w1, (np.pi-theta(-.5+de, 3.25, 3.25, t)-low).min()); w2 = min(w2, (low/np.minimum(t, 1/t)).min())
print(f"l=0: min of (pi-theta) minus its lower bound: {w1:.2e} (>= 0 up to rounding); lower bound >= {w2:.4f} min(t,1/t)")
f = lambda a: sum(np.arctan2(4*t, (a+j)*(a+j+4)+t*t) for j in range(4)); v = [f(a) for a in np.linspace(0, 12, 241)]
print("l>=1: theta(a0;4,4) decreases in a0:", all((v[i+1] <= v[i]).all() for i in range(len(v)-1)), f"; maximum over t at a0=0: {v[0].max():.4f} < pi")
rng = np.random.default_rng(0); n = bad = 0; top = 0
while n < 20000:
    d = rng.integers(7, 12); ka = rng.uniform(0, 2); s = rng.uniform(3, d-3)
    if s+ka >= d-3: continue
    n += 1; a0 = (rng.integers(0, 6)-1+ka/2)/2; tt = 10**rng.uniform(-3, 3); x, y = theta(a0, (s+1)/2, (d+1-s-ka)/2, tt), theta(a0, 3.25, 3.25, tt); bad += not (0 < x <= y+1e-9 and y < np.pi)
print(f"{n} random (d,s,kappa,l,t): violations of 0 < theta(A,B) <= theta(13/4,13/4) < pi: {bad}")
