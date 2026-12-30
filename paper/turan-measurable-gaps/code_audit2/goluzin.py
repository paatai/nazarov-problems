# Curated by Paata Ivanisvili
# Lemma 3.2 for several univalent functions: |sum gamma delta F| / sqrt(Q(gamma)Q(delta)) and the area identity for a radius R.
import numpy as np
rng = np.random.default_rng(1)
Gs = {"koebe": lambda z: z/(1-z)**2, "strip": lambda z: np.log((1+z)/(1-z)), "halfplane": lambda z: z/(1-z), "id": lambda z: z,
      "poly": lambda z: z+z*z/2, "cubic": lambda z: z+z**3/3, "slit2": lambda z: z/(1-z*z), "exp": lambda z: np.exp(3.1*z)}
def H(G, z, w):
    if abs(z-w) > 1e-7: return (G(z)-G(w))/(z-w)
    return (G(z+1e-6)-G(z-1e-6))/2e-6
def F(G, z, w, N=400):                       # branch by continuation from (0,0)
    t = np.linspace(0, 1, N+1); v = np.array([H(G, s*z, s*w) for s in t]); a = np.unwrap(np.angle(v)); return np.log(abs(v[-1]))+1j*(a[-1]-a[0])
def rnd(k, rad): return rad*np.sqrt(rng.uniform(size=k))*np.exp(2j*np.pi*rng.uniform(size=k))
for name, G in Gs.items():
    best = 0
    for _ in range(120):
        k = rng.integers(2, 5); z = rnd(k, rng.choice([.5, .9, .98])) if rng.random() < .6 else rng.uniform(-.97, .97, k).astype(complex)
        g = rng.normal(size=k)+1j*rng.normal(size=k)*(rng.random() < .7); g -= g.mean(); d = np.conj(g) if rng.random() < .3 else (g if rng.random() < .5 else rng.normal(size=k)+0j); d = d-d.mean()
        M = np.array([[F(G, a, b) for b in z] for a in z]); L = -np.log(1-np.outer(z, z.conj()))
        Q = lambda c: (c @ L @ c.conj()).real
        best = max(best, abs(g @ M @ d)/np.sqrt(Q(g)*Q(d)))
    print("%-10s max ratio %.6f (<= 1)" % (name, best))
