# Curated by Paata Ivanisvili
# Test of Lemma 2.4 (evidence, not a proof): arcsine measure of [-1,1], new arc near w with the mass M.
# Solve L_ab(P) = (M, m_1), follow F~ dz = -i dnu*pi along both arcs, check end points, length, position, C(nu') = 0.
import numpy as np
def loop(c, r1, r2, n=4000):
    t = 2*np.pi*np.arange(n)/n
    return c + r1*np.cos(t) + 1j*r2*np.sin(t), (-r1*np.sin(t) + 1j*r2*np.cos(t))*2*np.pi/n
rho = lambda z: np.sqrt(z-1)*np.sqrt(z+1)
def q(z, a, b):
    c, h = (a+b)/2, (a-b)/2
    x = (z-c)/h
    return h*np.sqrt(x-1)*np.sqrt(x+1)
def solve(a, b, w, M, m=1.0):
    z1, d1 = loop(0, 1.2, 0.25); z0, d0 = loop(w, 0.3, 0.3)
    A = np.array([[np.sum(z**k/(rho(z)*q(z, a, b))*d)/(2j*np.pi) for k in (0, 1)] for z, d in ((z0, d0), (z1, d1))])
    return np.linalg.solve(A, np.array([M, m], complex))
def arc(P, a, b, start, other, mass, S=4000):
    # F2 = F~^2 is single valued; dz/ds = -i mass/F~, z - start ~ -mass^2 s^2/(4c^2), c^2 = lim (z-start) F~^2
    pts = [1, -1, a, b]
    def F2(z): return (P[0]+P[1]*z)**2/np.prod([z-p for p in pts])
    c2 = (P[0]+P[1]*start)**2/np.prod([start-p for p in pts if p != start])
    s0 = np.pi/(2*S); s = np.linspace(s0, np.pi-s0, S); h = s[1]-s[0]  # midpoint nodes, no charge is left out at the ends
    z = start - mass**2*s0**2/(4*c2); v = -mass**2*s0/(2*c2); out = [z]
    def f(z, vold):
        r = -1j*mass/np.sqrt(F2(z)); return r if (r*np.conj(vold)).real > 0 else -r
    for _ in range(S-1):
        k1 = f(z, v); k2 = f(z+h/2*k1, k1); k3 = f(z+h/2*k2, k2); k4 = f(z+h*k3, k3)
        z = z + h/6*(k1+2*k2+2*k3+k4); v = k4; out.append(z)
    return s, np.array(out)
w, M = 0.5+0.8j, 0.05
for d, ang in ((0.02, 0.4), (0.005, 2.0), (0.001, 1.1)):
    a, b = w + d*np.exp(1j*ang), w - 0.7*d*np.exp(1j*(ang+0.5))
    P = solve(a, b, w, M)
    s1, g1 = arc(P, a, b, 1.0, -1.0, 1.0); s0, g0 = arc(P, a, b, a, b, M)
    L = np.sum(abs(np.diff(g0)))
    # principal value at the node k: pair nodes symmetric in s about s_k (equal charge on both sides)
    def pv(g, k, mass, g2, mass2):
        n = len(g); ds = np.pi/n; j = np.arange(1, min(k, n-1-k)+1)
        t = np.sum(1/(g[k]-g[k+j]) + 1/(g[k]-g[k-j]))
        rest = np.arange(2*k+1, n) if k < n/2 else np.arange(0, 2*k-n+1)
        t += np.sum(1/(g[k]-g[rest])); return mass/np.pi*ds*t + mass2/np.pi*(np.pi/len(g2))*np.sum(1/(g[k]-g2))
    e1 = max(abs(pv(g1, k, 1.0, g0, M)) for k in (900, 1700, 2600)); e0 = max(abs(pv(g0, k, M, g1, 1.0))*abs(a-b)/M for k in (900, 1700, 2600))
    print(f"d={d}: end of old arc misses -1 by {abs(g1[-1]+1):.1e}, end of new arc misses b by {abs(g0[-1]-b)/abs(a-b):.1e}|a-b|, "
          f"length/|a-b|={L/abs(a-b):.4f}, max|z-w|/delta={np.max(abs(g0-w))/d:.3f}, max shift of old arc={np.max(abs(g1.imag)):.3f}, |C| old {e1:.1e}, new (relative) {e0:.1e}")
# The residual |C(nu')| must go to 0 with the step
d, ang = 0.005, 2.0; a, b = w + d*np.exp(1j*ang), w - 0.7*d*np.exp(1j*(ang+0.5)); P = solve(a, b, w, M)
for S in (2000, 4000, 8000, 16000):
    s1, g1 = arc(P, a, b, 1.0, -1.0, 1.0, S); s0, g0 = arc(P, a, b, a, b, M, S)
    ks = [int(S*x) for x in (0.22, 0.43, 0.66)]
    print(f"steps {S}: |C| on the old arc {max(abs(pv(g1, k, 1.0, g0, M)) for k in ks):.2e}, on the new arc (relative) {max(abs(pv(g0, k, M, g1, 1.0))*abs(a-b)/M for k in ks):.2e}")
# Slit maps for the outside of the disc: p = z+1/z (horizontal), q = z-1/z (vertical)
z = np.exp(1j*np.linspace(0, 2*np.pi, 721)); p, qq = z+1/z, z-1/z
for th in (0.3, 1.0, 2.2):
    pt = np.exp(1j*th)*(np.cos(th)*p - 1j*np.sin(th)*qq)
    print(f"theta={th}: max |Im e^(-i theta) p_theta| on the circle = {np.max(abs((np.exp(-1j*th)*pt).imag)):.1e}, coefficient error = {abs((pt-z)*z - np.exp(2j*th)).max():.1e}")
