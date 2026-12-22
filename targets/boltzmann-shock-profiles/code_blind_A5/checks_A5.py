"""Curated by Paata Ivanisvili
Checks (evidence only) of the inequalities used in blind_reconstruction_A5.md (hard spheres).
(1) Lemma 1: sup of the left side divided by e^{b|v1|^2+b'|v2|^2} l(z)/(1+|v1|), for growing |v1|.
(2) Lemma 4(b): ||Q^+(g1,delta_{v2})||_{L^2_b} / (e^{b|v2|^2} ||g1||_{L^2_b}) <= b^{-1/2} for Gaussians g1.
(3) 7.1: K Omega_R/(nu_M Omega_R) for |v| >= R_0, uniformly in R.   (4) the Jacobian rho^2 u (3u^2-5T).
(5) Lemma 6.1: ||grad Q^+(g1,g2)||^2 / (||F|| || |w|F ||), F = |w| g1 g2, for pairs of Gaussians (closed form of Q^+ hat by quadrature)."""
import numpy as np
rng = np.random.default_rng(3)
gx, gw = np.polynomial.legendre.leggauss(400)
def part1():
    b, b1, c = .5, .7, 1.; ph = (np.arange(256)+.5)/256*2*np.pi
    for size in (1, 5, 20, 60, 200):
        worst = -1e9
        for _ in range(60):
            th = rng.choice([0., .02, .3, 1., np.pi/2-.02, np.pi/2]); v1 = size*np.array([np.cos(th), np.sin(th), 0.]); v2 = rng.standard_normal(3)*rng.choice([.1, 1., 2.]); w = v1-v2; r = np.linalg.norm(w)/2; m = (v1+v2)/2; z = 10**rng.uniform(-3, .7)
            lo, hi = m[0]-r, m[0]+r; pts = np.concatenate([[lo, hi], [x for s in (-1, 1) for x in s*np.geomspace(1e-7, 1, 40) if lo < x < hi], [m[0]+r*v1[0]/max(size, 1e-9)*.999], np.linspace(lo, hi, 60)]); pts = np.unique(np.clip(pts, lo, hi)); I = 0.
            for a, bb in zip(pts[:-1], pts[1:]):
                x = (a+bb)/2+(bb-a)/2*gx[::25]; W = (bb-a)*np.array([1.])*0+(bb-a); wt = np.interp(gx[::25], gx, gw)*25; wt = wt/wt.sum()
                s1 = np.clip((x-m[0])/r, -1, 1); sp = np.sqrt(1-s1**2); mp = np.hypot(m[1], m[2]); e = x[:, None]**2+(mp+r*sp[:, None]*np.cos(ph))**2+(r*sp[:, None]*np.sin(ph))**2; ax = np.abs(x)[:, None]+1e-12
                val = np.exp(b*e-b*(v1@v1+v2@v2)-c*z*(1+np.sqrt(e))/ax)/ax; I += W*(wt[:, None]*val).sum()/256
            l = (1+max(0, np.log(1/z)))*np.exp(-c*z); worst = max(worst, np.log(I+1e-300)-np.log(l)+np.log(1+size)-(b1-b)*(v2@v2))
        print(f'(1) |v1|={size}: sup of the ratio = {np.exp(worst):.3f}')
def part2():
    best = 0.; b = .4; N = 60; t = (gx+1)/2
    for _ in range(300):
        a = rng.uniform(b+.05, 3); c0 = rng.standard_normal(3)*rng.uniform(0, 2); v2 = rng.standard_normal(3)*rng.uniform(0, 2); T = 9.; tt = T*t; th = rng.standard_normal((4000, 3)); th /= np.linalg.norm(th, axis=1)[:, None]
        # g1 = exp(-a|v-c0|^2); the plane integral is pi/a exp(-a((v2+t th-c0).th)^2)
        s = ((v2-c0)@th.T)[:, None]+tt; Q = np.exp(-a*s*s)/(a*tt); v = v2+tt[None, :, None]*th[:, None, :]; I = ((np.exp(2*b*(v**2).sum(-1))*Q**2*tt**2)*(gw*T/2)).sum(1).mean()*4*np.pi
        A = 2*a-2*b; n1 = (np.pi/A)**1.5*np.exp(4*a*a*(c0@c0)/A-2*a*(c0@c0)); best = max(best, np.sqrt(I/n1)*np.exp(-b*(v2@v2))*np.sqrt(b))
    print(f'(2) max of the ratio times b^(1/2): {best:.3f} (<= 1)')
