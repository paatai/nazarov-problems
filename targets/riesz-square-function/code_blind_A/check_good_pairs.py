"""Numerical companion of the hand proof of Theorem 1.

theta_l(t) = phi(a0+A)-phi(a0)+phi(a0+B)-phi(a0+A+B),  a0=(l-1)/2, A=(s+1)/2, B=(d-s+1)/2, tau=2t,
phi(a,t)=arg Gamma(a+it) (continuous branch, phi(a,0)=0 for a>0; phi(a)=phi(a+1)-arg(a+it) for a<=0).
(1) sin(theta_l) has the sign of Im k_l and theta_l in (0,pi) for every pair of the theorem (grid test);
(2) every inequality used in the hand proof for A=B=13/4 (d=11, s=11/2);
(3) the failure for (d,s)=(12,6) and the exact value of Delta'(0);
(4) for d>=12 the interval of good s predicted by Delta'(0)>=0 versus the grid test.
"""
import numpy as np
from scipy.special import loggamma, digamma
from scipy.optimize import brentq

T = np.concatenate([np.geomspace(1e-4, 1e-1, 120), np.linspace(0.1, 12, 700)[1:], np.geomspace(12, 1e4, 200)[1:]])

def phi(a, t):
    if a > 0:
        return loggamma(a + 1j * t).imag
    return phi(a + 1, t) - np.angle(a + 1j * t)

def theta(l, s, d, t=T):
    a0, A, B = (l - 1) / 2, (s + 1) / 2, (d - s + 1) / 2
    return phi(a0 + A, t) - phi(a0, t) + phi(a0 + B, t) - phi(a0 + A + B, t)

def k(l, tau, s, d):
    i = 1j * tau
    return np.exp(loggamma((l + s + i) / 2) + loggamma((l - 1 - i) / 2) - loggamma((l + d - s - i) / 2) - loggamma((l + d + 1 + i) / 2))

def good(s, d, L=40):
    m = np.inf
    for l in range(L):
        th = theta(l, s, d)
        m = min(m, th.min() * 1e9 if th.min() <= 0 else np.inf, (np.pi - th).min())
        if m <= 0:
            return False, l
    return True, None

D0 = lambda s, d: digamma(1.5) + digamma((d + 1) / 2) - digamma(s / 2) - digamma((d - s) / 2)

def main():
    # (0) consistency theta <-> k
    err = 0
    for (l, s, d) in [(0, 1.5, 3), (1, 2., 4), (2, 2.5, 5), (0, 5.5, 11), (5, 6., 12)]:
        kk = k(l, 2 * T[:900], s, d)
        err = max(err, np.abs(np.exp(1j * theta(l, s, d, T[:900])) - kk / np.abs(kk)).max())
    print("consistency exp(i theta)=k/|k|: max err", err)

    # (1)
    rng = np.random.default_rng(1)
    bad = []
    for d in range(2, 12):
        for s in np.concatenate([np.linspace(1.001, d - .001, 41), [d / 2]] if d > 2 else [np.linspace(1.001, 1.999, 41)]):
            ok, l = good(s, d, 25)
            if not ok: bad.append((d, s, l))
    for d in list(range(12, 41)) + [100, 1000]:
        for s in [1.01, 1.5, 2, 2.5, 2.9, 3, d - 3, d - 2.9, d - 2, d - 1.5, d - 1, d - .5, d - .01]:
            ok, l = good(s, d, 25)
            if not ok: bad.append((d, s, l))
    print("pairs of Theorem 1 that fail on the grid:", bad)

    # (2) hand proof, A=B=13/4
    at = np.arctan
    def tele(a0, t):                 # theta(a0;4,4;t) = sum_j [arg(a0+j+it)-arg(a0+j+4+it)]
        return sum(np.angle(a0 + j + 1j * t) - np.angle(a0 + j + 4 + 1j * t) for j in range(4))
    for l in range(0, 9):
        a0 = (l - 1) / 2
        th = theta(l, 5.5, 11)
        print(f"l={l}: max theta_l(d=11,s=5.5) = {th.max():.6f}", f"  <= max telescoped bound {tele(a0, T).max():.6f}" if l >= 1 else "", "  pi =", round(np.pi, 6) if l == 0 else "",
              "" if l == 0 else bool((th <= tele(a0, T) + 1e-9).all()))
    G = phi(1.5, T) + phi(6., T) - 2 * phi(2.75, T)
    low = at(T / 4) + at(T / 5) - 1.25 * (at(2 * T / 3) - at(T / 3))
    low2 = 12 * T / (48 + T**2) + 15 * T / (75 + T**2) - 15 * T / (4 * (9 + 2 * T**2))
    print("l=0: min G/t =", (G / T).min() if False else (G[T < 50] / T[T < 50]).min(), " min(G-low)/t:", ((G - low) / T).min(), " min(low-low2)/t:", ((low - low2) / T).min(), " min low2/t*(1+t^2):", (low2 / T * (1 + T**2)).min())
    print("pi-theta_0 = G:", np.abs(np.pi - theta(0, 5.5, 11) - G).max())
    print("l=2 constant:", np.arctan(4/3) + 4/33**.5 + 4/65**.5 + 4/105**.5, " l=1 constants:", 4*139/420*0.5, np.arctan(2/5**.5)+np.pi/6+np.arctan(2/21**.5)-np.arctan(1/8), "< pi/2 =", np.pi/2)

    # (3)
    print("Delta'(0) at (12,6):", D0(6, 12), " exact -4 log2 -1 + 2*(1+1/3+1/5+1/7+1/9+1/11) =", -4*np.log(2) - 1 + 2*sum(1/(2*j-1) for j in range(1, 7)))
    print("Im k_0(tau) at (12,6), tau=.02,.1,.2,.5:", [float(k(0, np.array([x]), 6., 12)[0].imag) for x in (.02, .1, .2, .5)])

    # (4)
    for d in [12, 13, 14, 16, 20, 30, 60, 200]:
        f = lambda s: D0(s, d)
        ss = brentq(f, 3, d / 2)
        res = [(round(ss + e, 5), good(ss + e, d, 30)) for e in (-1e-2, 1e-2)]
        print(f"d={d}: Delta'(0)=0 at s*={ss:.6f}; grid test just below/above s*:", res)

if __name__ == "__main__":
    main()
