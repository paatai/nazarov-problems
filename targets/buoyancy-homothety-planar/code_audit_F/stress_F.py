# Attempt to falsify Theorem E and the monotonicity of G: (1) many random bodies; (2) one Fourier mode near the disc,
# where the quotient is 1 + O(eps^2) and a wrong constant or sign would show; (3) control: ellipses (quotient 1, D = 0).
import numpy as np
from math import pi
import numerics_F as nf
from numerics_F import Body, quantities, th, N

fr = np.array([.003, .01, .03, .08, .15, .25, .35, .45, .5, .65, .85, .95])


class Modes(Body):
    def __init__(self, n, c, d):
        self.n, self.c, self.d = np.asarray(n), np.asarray(c, float), np.asarray(d, float)
        g = 2*pi*np.arange(8192)/8192
        self.W0 = np.fft.fft(self.h(g)*self.R(g))/8192
        self.A, self.Om = pi*self.W0[0].real, 2*pi*np.mean(self.R(g)**(2/3))
        self.jmax = 2*max(self.n)

    def W(self, x):
        j = np.arange(1, self.jmax+1); x = np.asarray(x)
        return self.W0[0].real*x+2*np.sum((self.W0[j]*np.exp(1j*j*x[..., None])/(1j*j)).real, -1)


def scan(K):
    u = v = np.full(N, .3); out = []
    for q in fr:
        u, v, l, t, _ = K.chords(q*K.A, u, v)
        out.append(quantities(K, q*K.A, l, t))
    G = np.array([r['G'] for r, q in zip(out, fr) if q <= .5]); G0 = -.25*12**(2/3)*K.Om/K.A**(1/3)
    return min(r['ratio'] for r in out)-1, np.max(np.diff(np.append(G0, G))), min(r['D']/r['a']**(4/3) for r in out)


if __name__ == '__main__':
    rng = np.random.default_rng(2026); worst = [9, -9, 9]; cnt = 0; skipped = 0
    for _ in range(60):
        n = np.arange(2, 9); c, d = rng.normal(size=7)/n**rng.uniform(0, 3), rng.normal(size=7)/n**rng.uniform(0, 3)
        size = rng.uniform(.1, .93); w = np.sum(np.hypot(c, d)*(n**2-1)); K = Modes(n, size*c/w, size*d/w)
        try: r = scan(K)
        except AssertionError: skipped += 1; continue
        cnt += 1; worst = [min(worst[0], r[0]), max(worst[1], r[1]), min(worst[2], r[2])]
    print(f"(1) {cnt} random bodies ({skipped} skipped, Newton): min(quotient-1) = {worst[0]:.3e}, max increment of G = {worst[1]:.3e}, min D/a^(4/3) = {worst[2]:.3e}")
    print("(2) h = 1 + eps cos(n theta), eps (n^2-1) = 0.02: min over s of (quotient-1)/eps^2 and of D/(a^(4/3) eps^2), max increment of G/eps^2")
    for n in (2, 3, 4, 5, 6, 8, 11, 15):
        eps = .02/(n**2-1); r = scan(Modes([n], [eps], [0]))
        print(f"    n={n:2d}: {r[0]/eps**2:12.5f} {r[2]/eps**2:12.5f} {r[1]/eps**2:12.5f}")
    print("(3) ellipses by the direct formula h = sqrt(<Qe,e>), chords from the disc: quotient and D")
    for a1, b1 in ((2, 1), (3, .7)):
        h = np.sqrt((a1*np.cos(th))**2+(b1*np.sin(th))**2); phi = 1.1
        s, t, l = (phi-np.sin(phi)*np.cos(phi))*a1*b1, h*np.cos(phi), 2*np.sin(phi)*a1*b1/h
        class E: A = pi*a1*b1; Om = 2*pi*np.mean(((a1*b1)**2/h**3)**(2/3))
        r = quantities(E, s, l, t); print(f"    axes {a1}, {b1}: quotient-1 = {r['ratio']-1:.1e}, D/a^(4/3) = {r['D']/r['a']**(4/3):.1e}")