def part3():
    T, u, b = 1., 1.3, .4; V = rng.standard_normal((200000, 3))*np.sqrt(T)+np.array([u, 0, 0]); wgt = np.ones(len(V))
    U = rng.standard_normal((200000, 3))*np.sqrt(4.)+0.; rat = np.exp(-((U-[u, 0, 0])**2).sum(1)/(2*T)+(U**2).sum(1)/8)/(T**1.5)*4**1.5  # importance sampling
    for R in (5., 8., 12.):
        def Th(e): return np.where(e <= R*R, b*e, b*R*R+1.5*np.log(np.maximum(e, 1e-9)/(R*R)))
        xs = np.linspace(0, 1, 201)**1.; out = []
        for sp in (4., 6., 9., 15., 40.):
            worst = 0.
            for th in (0., 1., np.pi):
                v = sp*np.array([np.cos(th), np.sin(th), 0.]); w = np.linalg.norm(v-U, axis=1); m = np.linalg.norm(v+U, axis=1)/2; lo = (m-w/2)**2; hi = (m+w/2)**2; mean = np.zeros(len(U))
                for q in xs: mean += np.exp(Th(lo+(hi-lo)*q)-Th(sp*sp))*(1. if 0 < q < 1 else .5)/200
                K = (rat*w*(2*mean+np.exp(Th((U**2).sum(1))-Th(sp*sp)))).mean(); worst = max(worst, K/(rat*w).mean())
            out.append(worst)
        print(f'(3) R={R:g}: K Omega_R/(nu_M Omega_R) at |v| = 4, 6, 9, 15, 40: '+', '.join('%.3f' % x for x in out))
def part4():
    F = lambda p: np.array([p[0]*p[1], p[0]*(p[1]**2+p[2]), p[0]*p[1]*(p[1]**2+5*p[2])]); e = 0.
    for _ in range(50):
        p = rng.uniform(.3, 2, 3); J = np.array([(F(p+1e-5*d)-F(p-1e-5*d))/2e-5 for d in np.eye(3)]).T; e = max(e, abs(np.linalg.det(J)-p[0]**2*p[1]*(3*p[1]**2-5*p[2])))
    print(f'(4) error of the Jacobian formula: {e:.1e}')
def part5():
    best = 0.
    for _ in range(12):
        a1, a2 = rng.uniform(.3, 3, 2); d = rng.uniform(0, 3); N = 40000; z = rng.standard_normal((N, 2, 3)); c1, c2 = np.array([d/2, 0, 0]), np.array([-d/2, 0, 0]); V1 = c1+z[:, 0]/np.sqrt(2*a1); V2 = c2+z[:, 1]/np.sqrt(2*a2); w = V1-V2; W = np.linalg.norm(w, axis=1); m = (V1+V2)/2; mass = (np.pi/a1)**1.5*(np.pi/a2)**1.5
        Z = np.geomspace(.05, 9, 40); val = []
        for q in Z:
            th = rng.standard_normal((24, 3)); th /= np.linalg.norm(th, axis=1)[:, None]; H = (W*np.sinc(q*W/2/np.pi)*np.exp(-1j*q*(m@th.T)).T).mean(1)*mass; val.append((abs(H)**2).mean())
        num = np.trapezoid(np.array(val)*Z**4, Z)*4*np.pi/(2*np.pi)**3; X1 = c1+z[:, 0]/np.sqrt(4*a1); X2 = c2+z[:, 1]/np.sqrt(4*a2); W2 = np.linalg.norm(X1-X2, axis=1); mm = (np.pi/(2*a1))**1.5*(np.pi/(2*a2))**1.5; best = max(best, num/np.sqrt((W2**2).mean()*mm*(W2**4).mean()*mm))
    print(f'(5) max of |grad Q^+|^2/(|F| ||w|F|): {best:.3f} (bounded)')
if __name__ == '__main__': part1(); part2(); part3(); part4(); part5()
