# Curated by Paata Ivanisvili
# Own test of Theorem 2 (curved edges): D(j,n) for tau-Leja sequences on curved graphs (evidence only).
import numpy as np
src = open('t2_leja.py').read(); i = src.index("def run("); j = src.index("for name, K in sets.items():"); rng = np.random.default_rng(11); exec(src[i:j])
t = np.unique(np.concatenate([np.linspace(0, 1, 2500), 2.0**(-np.linspace(0, 36, 700)), 1-2.0**(-np.linspace(0, 36, 500))])); m = lambda u, b: u/(1+b*u)
arc = lambda c, r, a, b: c+r*np.exp(1j*(a+(b-a)*t)); pi = np.pi
def moon():                                       # unit disc minus a disc: one long concave side, two sharp corners
    c, r = .9, .8; x = (1+c*c-r*r)/(2*c); y = np.sqrt(1-x*x); a = np.arctan2(y, x); b = np.arctan2(y, x-c)
    return np.unique(np.concatenate([arc(0, 1, a, 2*pi-a), arc(c, r, b, 2*pi-b)])), x+1j*y
def notch():                                      # two overlapping discs: outer boundary with two re-entrant curved corners
    x = .6; y = np.sqrt(1-x*x); a = np.arctan2(y, -x); return np.unique(np.concatenate([arc(-x, 1, pi-a, 2*pi-(pi-a)), arc(x, 1, -a, a)])), 1j*y
star = np.unique(np.concatenate([m(e*t, .9*np.exp(.8j)) for e in (1, -.8, -1j, .7*np.exp(.9j))])); M, cM = moon(); N2, cN = notch()
for name, K, c in (('curved 4-star', star, 0), ('moon', M, cM), ('two discs', N2, cN)):
    D = np.abs(K[:, None][::40]-K[None, ::40]).max(); K = K/D; ic = int(np.argmin(abs(K-c/D)))
    for mode, tau in (('max', 1), ('random', .1), ('close', .5), ('close', .1), ('close', .02)):
        o = run(K, ic, 480, tau, mode)
        print(f'{name:13s} {mode:7s} tau={tau}: max_j D(j,n), n=60,120,240,480:', ' '.join(f'{x:6.2f}' for x in o), '| /log n:', ' '.join(f'{x/np.log(n):5.2f}' for x, n in zip(o, (60, 120, 240, 480))))
