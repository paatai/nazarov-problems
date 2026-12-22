"""Kernel of the linearization D M(0) for an explicit K_1 with exact double contact, by collocation of the formula of Lemma 2.3 (the functional
equation is not used).  Side condition E(1)=1; the residual is compared for an increasing number of basis functions.  For the d=3 example
also (A4) is evaluated.  arguments: none"""
import numpy as np, pickle
from pair import *
gx, gw = np.polynomial.legendre.leggauss(16)
for d, y0, eps, b, K, J in ((3, .65, .2, 5., 10, 44), (3, .6, .2, 8., 14, 44), (5, .65, .2, 8., 10, 40)):
    m = (d-2)/2; ac, g, c2 = choose(d, y0, K, b, 1.); kap0 = m*g/c2/(1-y0); H, x0, v, f = exact_contact(d, ac, y0, eps)
    pr = Pair(H, d, y0, .5*kap0, kap0/4, J=J, ng=160, nq=80)
    nx = int(1.8*J); u = -np.cos(np.pi*(np.arange(nx)+.5)/nx); zz = pr.y_of(-1+2*(.12+.88*(u+1)/2)); xs = np.array([pr.L.x_of(z) for z in zz])
    A = [pr.L.at_x(x) for x in xs]; Tz = np.array([a[1] for a in A])
    R = np.array([pr.row(x, a[0]) for x, a in zip(xs, A)]); F = pr.fder(zz, 0); W = 1/((np.exp(-pr.kap*((1-y0)/(zz-y0)-1))+.1)*(1-xs))
    print('d=%d y0=%.2f eps=%.2f deg a=%d: contact defects %.0e %.0e, T>z: %s, nu(y0)-1=%.5f, size of the rows %.1f' % (d, y0, eps, 2*K+1, f[0], f[1], bool(np.all(Tz > zz)), pr.L.T_nu(y0)[1]-1, np.abs(R).max()))
    for J1 in range(12, J+1, 8 if d == 3 else 7):
        e = np.ones(J1); c0 = e/J1; Q = np.linalg.svd(e[None, :])[2][1:].T
        c = c0+Q@np.linalg.lstsq(W[:, None]*(R[:, :J1]@Q), -W*(R[:, :J1]@c0), rcond=1e-13)[0]
        print('   %2d functions: max |D M(0) eta| = %.1e  (E(1)=1, max|E|=%.3f)' % (J1, np.abs(R[:, :J1]@c).max(), np.abs(F[:, :J1]@c).max()), flush=True)
    if d == 3:
        L = Lin(C.cheb2poly(H), d, n=60, deg=16); out = []
        for r in (.999, .99, .97, .93, .88, .8, .7, .6, .5, .4, .3, .2, .12, .07, .03, .01, .003):
            z = 1-r*(1-y0); D = L.data(z, y0-.02); T = D['T']; s = 0
            for a, bb, G in ((y0, z, lambda t: D['L1'](t)+D['L2'](t)), (z, T, D['L1'])):
                if bb-a < 1e-15: continue
                for q in range(4):
                    l, h = a+(bb-a)*q/4, a+(bb-a)*(q+1)/4; t = l+(h-l)*(1+gx)/2; s += np.sum(gw*(h-l)/2*np.abs(G(t))*np.sqrt(1-t))
            out.append((np.sqrt((1-T)/(1-z))+s/np.sqrt(1-z))/D['nu'])
        print('   (A4) for this K_1: max Q = %.4f at z=%.4f; Q at the 17 test points:' % (max(out), 1-(.999, .99, .97, .93, .88, .8, .7, .6, .5, .4, .3, .2, .12, .07, .03, .01, .003)[int(np.argmax(out))]*(1-y0)), ' '.join('%.3f' % q for q in out))
