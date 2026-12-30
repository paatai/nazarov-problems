# Curated by Paata Ivanisvili
# Test of the chain (2.4) -> (3.4) -> (4.3) with all boundary terms: gamma*Q[m] (integral over R^3, formula (2.4)) against
# int t^{a_0} {M(p)[(W_1,W_2,W,c)] + H |normal part of grad W|^2} dp over R^3 x (0,oo), for m = Gaussian (centre on the axis, width tau).
import io, sys, contextlib, numpy as np
sys.argv = ['direct_Q.py', sys.argv[1]]
with contextlib.redirect_stdout(io.StringIO()): exec(open(__file__.replace('identity_check', 'direct_Q')).read())
from scipy.special import roots_jacobi
q_ = (s1-1)/2; ll, lw = np.polynomial.legendre.leggauss(160); LA, LB = np.log(1e-34), np.log(3e5)
def Uext(v1, r, t, tau):                       # extension of phi*Gaussian: value, d/dy1, d/dr, d/dt;  lambda-integral in log(lambda), scaled with the size of the argument
    sc = 1/(v1*v1+r*r+t*t+tau*tau); x = (LA+LB)/2+(LB-LA)/2*ll; out = [0, 0, 0, 0]
    lo, hi = np.log(1e-12), np.log(60*(1+(v1*v1+r*r+tau*tau)/np.maximum(t*t, 1e-3*tau*tau)))+np.log(60)
    for a, b in zip(ll, lw):
        la = np.exp((lo+hi)/2+(hi-lo)/2*a)*sc; W = (hi-lo)/2*b*la**q_/((s1-1)*Ga(q_)); k = 1+2*la*tau*tau
        g = W*np.exp(-la*t*t-la*(v1*v1+r*r)/k)*k**-1.5; out[0] = out[0]+g; out[1] = out[1]-2*la*v1/k*g; out[2] = out[2]-2*la*r/k*g; out[3] = out[3]-2*la*t*g
    return out
def right(c0, tau, n=36, nt=20):
    ux = Uext(np.array([1-c0]), np.zeros(1), np.zeros(1), tau)[0][0]; print('   u(x): extension %.10f, closed form %.10f' % (ux, pot((1-c0)**2, tau)[0]))
    X, W = np.polynomial.legendre.leggauss(n); jx, jw = roots_jacobi(nt, 0, a0); S = (1+jx)/2; SW = jw*.5**(1+a0); parts = []
    def piece(a, b, wt):
        A, H = M(a, b); tot = 0
        for si, w_ in zip(S, SW):
            co = np.sqrt(1-si*si); r, t = b*co, b*si; U, U1, Ur, Ut = Uext(a-c0, r, t, tau); r2 = (a-1)**2+b*b; chi = (1+r2)**-.5
            W1 = U1+ux*(a-1)*chi**3; W2 = Ur*co+Ut*si+ux*b*chi**3; Wp = -Ur*si+Ut*co; v = np.stack([W1, W2, U-ux*chi, np.full_like(a, ux)], -1)
            tot += (wt*w_*2*np.pi*b**(2+a0)*(np.einsum('...i,...ij,...j', v, A, v)+H*Wp**2)).sum()
        return tot
    th = np.pi/2*(1+X); wth = np.pi/2*W
    for cx, lo, hi, np_ in ((1., -14, np.log(.5), 10), (0., -16, np.log(.5), 10), (.5, np.log(4), 60, 24)):
        t0 = 0
        for k in range(np_):
            A_, B_ = lo+(hi-lo)*k/np_, lo+(hi-lo)*(k+1)/np_; z = np.exp((A_+B_)/2+(B_-A_)/2*X); Z, TH = np.meshgrid(z, th, indexing='ij'); t0 += piece(cx+Z*np.cos(TH), Z*np.sin(TH), np.outer((B_-A_)/2*W*z*z, wth))
        parts.append(t0)
    # rest: radial from 1/2 about the nearer centre to the plane a=1/2, and out to the circle of radius 4 about (1/2,0)
    t0 = 0
    for cx, sg in ((1., 1), (0., -1)):
        for lo, hi in ((-1, 0), (0, 1)):
            for A_, B_ in ((0, .5), (.5, 1)):
                al = lo+(hi-lo)*((A_+B_)/2+(B_-A_)/2*X); wa = (hi-lo)*(B_-A_)/2*W   # angle = pi/2*(1-al): cosine sin(pi/2 al)
                for aa, w_ in zip(al, wa):
                    C, Sn = np.sin(np.pi/2*aa), np.cos(np.pi/2*aa); Rm = -.5*C+np.sqrt(16-.25*Sn*Sn)
                    if C < 0: Rm = min(Rm, .5/(-C))
                    if Rm <= .5: continue
                    for e0, e1 in ((0, .5), (.5, 1)):
                        l0, l1 = np.log(.5)+np.log(Rm/.5)*e0, np.log(.5)+np.log(Rm/.5)*e1; z = np.exp((l0+l1)/2+(l1-l0)/2*X); t0 += piece(cx+sg*z*C, z*Sn, (l1-l0)/2*W*z*z*w_*np.pi/2)
    parts.append(t0); return sum(parts), parts
for c0, tau in ((.4, .45), (2., .6)):
    g = np.exp(-((y1-c0)**2+r*r)/(2*tau*tau))/(2*np.pi*tau*tau)**1.5; u, du = pot((y1-c0)**2+r*r, tau); g1, gr = 2*(y1-c0)*du, 2*r*du; u1 = pot((1-c0)**2, tau)[0]
    Qd = (w*(-((y1-1)*g1+r*gr)*rho**(-s-1)+h1v*u-h0v*u1)*g).sum(); tot, parts = right(c0, tau)
    print('centre %.2f width %.2f : gamma*Q = %.7f , half-space integral = %.7f , ratio-1 = %.2e ; parts x,0,infinity,rest: %s' % (c0, tau, gam*Qd, tot, tot/(gam*Qd)-1, ' '.join('%.5f' % q for q in parts)))
