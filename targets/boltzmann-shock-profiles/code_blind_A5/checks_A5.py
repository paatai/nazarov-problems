"""Curated by Paata Ivanisvili

Checks (evidence only) of the inequalities used in blind_reconstruction_A5.md (hard spheres, normalized d sigma).
(1) Lemma 1: largest value found of the left side divided by e^{b|v1|^2+b'|v2|^2} l(z)/(1+|v1|), for growing |v1|.
(2) Lemma 4(b): b^{1/2} ||Q^+(g1,delta_{v2})||_{L^2_b} / (e^{b|v2|^2} ||g1||_{L^2_b}) <= 1 for Gaussians g1.
(3) 7.1: K Omega_R/(nu_M Omega_R) for several |v| and R (claimed: <= 0.9 for |v| >= R_0, R >= R_1).
(4) 7.3: the Jacobian rho^2 u (3u^2-5T) of the fluxes, and the quadratic equation for u.
(5) Section 5: ||grad Q^+(g1,g2)||^2 / (||F|| || |w|F ||) <= 16 pi^2, F=|w| g1 g2, for pairs of Gaussians."""
import numpy as np
rng = np.random.default_rng(3)
gl = np.polynomial.legendre.leggauss

def part1():
    b, b1, c = .5, .7, 1.
    x16, w16 = gl(16); cph = np.cos((np.arange(128)+.5)/128*np.pi)
    for size in (1, 5, 20, 60, 200):
        worst = -np.inf
        for _ in range(400):
            th = rng.choice([0., .02, .3, 1., np.pi/2-.02, np.pi/2])
            v1 = size*np.array([np.cos(th), np.sin(th), 0.]); v2 = rng.standard_normal(3)*rng.choice([.1, 1., 2.])
            z = 10**rng.uniform(-3, .7); r = np.linalg.norm(v1-v2)/2; m = (v1+v2)/2; mp = np.hypot(m[1], m[2])
            lo, hi = m[0]-r, m[0]+r; g = np.geomspace(1e-6, max(1, abs(lo), abs(hi)), 60)
            br = np.unique(np.clip(np.concatenate([[lo, hi, 0.], g, -g, np.linspace(lo, hi, 80), hi-np.geomspace(1e-6, 1, 20)*(hi-lo), lo+np.geomspace(1e-6, 1, 20)*(hi-lo)]), lo, hi))
            h = np.diff(br)/2; y = ((br[1:]+br[:-1])/2)[:, None]+h[:, None]*x16; W = h[:, None]*w16
            s = np.sqrt(np.maximum(0, 1-((y-m[0])/r)**2)); e = (y**2+mp**2+(r*s)**2)[..., None]+2*mp*(r*s)[..., None]*cph
            val = np.exp(b*(e-v1@v1-v2@v2)-c*z*(1+np.sqrt(np.maximum(e, 0)))/np.abs(y)[..., None]).mean(-1)/np.abs(y)
            l = (1+max(0, np.log(1/z)))*np.exp(-c*z)
            worst = max(worst, np.log((W*val).sum()+1e-300)-np.log(l)+np.log(1+size)-(b1-b)*(v2@v2))
        print(f'(1) |v1| = {size:3d}: largest ratio found {np.exp(worst):.3f}')

def part2():
    b = .4; best = 0.; x, w = gl(500); L = 30.; t = L*(x+1)/2
    for _ in range(300):
        a = rng.uniform(b+.3, 3); c0 = rng.standard_normal(3)*rng.uniform(0, 1.5); v2 = rng.standard_normal(3)*rng.uniform(0, 1.5)
        th = rng.standard_normal((3000, 3)); th /= np.linalg.norm(th, axis=1)[:, None]
        s = (th@(v2-c0))[:, None]+t; e = v2@v2+2*t*(th@v2)[:, None]+t*t
        I = (np.exp(2*b*e-2*a*s*s)/a**2*w*L/2).sum(1).mean()*4*np.pi  # Q^+ = exp(-a s^2)/(a t), dv = t^2 dt dtheta
        A = 2*a-2*b; n1 = (np.pi/A)**1.5*np.exp(4*a*a*(c0@c0)/A-2*a*(c0@c0)); best = max(best, np.sqrt(b*I/n1)*np.exp(-b*(v2@v2)))
    print(f'(2) largest ratio found {best:.3f} (bound 1)')

