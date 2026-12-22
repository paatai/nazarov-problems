"""Theorem 3.  Base: weight n at the k points rho*w^j.  Inner angle theta_in(rho) between the two edges of the k-cycle at a point
(a) by following the separatrix, (b) by the flux identity theta_in = Area(int Z)/2.  Then, for n=3 and (L,R)=(2,0),(1,1),(0,2),
clusters e^{i phi_j} t (zeros of q), q(z)=i(z^3-3z) or z^3-3z+2*sqrt(3)i, are placed as in the proof, and driver.cpp must find
degrees k+2kL and k+2kR of the two maxima.  stdout: configurations for driver.cpp, stderr: table."""
import sys
import numpy as np


def grad(z, k, rho): return k * z ** (k - 1) / (z ** k - rho ** k) - k * np.conj(z) / (1 + abs(z) ** 2)      # 2 dF/dz


def edge(k, rho):
    """path of the separatrix from the saddle on arg = pi/k to the point rho"""
    z = rho ** (k / (k - 2)) * np.exp(1j * np.pi / k); s = abs(z); z = z * np.exp(-1e-6j); P = [z]
    while abs(z - rho) > 1e-7 * rho:
        h = 0.01 * min(abs(z - rho), abs(z)); h = min(h, max(0.05 * abs(z - P[0]), 1e-7 * s))
        F = lambda y: -np.conj(grad(y, k, rho)) / abs(grad(y, k, rho))
        a = F(z); b = F(z + h / 2 * a); c = F(z + h / 2 * b); d = F(z + h * c); z = z + h / 6 * (a + 2 * b + 2 * c + d); P.append(z)
    return np.array(P)


def angle(k, rho):
    P = edge(k, rho); d = P[-1] - rho; psi = np.pi - abs(np.angle(d))
    r, t = np.abs(P), np.angle(P); G = r ** 2 / (1 + r ** 2) * 2                                               # area = int 2 r^2/(1+r^2) dtheta
    A = -2 * k * np.sum((G[1:] + G[:-1]) / 2 * np.diff(t)); return 2 * psi, A / 2


print("k  rho     theta_in(followed)  Area/2      sum with 1/rho - 2 pi", file=sys.stderr)
for k in (3, 4, 7):
    for rho in (0.3, 0.7, 1.0, 1.6): a, b = angle(k, rho); print(f"{k}  {rho:<6}  {a:.6f}            {b:.6f}    {a + angle(k, 1 / rho)[0] - 2 * np.pi:+.1e}", file=sys.stderr)


def follow(b, z):
    while True:
        d = np.abs(z - b)
        if d.min() < 1e-2: return int(d.argmin())
        g = np.conj(np.sum(1 / (z - b))); z = z - 0.01 * d.min() * g / abs(g)


t = 1e-3
for k in (3, 4, 5):
    for L in (2, 1, 0):
        n = 3; want = (2 * L + 1) * np.pi / n; lo, hi = 1e-2, 1e2                                              # theta_in is increasing in rho (numerically)
        for _ in range(45):
            mid = np.sqrt(lo * hi)
            if angle(k, mid)[0] < want: lo = mid
            else: hi = mid
        rho = np.sqrt(lo * hi)
        if L == 1: q = np.array([1j, 0, -3j, 0]); inner = None
        else: q = np.array([1, 0, -3, 2j * np.sqrt(3)])                                                     # critical values with arguments pi/3, 2 pi/3
        if L == 0: q = -q                                                                                      # ... shifted to (pi, 2 pi): both edges outside
        b = np.roots(q); w = np.roots(np.polyder(q)); mid_v = None
        # the middle vertex: the zero reached from both critical points
        ends = []
        for c in w:
            h = np.polyval(np.polyder(q, 2), c) / np.polyval(q, c); d = 1j / np.sqrt(h + 0j); d = 1e-3 * d / abs(d); ends.append({follow(b, c + d), follow(b, c - d)})
        v = (ends[0] & ends[1]).pop()
        dirs = {}
        for A in (0.0, np.pi):                                                                                 # directions at infinity of the corners (v,0), (v,pi)
            for j in range(n):
                al = (A - np.angle(q[0]) + 2 * np.pi * j) / n
                if follow(b, 300 * np.exp(1j * al)) == v: dirs[A] = al
        gap = (dirs[np.pi] - dirs[0.0]) % (2 * np.pi)
        print(f"k={k} L={L} R={2 - L}: rho={rho:.5f}, required inner angle {want:.5f}, angle between the two corners at infinity {gap:.5f}; expected degrees ({k + 2 * k * L},{k + 2 * k * (2 - L)})", file=sys.stderr)
        arr = np.angle(edge(k, rho)[-1] - rho)                                                                 # arrival direction of the upper edge at a_0 = rho
        print(k * n)
        for j in range(k):
            for x in b:
                z0 = t * np.exp(1j * (arr - dirs[0.0])) * x * rho                                             # small cluster, chart conformal to first order
                z = (rho + z0) * np.exp(2j * np.pi * j / k); print(f"{z.real:.17g} {z.imag:.17g} 1")
