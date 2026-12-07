"""Scan the chamber Ch0 (ball model of H^3, x3 > 0, longitude in (0,60) deg). For c at hyperbolic distance s from the
centre, polar angle theta from the north pole and longitude phi, the configuration is a_j = M_c(omega^j)."""
import sys
import numpy as np
from n3lib import *
from explore_regions import desc_end

def rot_to_north(u):
    """2x2 unitary Moebius matrix k with k(u) = infinity (u given as a complex number zeta = stereo(u))."""
    zeta = stereo(u)
    # rotation sending zeta -> infinity: w -> (1 + conj(zeta) w)/(w - zeta)  (unitary up to scale)
    return np.array([[np.conj(zeta), 1], [1, -zeta]], complex)

def Mc(s, theta, phi):
    u = np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])
    if theta < 1e-12:
        k = np.eye(2, dtype=complex)
    else:
        k = rot_to_north(u)
    a = np.diag([np.exp(-s / 2), np.exp(s / 2)]).astype(complex)
    return np.linalg.inv(k) @ a @ k

def analyse_c(s, theta, phi, rng, zero_graph=True):
    M = Mc(s, theta, phi)
    A = np.array([istereo(mob(M, om ** j)) for j in range(3)])
    cps = crit_points(A, rng)
    Minv = np.linalg.inv(M)
    out = []
    dmin = min(np.linalg.norm(A[i] - A[j]) for i in range(3) for j in range(i))
    for x, rp in cps:
        w = mob(Minv, stereo(x))
        ang = (np.degrees(np.angle(w)) + 360) % 360
        r = dict(kind='max' if rp < 1 else 'sad', sector=int(ang // 60), inside=bool(abs(w) < 1), w=w, rp=rp, x=x)
        if zero_graph and r['kind'] == 'sad':
            H, E = shess(x, A)
            ev, V = np.linalg.eigh(H)
            v = E @ V[:, 0]
            ends = [desc_end(x * np.cos(1e-6) + sg * v * np.sin(1e-6), A, 0.05 * dmin) for sg in (1, -1)]
            r['zeros'] = tuple(sorted(e for e in ends)) if None not in ends else None
        out.append(r)
    return A, out

if __name__ == '__main__':
    rng = np.random.default_rng(0)
    for s in (0.3, 0.7, 1.2, 2.0):
        prevM = None
        for theta in np.radians(np.linspace(0.5, 89.5, 90)):
            A, out = analyse_c(s, theta, np.radians(30), rng, zero_graph=False)
            Mx = sum(r['kind'] == 'max' for r in out)
            if Mx != prevM:
                print(f"s={s} theta={np.degrees(theta):.1f}: M={Mx}", [(r['kind'], r['sector'], r['inside'], round(abs(r['w']), 4), round(r['rp'], 4)) for r in out])
                prevM = Mx
