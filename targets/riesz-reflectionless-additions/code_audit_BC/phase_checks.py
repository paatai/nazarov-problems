# Curated by Paata Ivanisvili
# Numerical checks of the phase P(a;sigma,tau) = theta(a+sigma)+theta(a+tau)-theta(a)-theta(a+sigma+tau),
# theta(b) = arg Gamma(b+i eta); Theorem A, Lemma 1, condition (*), Lemma 2, range d <= 37.
import numpy as np
from scipy.special import loggamma

def theta(b, eta):
    b = np.asarray(b, float)
    # limit b -> 0+: arg Gamma(i eta) = arg Gamma(1+i eta) - pi/2
    return np.imag(loggamma(b + 1 + 1j*eta)) - np.arctan2(eta, b)

def P(a, sg, ta, eta):
    return theta(a+sg, eta)+theta(a+ta, eta)-theta(a, eta)-theta(a+sg+ta, eta)

eta = np.concatenate([np.logspace(-4, 0, 40), np.linspace(1, 12, 300), np.logspace(np.log10(12), 5, 60)])

if __name__ == "__main__":
    # 1. Lemma 1: max over s, l, eta for each d
    for d in range(3, 24):
        best = (-1,)
        mn = 10
        for s in np.linspace(1.0005, d-1.0005, 41):
            sg, ta = (d+1-s)/2, (s-1)/2
            for l in range(0, 5):
                p = P(l/2, sg, ta, eta)
                mn = min(mn, p.min())
                i = p.argmax()
                if p[i] > best[0]:
                    best = (p[i], s, l, eta[i]**2)
        print(f"d={d:2d}  max P/pi = {best[0]/np.pi:.6f} at s={best[1]:.3f}, l={best[2]}, eta^2={best[3]:.3f};  min P = {mn:.2e}")
    p = P(0.0, 5.0, 5.0, np.sqrt(8.0)); print("d=20,s=11,eta^2=8: P_0/pi =", p/np.pi)
    # 2. bound P(0;19/4,5)
    q = P(0.0, 4.75, 5.0, eta); print("max P(0;19/4,5) =", q.max())