def part3():
    T, u, b = 1., 1.3, .3
    x, w = gl(90); xi = 3+11*x; wx = 11*w; x, w = gl(60); rh = 5.5*(x+1); wr = 5.5*w; ph = (np.arange(24)+.5)/24*np.pi
    X, P, F = np.meshgrid(xi, rh, ph, indexing='ij'); W = (wx[:, None, None]*wr[None, :, None]*P/24*2*np.pi)*np.exp(-((X-u)**2+P**2)/(2*T))/(2*np.pi*T)**1.5
    U = np.stack([X, P*np.cos(F), P*np.sin(F)], -1); es = (U**2).sum(-1)
    for R in (5., 8., 12., 20.):
        q = R*R; B = b*q  # everything is divided by e^{bR^2}
        Th = lambda e: np.where(e <= q, np.exp(b*np.minimum(e, q)-B), (np.maximum(e, q)/q)**1.5)
        An = lambda e: np.where(e <= q, np.exp(b*np.minimum(e, q)-B)/b, 1/b+.4*q*((np.maximum(e, q)/q)**2.5-1))
        out = []
        for sp in (3., 5., 8., 12., 20., 40., 100.):
            worst = 0.
            for th in np.linspace(0, np.pi, 5):
                v = sp*np.array([np.cos(th), np.sin(th), 0.]); rel = np.linalg.norm(v-U, axis=-1); mm = np.linalg.norm(v+U, axis=-1)/2
                lo, hi = (mm-rel/2)**2, (mm+rel/2)**2; mean = (An(hi)-An(lo))/np.maximum(hi-lo, 1e-12)
                worst = max(worst, (W*rel*(2*mean+Th(es))).sum()/((W*rel).sum()*Th(np.array(sp*sp))))
            out.append(worst)
        print(f'(3) R = {R:4.0f}: ratio at |v| = 3, 5, 8, 12, 20, 40, 100: '+', '.join('%.3f' % a for a in out))

def part4():
    F = lambda p: np.array([p[0]*p[1], p[0]*(p[1]**2+p[2]), p[0]*p[1]*(p[1]**2+5*p[2])]); e1 = e2 = 0.
    for _ in range(50):
        p = rng.uniform(.3, 2, 3); J = np.array([(F(p+1e-5*d)-F(p-1e-5*d))/2e-5 for d in np.eye(3)]).T
        e1 = max(e1, abs(np.linalg.det(J)-p[0]**2*p[1]*(3*p[1]**2-5*p[2]))); j, pp, q = F(p); e2 = max(e2, abs(4*j*p[1]**2-5*pp*p[1]+q))
    print(f'(4) errors: Jacobian {e1:.1e}, quadratic equation {e2:.1e}')

def part5():
    best = 0.
    for _ in range(12):
        a1, a2 = rng.uniform(.3, 3, 2); d = rng.uniform(0, 3); n = 40000; z = rng.standard_normal((n, 2, 3)); c1 = np.array([d/2, 0, 0])
        V1 = c1+z[:, 0]/np.sqrt(2*a1); V2 = -c1+z[:, 1]/np.sqrt(2*a2); W = np.linalg.norm(V1-V2, axis=1); m = (V1+V2)/2; mass = (np.pi/a1)**1.5*(np.pi/a2)**1.5
        Z = np.geomspace(.05, 9, 40); val = []
        for q in Z:
            th = rng.standard_normal((24, 3)); th /= np.linalg.norm(th, axis=1)[:, None]
            H = (W*np.sinc(q*W/2/np.pi)*np.exp(-1j*q*(m@th.T)).T).mean(1)*mass; val.append((abs(H)**2).mean())
        num = np.trapezoid(np.array(val)*Z**4, Z)*4*np.pi/(2*np.pi)**3
        X1 = c1+z[:, 0]/np.sqrt(4*a1); X2 = -c1+z[:, 1]/np.sqrt(4*a2); W2 = np.linalg.norm(X1-X2, axis=1); mm = (np.pi/(2*a1))**1.5*(np.pi/(2*a2))**1.5
        best = max(best, num/np.sqrt((W2**2).mean()*mm*(W2**4).mean()*mm))
    print(f'(5) largest ratio found {best:.3f} (bound 16 pi^2 = 158)')

if __name__ == '__main__':
    for p in (part1, part2, part3, part4, part5): p()
