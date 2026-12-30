# Curated by Paata Ivanisvili
# Own test of Section 5.3 on a graph with CURVED edges: the image of the cross [-1,1] u [-i,i] under the Moebius map
# m(x)=x/(1-px). Four circular arcs meet at a branch point (kappa=2), four free ends (kappa=1/2).
# The exterior of the cross is f(|zeta|>1), f(zeta)=zeta*sqrt((1+zeta^-4)/2), so P, A_0 and mu are explicit on the circle.
# Checked: (5.4), (5.5), Lemma 5.7(a),(b),(c),(d) and (5.9). Graded Gauss quadrature, no FFT.
import numpy as np
gx, gw = np.polynomial.legendre.leggauss(14)
p = .55*np.exp(.9j); dirs = np.array([1, 1j, -1, -1j])
m = lambda x: x/(1-p*x); dm = lambda x: 1/(1-p*x)**2
def cross(th):                                  # (arm, x) for an angle on the circle
    t = np.mod(th+np.pi/4, 2*np.pi); a = np.minimum((t//(np.pi/2)).astype(int), 3)
    return a, np.sqrt(np.maximum(np.cos(2*(th-a*np.pi/2)), 0))
def nodes(lo, hi, br, small=1e-11, q=.25):      # graded panels towards every break point
    br = np.unique(np.clip(np.concatenate([[lo, hi], br]), lo, hi)); P = []
    for a, b in zip(br[:-1], br[1:]):
        h = (b-a)/2
        if h < 1e-14: continue
        g = [h]
        while g[-1] > max(small, h*1e-12) and len(g) < 26: g.append(g[-1]*q)
        g = np.array(g+[0.]); P += [(a+g[i+1], a+g[i]) for i in range(len(g)-1)]+[(b-g[i], b-g[i+1]) for i in range(len(g)-1)]
    P = np.array(P); c, r = (P[:, 0]+P[:, 1])/2, (P[:, 1]-P[:, 0])/2
    return (c[:, None]+r[:, None]*gx).ravel(), (r[:, None]*gw).ravel()
zp = np.sqrt((1/p)**2+np.sqrt((1/p)**4-1+0j))
if abs(zp) < 1: zp = 1/zp
for s in (1, -1, 1j, -1j):
    if abs(s*zp*np.sqrt((1+(s*zp)**-4)/2)-1/p) < 1e-9: zp = s*zp; break
mud = lambda th: (abs(zp)**2-1)/abs(np.exp(1j*th)-zp)**2/(2*np.pi)     # equilibrium measure, density in theta
chi0 = lambda r, cs: (lambda u: u**3*(10-15*u+6*u*u))(np.clip((r-cs/2)/(cs/2), 0, 1))
phi = lambda x: x**3/(1+x**8)                   # x^3 and x^-5: m_1=3, p=5>2+kappa_max would be 4
V = np.concatenate([[0], m(dirs)])
tt = np.linspace(0, 1, 400001)
def test(a, x0, cs=.1, c1=.01):
    e = dirs[a]; sp = abs(dm(e*tt)); s = np.concatenate([[0], np.cumsum((sp[1:]+sp[:-1])/2)*(tt[1]-tt[0])])
    sx = lambda x: np.interp(x, tt, s); xs = lambda u: np.interp(u, s, tt)
    z = m(e*x0); T = dm(e*x0)*e/abs(dm(e*x0)); curv = 2*(p*e/(1-p*e*x0)).imag/abs(dm(e*x0)); s0 = sx(x0); d = min(abs(z-V))
    q = lambda X: (T*T/(z-X)**2-1j*T*curv/(z-X)).real                                # (5.4)
    h = 2e-3; X = m(-.7j); g = lambda u: np.log(abs(m(e*xs(s0+u))-X)); e54 = abs(-(g(h)-2*g(0)+g(-h))/h/h-q(X))
    u = np.linspace(-s0, s[-1]-s0, 4001); u = u[abs(u) > .02*d]; e55 = np.max(abs(q(m(e*xs(s0+u)))-1/u**2))
    v = V[np.argmin(abs(z-V))]; end = abs(v) > 1e-9
    def parts(th):
        aa, x = cross(th); X = m(dirs[aa]*x); on = aa == a; S = np.where(on, sx(x)-s0, 9.)
        chi = np.where(on, chi0(abs(S)/d, cs), 1.); Q = np.where(chi > 0, chi*q(np.where(chi > 0, X, 9)), 0)
        cut = np.minimum(1, ((sx(x) if end else s[-1]-sx(x))/.25))**3
        return Q, np.where(on, phi(abs(X-v)/d)/d**2*cut, 0)*chi, chi, X, S
    ang = lambda x: np.arccos(np.clip(x, 0, 1)**2)/2
    sing = [np.pi/4+j*np.pi/2 for j in range(-1, 4)]+[j*np.pi/2 for j in range(4)]
    for u in (0, .5*cs*d, cs*d, -.5*cs*d, -cs*d, 4*cs*d, -4*cs*d):
        for sg in (1, -1): sing.append(a*np.pi/2+sg*ang(xs(np.clip(s0+u, 0, s[-1]))))
    sing = np.array(sing); lo = -np.pi/4
    ths, wts = nodes(lo, lo+2*np.pi, np.mod(sing-lo, 2*np.pi)+lo)
    Q, Sg, chi, X, S = parts(ths)
    az = d*d*np.sum((Q-c1*Sg)*mud(ths)*wts)/np.sum((1-chi)*mud(ths)*wts)
    fR = lambda th: (lambda r: r[0]-c1*r[1]-az/d**2*(1-r[2]))(parts(th)); fQ = lambda th: parts(th)[0]
    def D(f, th):                                                                    # A_0 f on one side, density in theta
        br = np.abs(np.mod(sing-th+np.pi, 2*np.pi)-np.pi); br = np.concatenate([br, [1e-4]])
        uu, ww = nodes(0, np.pi, br[br > 1e-9]); ok = uu > 2e-6; uu, ww = uu[ok], ww[ok]
        return np.sum(ww*(f(th+uu)+f(th-uu)-2*f(np.array([th]))[0])/(4*np.pi*np.sin(uu/2)**2))
    # Lemma 5.7(b): int f_X psi_z |dw| = R_z(X)
    outer, wo = nodes(lo, lo+2*np.pi, np.mod(sing-lo, 2*np.pi)+lo, small=1e-7, q=.2)
    psi = np.array([D(fR, t) for t in outer])/(2*np.pi); Xo = parts(outer)[3]
    eb = []
    for b, y in [((a+1) % 4, .83), ((a+2) % 4, .4), ((a+3) % 4, .05), (a, xs(s0+.7*cs*d)), (a, xs(s0-3*cs*d))]:
        P0 = m(dirs[b]*y); val = fR(np.array([b*np.pi/2+ang(y)]))[0]
        eb.append(abs(np.sum(wo*psi*np.log(abs(Xo-P0)))-val)*d*d/az)
    mass = abs(np.sum(wo*psi))*d*d
    # kernel P(z',w): density in theta_w, per |dz'|
    def Pk(th, x):
        j = np.sqrt(np.cos(2*ang(x)))/np.sin(2*ang(x))/abs(dm(e*x))
        return sum(j/(4*np.pi*np.sin((th-a*np.pi/2-sg*ang(x))/2)**2) for sg in (1, -1))
    t = np.linspace(-cs*d, cs*d, 8001); h = t[1]-t[0]; thc = 1-chi0(abs(t)/d, cs); xt = xs(s0+t); t[4000] = 1e-6*d
    mir = lambda th: 2*(np.pi/2)*cross(th)[0]-th                                     # the other side of the same point
    Nss = np.where(abs(t) > 1e-3*d, 1/t**2-curv**2/4/np.sin(curv*t/2)**2, -curv**2/12)
    r = np.linspace(cs/2, cs, 20001); m0 = 2*np.trapezoid(np.gradient(chi0(r, cs), r)/r, r)
    # (5.9) at single points w; e59n = the same without the term with N (this term comes from the curvature)
    e59 = e59n = 0
    for b, y in [((a+1) % 4, .5), (a, .9 if x0 < .8 else .5), (a, .3 if x0 > .4 or x0 < .2 else .7), ((a+3) % 4, .5)]:
        thw = b*np.pi/2+ang(y); ph = Pk(thw, xt)+Pk(mir(thw), xt); F = thc*ph; y2 = (F-ph[4000]*thc)/t**2; y2[4000] = (y2[3999]+y2[4001])/2
        L = ph[4000]*m0/d-np.sum(y2)*h; NN = np.sum(Nss*F)*h; dq = D(fQ, thw)+D(fQ, mir(thw))
        e59 = max(e59, abs(L+NN-dq)/(ph[4000]/d)); e59n = max(e59n, abs(L-dq)/(ph[4000]/d))
    # Lemma 5.7(d); w at an angle >= 2e-3 from the preimages of the branch point (there two large terms cancel)
    good = abs(np.mod(outer, np.pi/2)-np.pi/4) > 2e-3
    fi = outer[good & (abs(parts(outer)[4]) >= 2*cs*d)][::9]
    dd = max(abs(D(fR, y)+D(fR, mir(y)))/(2*np.pi)/((Pk(y, x0)+Pk(mir(y), x0))/d) for y in fi)
    # Lemma 5.7(c): psi_z near z, both sides
    c = [sum(D(fR, a*np.pi/2+sg*ang(xs(s0+u*cs*d)))*np.sqrt(np.cos(2*ang(xs(s0+u*cs*d))))/np.sin(2*ang(xs(s0+u*cs*d)))/abs(dm(e*xs(s0+u*cs*d)))
             for sg in (1, -1))/(2*np.pi)*d**3 for u in (-.24, -.1, 0, .13, .24)]
    return d, curv, az*cs**2, e54, e55, max(eb), mass, e59, e59n, min(c)*cs**3, dd*cs
print("arm x0      d     curvature a_z*c^2 (5.4)err (5.5)max 5.7(b)rel.err  int psi*d^2  (5.9)rel.err  (5.9) without N  c^3 d^3 min psi  c max|psi|d/P")
for a, x0 in [(0, .5), (0, .12), (1, .3), (2, .9), (3, .04), (1, .985)]:
    print("%d  %.3f  %.4f  %+.3f    %.3f   %.1e  %.3f    %.1e      %.1e     %.1e       %.1e         %.3f          %.2f" % ((a, x0)+test(a, x0)))
