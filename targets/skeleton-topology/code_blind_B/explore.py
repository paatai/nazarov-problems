"""Non-rigorous exploration of g (floating point only): zeros, critical points, separatrices near b ~ 6.27."""
import numpy as np, sys
from scipy.integrate import solve_ivp

C = np.array([float(l) for l in open('../code_B/g125_coeffs.txt').read().split()])
N = len(C) - 1
C1 = C[1:] * np.arange(1, N + 1)
C2 = C1[1:] * np.arange(1, N)

def hor(c, z):
    p = np.zeros_like(z, dtype=complex) + c[-1]
    for k in range(len(c) - 2, -1, -1):
        p = p * z + c[k]
    return p

g = lambda z: hor(C, z)
g1 = lambda z: hor(C1, z)
g2 = lambda z: hor(C2, z)

def U(z):
    return np.log(np.abs(g(z))) - 0.5 * np.abs(z) ** 2

def Y(z):  # ascending field grad U = conj(L) - z
    return np.conj(g1(z) / g(z)) - z

def wfun(z):
    gg, a1, a2 = g(z), g1(z), g2(z)
    return (a2 * gg - a1 * a1) / gg ** 2

def zeros_near(center, rad, n=60):
    xs = np.linspace(center.real - rad, center.real + rad, n)
    ys = np.linspace(center.imag - rad, center.imag + rad, n)
    found = []
    for x in xs:
        for y in ys:
            z = complex(x, y)
            for _ in range(60):
                d = g(z) / g1(z)
                z -= d
                if abs(d) < 1e-14 * max(1, abs(z)):
                    break
            if abs(z - center) < rad and abs(g(z) / g1(z)) < 1e-10:
                if all(abs(z - f) > 1e-8 for f in found):
                    found.append(z)
    return found

def crit_near(center, rad, n=60):
    xs = np.linspace(center.real - rad, center.real + rad, n)
    ys = np.linspace(center.imag - rad, center.imag + rad, n)
    found = []
    for x in xs:
        for y in ys:
            z = complex(x, y)
            ok = False
            for _ in range(80):
                gg, a1, a2 = g(z), g1(z), g2(z)
                G = a1 - np.conj(z) * gg
                A = a2 - np.conj(z) * a1
                B = -gg
                # dG = A dz + B dzbar ; solve for dz: A dz + B conj(dz) = -G
                # write dz = u: [A B; conj(B) conj(A)] [u; conj u] = [-G; -conj G]
                det = abs(A) ** 2 - abs(B) ** 2
                if det == 0:
                    break
                u = (-G * np.conj(A) + B * np.conj(G)) / det
                z += u
                if abs(u) < 1e-14:
                    ok = True
                    break
            if ok and abs(z - center) < rad:
                if all(abs(z - f) > 1e-8 for f in found):
                    found.append(z)
    return found

if __name__ == '__main__':
    cen = complex(float(sys.argv[1]), 0) if len(sys.argv) > 1 else 6.3
    rad = float(sys.argv[2]) if len(sys.argv) > 2 else 2.5
    Z = zeros_near(cen, rad)
    print('zeros:')
    for z in sorted(Z, key=lambda z: (z.real, z.imag)):
        print('  %.12f %+.12fi   |g1|=%.3e' % (z.real, z.imag, abs(g1(z))))
    CP = crit_near(cen, rad)
    print('critical points:')
    for z in sorted(CP, key=lambda z: (z.real, z.imag)):
        w = wfun(z)
        print('  %.12f %+.12fi  |w|=%.6f  %s  U=%.6f' % (z.real, z.imag, abs(w), 'saddle' if abs(w) > 1 else 'max', U(z)))
