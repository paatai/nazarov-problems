# Curated by Paata Ivanisvili
# N023, second question (constructor_A2.md, Section 9).  Numerical evidence only; not used in any proof.
# Upper estimates for the decay exponent alpha(K) of v_K for the cylinder K = B^d x [-1,1] in R^n, n = d+1.
# h(x) = |x|^{-al} chi(w), w = |t|/|y|.  A step: radius r = c|y|/sqrt(d+2) for the isotropic body sqrt(d+2)B^d x [-sqrt3,sqrt3].
# If max_c A_{r(c)} h >= h for some positive chi, then alpha(K) <= al.  The growth rate of the max-linear iteration is compared with 1.
# cubic Lagrange interpolation of chi in l = log(1+w sqrt d); chi = 0 beyond the grid.
import numpy as np, sys
from scipy import stats
def tail(a, d):
    return np.where(a >= 1, 0.0, np.where(a <= -1, 1.0, np.where(a > 0, 0.5*stats.beta.sf(np.clip(np.abs(a),0,1)**2, .5, (d-1)/2), 1-0.5*stats.beta.sf(np.clip(np.abs(a),0,1)**2, .5, (d-1)/2))))
def solve(d, cs, nW=60, nr=60, nt=40, wmax=25.0, bis=22, lohi=None):
    L = np.linspace(0, np.log(1+wmax), nW); dl = L[1]; W = (np.exp(L)-1)/np.sqrt(d)
    gx, gw = np.polynomial.legendre.leggauss(nr); tx, tw = np.polynomial.legendre.leggauss(nt)
    # split t' integration at 0 to respect the kink of |t'| : use composite rule with nodes on [-1,1]
    data = []
    for c in cs:
        lo, hi = max(1-c, 0.0), 1+c
        # rho nodes: mass is near sqrt(1-c^2); use a composite rule on [lo,hi] with a cut
        cut = min(hi, max(lo+1e-3, np.sqrt(max(1-c*c, 0))+6*c/np.sqrt(d)))
        rho = lo+(cut-lo)*(gx+1)/2; wr = gw*(cut-lo)/2
        dens = np.exp(np.log(d)-d*np.log(c)+np.log(rho)+np.log(np.maximum(tail((rho**2+1-c*c)/(2*rho), d), 1e-300)))*wr
        ac = np.sqrt(3)*c/np.sqrt(d+2)
        Tp = W[:, None]+ac*tx[None, :]
        T = np.abs(Tp)[:, :, None]/rho[None, None, :]
        l = np.log(1+T*np.sqrt(d))/dl
        out = l > nW-1
        i0 = np.clip(np.floor(l).astype(int)-1, 0, nW-4); u = l-i0
        co = [(-(u-1)*(u-2)*(u-3)/6), (u*(u-2)*(u-3)/2), (-u*(u-1)*(u-3)/2), (u*(u-1)*(u-2)/6)]
        R2 = Tp[:, :, None]**2+rho[None, None, :]**2
        data.append((rho, dens, i0, co, out, R2))
    rows = np.repeat(np.arange(nW), nt*nr)
    def mats(al):
        Ms = []
        for (rho, dens, i0, co, out, R2) in data:
            wgt = (tw/2)[None, :, None]*(dens*rho**(d-2))[None, None, :]*R2**(-al/2)*(1+W[:, None, None]**2)**(al/2)*np.where(out, 0.0, 1.0)
            M = np.zeros((nW, nW))
            for q in range(4):
                np.add.at(M, (rows, (i0+q).ravel()), (wgt*co[q]).ravel())
            Ms.append(M)
        return np.array(Ms)
    def growth(al, it=1500):
        Ms = mats(al); chi = np.ones(nW); lam = 1
        for k in range(it):
            q = Ms @ chi; new = np.maximum(q.max(0), 1e-12); lam2 = new.max(); new = new/lam2
            done = np.max(abs(new-chi)) < 1e-9
            chi = new; lam = lam2
            if done: break
        return lam, chi, (Ms @ chi).argmax(0)
    lo, hi = lohi if lohi else (d-2.0, d-1+0.2)
    for _ in range(bis):
        mid = (lo+hi)/2; g, chi, am = growth(mid)
        if g > 1: hi = mid
        else: lo = mid
    g, chi, am = growth(hi)
    return hi, chi, np.array(cs)[am], W
if __name__ == '__main__':
    base = [0.15, 0.2, 0.25] + list(np.concatenate([np.linspace(0.3, 0.9, 7), np.linspace(0.94, 1.0, 4), [1.05, 1.15]]))
    print('test with one radius only (c = 0.3 and c = 1.0), n = 13: alpha should be n-2 = 11:',
          ['%.4f' % solve(12, [c], nW=64, nr=72, nt=56, bis=16, lohi=(10.5, 11.9))[0] for c in (0.3, 1.0)], flush=True)
    for n in [int(a) for a in sys.argv[1:]]:
        d = n-1
        al = solve(d, base, nW=64, nr=72, nt=56, bis=13, lohi=(d-2+0.3, d-1+0.02))[0]
        print('n=%2d  alpha <= %.4f   n-2-alpha = %.4f   needed for p_0 < q_0: > 2/(n-1) = %.4f   %s' % (n, al, n-2-al, 2/(n-1), 'gap' if n-2-al > 2/(n-1) else 'no gap seen'), flush=True)
