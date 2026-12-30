# Curated by Paata Ivanisvili
# Two disjoint arcs filled by a positive solution: F = m (z-z0)/rho, k = 2.
# Checks: Theorem 1.2(b),(c),(f); Theorem 1.5(a),(e) for N = 2; Proposition 1.10.
import numpy as np
from scipy.integrate import solve_ivp, quad
c = np.array([-1.7-0.25j, -0.35+0.55j, 0.45-0.5j, 1.8+0.3j])
def branch(z, ref=[None]):
    return np.sqrt(np.prod(z-c))
# z0: real part of the period over the first arc is 0 (one real linear condition)
def integral(j, a, b):
    # integral of z^j/rho from a to b along the segment, sqrt singularities at both ends removed
    mid, h = (a+b)/2, (b-a)/2
    oth = [x for x in c if abs(x-a) > 1e-12 and abs(x-b) > 1e-12]
    def g(t):
        z = mid+h*np.cos(t); r = np.sqrt((z-oth[0])/(z-oth[1])*1.0)*(z-oth[1])
        return z**j*h*np.sin(t)/(1j*h*np.sin(t)*r) if np.sin(t) != 0 else z**j/(1j*r)
    return quad(lambda t: g(t).real, 0, np.pi)[0]+1j*quad(lambda t: g(t).imag, 0, np.pi)[0]
A, B = integral(1, c[0], c[1]), integral(0, c[0], c[1])
# Re(A - z0 B) = 0; take the solution closest to a chosen point
target = 0.05+0.1j
z0 = target+((A-target*B).real/abs(B)**2)*np.conj(B)
print('z0 =', z0, ' Re period =', (A-z0*B).real)
def F2(z): return (z-z0)**2/np.prod(z-c)
def trace(start, first, kind, stop, smax=6):
    # kind 'E': F dz imaginary, 'D': F dz real; the branch of F is continued along the path
    state = {'F': None}
    pts = [start]; z = start; d = first/abs(first); h = 1e-3
    def direction(z, d):
        f = np.sqrt(F2(z)); t = (1j if kind == 'E' else 1)*np.conj(f)/abs(f)
        return t if (t*np.conj(d)).real > 0 else -t
    s = 0
    while s < smax:
        k1 = direction(z, d); k2 = direction(z+h/2*k1, k1); k3 = direction(z+h/2*k2, k2); k4 = direction(z+h*k3, k3)
        z = z+h*(k1+2*k2+2*k3+k4)/6; d = k4; s += h; pts.append(z)
        if stop(z): break
    return np.array(pts)
def startdir(a):   # F^2 = r/(z-a)+..., so F dz imaginary: (z-a) = -conj(r)*positive
    r = (a-z0)**2/np.prod([a-x for x in c if abs(x-a) > 1e-12]); return -np.conj(r)
E = []
for a, b in ((0, 1), (2, 3)):
    e = 1e-4*startdir(c[a])/abs(startdir(c[a]))
    P = trace(c[a]+e, e, 'E', lambda z: abs(z-c[b]) < 2e-3)
    print('arc', a+1, 'ends at distance', abs(P[-1]-c[b]), 'from c', b+1, ' length', len(P)*1e-3)
    E.append(np.concatenate([[c[a]], P, [c[b]]]))
# descents from z0: F ~ f1 (z-z0), dU = Re F dz, descent: f1 (z-z0)^2 < 0 (sign of F: F = (z-z0)/rho with rho ~ z^2 off E)
def dist(z, L): return np.min(abs(L-z))
f1sq = 1/np.prod(z0-c)
D = []
for br in (1, -1):
    f1 = br*np.sqrt(f1sq); d0 = 1j*np.sqrt(np.conj(f1)/abs(f1))
    for sg in (1, -1):
        P = trace(z0+1e-3*sg*d0, sg*d0, 'D', lambda z: min(dist(z, E[0]), dist(z, E[1])) < 8e-4, smax=4)
        hit = [dist(P[-1], L) for L in E]; D.append((br, sg, P, hit))
        print('branch', br, 'direction', sg, 'ends at', np.round(P[-1], 4), 'distances to the arcs', np.round(hit, 4))
import pickle; pickle.dump((c, z0, E, D), open('arcs.pkl', 'wb'))
