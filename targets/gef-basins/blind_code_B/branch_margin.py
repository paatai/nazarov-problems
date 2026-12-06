import numpy as np, sys
from explore import *
def gN_zeros(d, r):
    return np.array([-d, d] + [r * np.exp(1j * a) for a in (np.pi/4, 3*np.pi/4, -np.pi/4, -3*np.pi/4)])
def path(L, z0, sign, h=0.002, nsteps=20000, stop=None):
    P = [z0]; z = z0
    for _ in range(nsteps):
        def f(q):
            v = L.V(np.array([q]))[0]; return sign * v / abs(v)
        k1 = f(z); k2 = f(z + .5*h*k1); k3 = f(z + .5*h*k2); k4 = f(z + h*k3)
        z = z + h/6*(k1+2*k2+2*k3+k4); P.append(z)
        if stop is not None and stop(z): break
    return np.array(P)
def newton_crit(L, z, it=50):
    for _ in range(it):
        G = np.conj(L.phi(np.array([z]))[0]) - z
        G = L.phi(np.array([z]))[0] - np.conj(z)
        ps = L.psi(np.array([z]))[0]
        w = -(np.conj(ps) * G + np.conj(G)) / (abs(ps)**2 - 1)
        z = z + w
    return z
if __name__ == '__main__':
    r = float(sys.argv[1])
    for d in map(float, sys.argv[2:]):
        Z = gN_zeros(d, r); L = Land(Z)
        sig = newton_crit(L, 0.3j)
        sbc = newton_crit(L, 1.2 + 0.55j)
        ps = L.psi(np.array([sig]))[0]; ed = 1j * np.exp(-1j * np.angle(ps) / 2)
        if ed.real < 0: ed = -ed
        br = path(L, sig + 1e-4 * ed, +1, stop=lambda z: abs(z - d) < 0.01)
        pb = L.psi(np.array([sbc]))[0]; ea = np.exp(-1j * np.angle(pb) / 2)
        sep1 = path(L, sbc + 1e-4 * ea, -1, nsteps=3000); sep2 = path(L, sbc - 1e-4 * ea, -1, nsteps=3000)
        dmin = min(np.min(abs(br[:, None] - sep1[None, :])), np.min(abs(br[:, None] - sep2[None, :])))
        print('d=%.4f sigma=%s sbc=%s |psi(sbc)|=%.3f branch_end=%s min dist(branch, asc seps of sbc)=%.4f dist(branch,sbc)=%.4f' % (
            d, np.round(sig, 4), np.round(sbc, 4), abs(pb), np.round(br[-1], 3), dmin, np.min(abs(br - sbc))))
