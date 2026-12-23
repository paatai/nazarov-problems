# Numerical test for the audit F: G non-increasing on (0,|K|/2], Theorem E, Lemmas 1-3, random smooth non-symmetric bodies.
import numpy as np
from math import pi
N = 1024
th = 2*pi*np.arange(N)/N
modes = np.fft.fftfreq(N, 1.0/N)
mean = lambda f: 2*pi*np.mean(f)


class Body:
    def __init__(self, seed, size):
        rng = np.random.default_rng(seed)
        self.n = np.arange(2, 7)
        c, d = rng.normal(size=5), rng.normal(size=5)
        w = np.sum(np.hypot(c, d)*(self.n**2-1))
        self.c, self.d = size*c/w, size*d/w            # R = h+h'' >= 1-size > 0
        g = 2*pi*np.arange(4096)/4096
        hR = self.h(g)*self.R(g)
        self.W0 = np.fft.fft(hR)/4096
        self.A = pi*self.W0[0].real
        self.Om = 2*pi*np.mean(self.R(g)**(2/3))

    def f(self, x, k):                                  # k-th derivative of h
        x = np.asarray(x)[..., None]
        ph = self.n*x + k*pi/2
        return (k == 0) + np.sum(self.n**k*(self.c*np.cos(ph)+self.d*np.sin(ph)), -1)

    def h(self, x): return self.f(x, 0)
    def R(self, x): return self.f(x, 0)+self.f(x, 2)

    def X(self, x):
        h, hp = self.f(x, 0), self.f(x, 1)
        return h*np.cos(x)-hp*np.sin(x), h*np.sin(x)+hp*np.cos(x)

    def W(self, x):                                     # antiderivative of h R (degree <= 12)
        j = np.arange(1, 13)
        x = np.asarray(x)
        return self.W0[0].real*x + 2*np.sum((self.W0[j]*np.exp(1j*j*x[..., None])/(1j*j)).real, -1)

    def chords(self, s, u, v):                          # Newton for chord ends x(th-u), x(th+v), cap area s
        ce, se = np.cos(th), np.sin(th)
        for it in range(60):
            p1, p2 = th-u, th+v
            x1, y1 = self.X(p1); x2, y2 = self.X(p2)
            F1 = (x2-x1)*ce+(y2-y1)*se
            F2 = .5*(self.W(p2)-self.W(p1))+.5*(x2*y1-y2*x1)-s
            R1, R2 = self.R(p1), self.R(p2)
            a11, a12 = R1*np.sin(u), -R2*np.sin(v)      # dF1/du, dF1/dv
            # d(area)/d(end) = 1/2 R <x2-x1, e(end)>, with a minus sign for the end th-u
            dx, dy = x2-x1, y2-y1
            a21 = -.5*R1*(dx*np.cos(p1)+dy*np.sin(p1))
            a22 = .5*R2*(dx*np.cos(p2)+dy*np.sin(p2))
            det = a11*a22-a12*a21
            du, dv = -(F1*a22-a12*F2)/det, -(a11*F2-a21*F1)/det
            lam = min(1, .3/max(np.max(abs(du)), np.max(abs(dv)), 1e-300))
            u, v = np.clip(u+lam*du, 1e-6, pi-1e-6), np.clip(v+lam*dv, 1e-6, pi-1e-6)
            if max(np.max(abs(du)), np.max(abs(dv))) < 1e-13: break
        x1, y1 = self.X(th-u); x2, y2 = self.X(th+v)
        res = max(np.max(abs((x2-x1)*ce+(y2-y1)*se)), np.max(abs(.5*(self.W(th+v)-self.W(th-u))+.5*(x2*y1-y2*x1)-s)))
        assert res < 1e-11, f'chords not converged: residual {res}'
        return u, v, np.hypot(x2-x1, y2-y1), x1*ce+y1*se, res


def quantities(K, s, l, t):
    g = np.fft.fft(l**3/12)/N
    ok = abs(abs(modes)-1) > .5
    a = pi*np.sum(abs(g[ok])**2/(1-modes[ok]**2))       # <<Phi,Phi>>, Phi+Phi''=l^3/12
    ap = mean(t*l**3/12)
    J = mean(l**2)
    tp = np.fft.ifft(1j*modes*np.fft.fft(t)).real
    F = .5*mean(t**2-tp**2)
    D = ap**2/4-a*F
    G = (ap**2/2-2*K.A*a)/a**(4/3)
    OmB = mean((l**3/(12*s))**(2/3))
    return dict(a=a, ap=ap, J=J, F=F, D=D, G=G, ratio=(OmB**3/(a/s**2))/(K.Om**3/K.A), mode1=abs(g[1]))


if __name__ == '__main__':
    fr = np.concatenate([[.002, .005, .01, .02], np.arange(.04, .5, .04), [.5, .6, .75, .9, .97]])
    for seed, size in [(1, .5), (2, .8), (3, .9), (4, .95), (5, .95), (6, .3)]:
        K = Body(seed, size)
        u = v = np.full(N, .3)
        rows = []
        for q in fr:
            u, v, l, t, res = K.chords(q*K.A, u, v)
            Q = quantities(K, q*K.A, l, t); Q['res'] = res; Q['q'] = q
            rows.append(Q)
        G = np.array([r['G'] for r in rows if r['q'] <= .5])
        G0 = -.25*12**(2/3)*K.Om/K.A**(1/3)
        L2 = max(abs(r['F']+r['J']/8-K.A) for r in rows)
        ratio = np.array([r['ratio'] for r in rows])
        i = {round(r['q'], 3): r for r in rows}
        sym = abs(i[.9]['ratio']-1)
        print(f"seed {seed} min R {K.R(th).min():.3f} |K| {K.A:.4f} newton {max(r['res'] for r in rows):.1e} "
              f"Lemma2 {L2:.1e} closing {max(r['mode1'] for r in rows):.1e}")
        print(f"   Omega^3/(8 pi^2 |K|) = {K.Om**3/K.A/(8*pi**2):.5f};  G(0+) predicted {G0:.5f}; G(s), s/|K| = {fr[0]}..0.5: "
              + " ".join(f"{g:.4f}" for g in G))
        print(f"   G non-increasing: {np.all(np.diff(G) < 1e-10)},  G <= G(0+): {np.all(G <= G0+1e-10)},  min D/a^(4/3) = {min(r['D']/r['a']**(4/3) for r in rows):.2e}")
        print("   [Omega(B)^3/|B|]/[Omega(K)^3/|K|] at s/|K| = " + ", ".join(f"{r['q']:.3g}: {r['ratio']:.5f}" for r in rows[::3]) + f";  min = {ratio.min():.6f}")
        # G' from a centred difference, against Lemma 6
        e = 1e-3; q0 = .2
        vals = []
        uu, vv = np.full(N, 1.), np.full(N, 1.)
        for q in (q0-e, q0, q0+e):
            uu, vv, l, t, _ = K.chords(q*K.A, uu, vv); vals.append(quantities(K, q*K.A, l, t))
        fd = (vals[2]['G']-vals[0]['G'])/(2*e*K.A); c = vals[1]
        print(f"   G'(0.2|K|): difference {fd:.6e}, Lemma 6 {-8/3*c['ap']*c['D']*c['a']**(-7/3):.6e}; "
              f"a'' : difference {(vals[2]['ap']-vals[0]['ap'])/(2*e*K.A):.6f}, Lemma 3 {2*K.A-c['J']/3:.6f}")
