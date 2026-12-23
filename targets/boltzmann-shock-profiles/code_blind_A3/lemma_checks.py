"""Curated by Paata Ivanisvili
Checks (evidence only) for blind_reconstruction_A3.md.
(1) 7.1: the two Maxwellians with fluxes (j,P,E), and H_- > H_+.
(2) Lemma 5: truncated Maxwellians on V_n with j = P = 1 (u_0 = 1): number of solutions for z = 1.2, 1.45 (two expected) and z = 1.6 (none), all signs of beta scanned.
(3) Lemma 9: the change of variables (v_*,sigma) -> (theta,t,u).
(4) Lemma 2, Claim 1: max of <|w|^{1+g} p_n>/<|w|^{1+g} p^tau omega> over pairs near the cut-off, as x -> 0."""
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(11)
def part1():
    ok = True
    for z in np.linspace(1.01, 1.56, 12):
        r = np.sqrt(25-16*z); H = []
        for u in ((5+r)/8, (5-r)/8):
            T = u-u*u; rho = 1/u; assert abs(rho*(u*u+T)-1) < 1e-12 and abs(rho*u*(u*u+5*T)-z) < 1e-12; H.append(np.log(rho/(2*np.pi*T)**1.5)-1.5)
        ok &= H[0] > H[1] and T > 0 and ((5+r)/8)**2 > 5/3*((5+r)/8-((5+r)/8)**2)
    print('(1) fluxes, T > 0, supersonic upstream, H_- > H_+ for z in [1.01,1.56]:', ok)
def moments(b, be, n):
    x = np.concatenate([np.linspace(-n, -1/n, 6001), np.linspace(1/n, n, 6001)]); R = n*n-x*x
    if abs(be) < 1e-9: m0 = R; m2 = R*R/2
    else:
        s = be*R; e = np.exp(np.minimum(-s, 700.)) if be > 0 else np.exp(-s-be*0)
        m0 = (1-e)/be; m2 = (1-e*(1+s))/be**2
    lw = b*x-be*x*x; k = lw.max()+np.log(max(1e-300, 1.)); w = np.exp(lw-k); dx = np.gradient(x); dx[6000] = dx[5999]; dx[6001] = dx[6002]
    p = w*m0*dx; q = w*m2*dx; Z = p.sum(); return (x*p).sum()/Z, (x*x*p).sum()/Z, (x**3*p).sum()/Z+(x*q).sum()/Z
def part2():
    for n in (8, 14):
        bs = np.concatenate([np.geomspace(.02, 1, 60), 1+np.geomspace(.01, 60, 260)]); betas = np.concatenate([-np.geomspace(1, 1e-3, 25)*6/n, [0.], np.geomspace(1e-3, 400, 140)]); curve = []
        for b in bs:
            F = [(lambda m: m[1]-m[0])(moments(b, be, n)) for be in betas]
            for i in range(len(betas)-1):
                if F[i]*F[i+1] < 0:
                    be = brentq(lambda be: (lambda m: m[1]-m[0])(moments(b, be, n)), betas[i], betas[i+1], xtol=1e-12); m = moments(b, be, n); curve.append((b, be, m[2]/m[0]))
        c = np.array(curve); mult = len(c)-len(np.unique(c[:, 0])); out = [int((np.diff(np.sign(c[:, 2]-z)) != 0).sum()) for z in (1.2, 1.45, 1.6)]
        print(f'(2) n={n}: {len(c)} points on the curve, smallest beta {c[:,1].min():.3f}, values of b with two roots: {mult}, max z = {c[:,2].max():.4f} (25/16 = 1.5625), number of solutions for z=1.2, 1.45, 1.6: {out}')
