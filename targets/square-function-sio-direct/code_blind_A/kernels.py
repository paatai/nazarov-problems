# Curated by Paata Ivanisvili
# Blind reconstruction A (square-function-sio-direct).  Numerical checks of the kernel inequalities (evidence only).
# usage: python3 kernels.py      (one process, about one minute)
import numpy as np
rng = np.random.default_rng(1)

def tri(n, flat=False):
    """random planar triangles (x, y, z) as complex numbers, including degenerate shapes"""
    x = np.zeros(n, complex)
    y = np.exp(2j*np.pi*rng.random(n))
    a = 10.0**(-4*rng.random(n))                      # length of y-z, from 1e-4 to 1
    ang = 2*np.pi*rng.random(n)
    if flat:
        ang = np.where(rng.random(n) < .5, 0, np.pi) + 10.0**(-5*rng.random(n))*rng.choice([-1, 1], n)
        ang = ang + np.angle(y)
    z = y + a*np.exp(1j*ang)
    return x, y, z

def sides(x, y, z):
    return np.abs(y-z), np.abs(x-z), np.abs(x-y)

def menger2(x, y, z):
    a, b, c = sides(x, y, z)
    area2 = np.abs(np.imag((y-x)*np.conj(z-x)))            # twice the area
    return (2*area2/(a*b*c))**2

def sym(Kxy, Kxz, Kyx, Kyz, Kzx, Kzy):
    return np.real(Kxy*np.conj(Kxz)) + np.real(Kyx*np.conj(Kyz)) + np.real(Kzx*np.conj(Kzy))

def p_kernel(K, x, y, z):
    return sym(K(x-y), K(x-z), K(y-x), K(y-z), K(z-x), K(z-y))

print("(N1) Lemma 2.2: min over 4*10^5 triangles of p_sigma * L^(2 sigma), kernel X/|X|^(sigma+1)")
for sig in (0.1, 0.3, 0.5, 0.7, 0.9, 0.97, 0.99):
    K = lambda X, s=sig: X/np.abs(X)**(s+1)
    m = np.inf
    for flat in (False, True):
        x, y, z = tri(200000, flat)
        L = np.max(sides(x, y, z), axis=0)
        m = min(m, np.min(p_kernel(K, x, y, z)*L**(2*sig)))
    print("   sigma = %.2f : %.4f   (2 - 2^sigma = %.4f)" % (sig, m, 2-2**sig))

print("(N5) homogeneous odd kernels Omega(theta)/|X| in the plane: max |p_K| / curvature^2")
for name, Om in (("cos 3t", lambda t: np.cos(3*t)), ("cos 3t + .7 sin 5t + .4 cos t", lambda t: np.cos(3*t)+.7*np.sin(5*t)+.4*np.cos(t)),
                 ("sin t + cos 7t", lambda t: np.sin(t)+np.cos(7*t)), ("Riesz component X_1/|X|^2", lambda t: np.cos(t))):
    K = lambda X, O=Om: O(np.angle(X))/np.abs(X)
    r = 0
    for flat in (False, True):
        x, y, z = tri(200000, flat)
        r = max(r, np.max(np.abs(p_kernel(K, x, y, z))/menger2(x, y, z)))
    print("   %-32s %.3f" % (name, r))

print("(N4) non-homogeneous kernel X/|X|^2 (1 + .5 sin log|X|) on collinear triples 0 < p < p+q (curvature 0):")
h = lambda r: 1+.5*np.sin(np.log(r))
K = lambda X: X/np.abs(X)**2*h(np.abs(X))
for p, q in ((1, 1), (1, 3), (2, 1), (5, 5)):
    x, y, z = np.array([0j]), np.array([p+0j]), np.array([p+q+0j])
    print("   p = %g, q = %g : p_K = %+.5f" % (p, q, p_kernel(K, x, y, z)[0]))