def part3():
    c0 = np.array([1.2, .3, -.2]); s2 = .3; g = lambda y: np.exp(-((y-c0)**2).sum(-1)/(2*s2))/(2*np.pi*s2)**1.5; cen = np.array([.5, .4, 0.]); inG = lambda y: ((y-cen)**2).sum(-1) < .16
    N = 4000000; vs = c0+np.sqrt(s2)*rng.standard_normal((N, 3)); sg = rng.standard_normal((N, 3)); sg /= np.linalg.norm(sg, axis=1)[:, None]; lhs = inG(vs/2+np.linalg.norm(vs, axis=1)[:, None]/2*sg).mean()
    th = rng.standard_normal((N, 3)); th /= np.linalg.norm(th, axis=1)[:, None]; t = rng.random(N)*3; h = np.where(np.abs(th[:, :1]) < .9, [[1., 0, 0]], [[0, 1., 0]]); e1 = np.cross(th, h); e1 /= np.linalg.norm(e1, axis=1)[:, None]; e2 = np.cross(th, e1); pc = np.einsum('ij,j->i', e1, c0), np.einsum('ij,j->i', e2, c0)
    a, b2 = pc[0]+np.sqrt(s2)*rng.standard_normal(N), pc[1]+np.sqrt(s2)*rng.standard_normal(N); u = t[:, None]*th+a[:, None]*e1+b2[:, None]*e2; gauss = np.exp(-((a-pc[0])**2+(b2-pc[1])**2)/(2*s2))/(2*np.pi*s2)
    rhs = (4*np.pi*3/np.pi)*(inG(t[:, None]*th)*t/np.linalg.norm(u, axis=1)*g(u)/gauss).mean(); print(f'(3) change of variables: left {lhs:.5f}, right {rhs:.5f}')
def part4():
    S = rng.standard_normal((150000, 3)); S /= np.linalg.norm(S, axis=1)[:, None]; bs = {'isotropic': lambda t: np.ones_like(t), 'peaked': lambda t: np.where(np.abs(t) > .9, 10., 0.), 'band': lambda t: np.where((np.abs(t) > .3) & (np.abs(t) < .5), 5., 0.)}; tau = {'isotropic': .2, 'peaked': .05, 'band': .05}; n = 1000.
    ph = np.concatenate([np.geomspace(1e-4, .5, 14), np.linspace(.6, np.pi-.6, 8), np.pi-np.geomspace(.5, 1e-4, 14)]); wt = np.gradient(ph)
    for name, b in bs.items():
        for x0 in (.3, .03, .003):
            worst = {0.: 0., 1.: 0.}
            for _ in range(5):
                d = x0*rng.random(2); R = n*np.sqrt(1-d); xi = rng.uniform(-1, 1, 2)*10**rng.uniform(-3, 0.5, 2); xi = np.where(np.abs(xi) < 1/n, 1/n, xi); vp = np.sqrt(R*R-xi*xi); num = {0.: 0., 1.: 0.}; den = {0.: 0., 1.: 0.}
                for p, w0 in zip(ph, wt):
                    v = np.array([xi[0], vp[0], 0.]); vs = np.array([xi[1], vp[1]*np.cos(p), vp[1]*np.sin(p)]); m = (v+vs)/2; w = v-vs; r = np.linalg.norm(w)/2; bb = b(S@(w/(2*r))); V = m+r*S; W = m-r*S
                    ok = (np.einsum('ij,ij->i', V, V) <= n*n) & (np.einsum('ij,ij->i', W, W) <= n*n) & (np.abs(V[:, 0]) >= 1/n) & (np.abs(W[:, 0]) >= 1/n); pn = (bb*ok).mean(); pt = (bb*(ok & (np.abs(S[:, 0]) >= tau[name]))).mean()*(r*tau[name] >= abs(xi.sum()))
                    for g in num: num[g] += w0*(2*r)**(1+g)*pn; den[g] += w0*(2*r)**(1+g)*pt
                for g in num: worst[g] = max(worst[g], num[g]/den[g])
            print(f'(4) {name}, x <= {2*x0:g}: worst ratio gamma=0: {worst[0.]:.2f}, gamma=1: {worst[1.]:.2f}', flush=True)
if __name__ == '__main__': part1(); part2(); part3(); part4()
