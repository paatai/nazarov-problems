# Curated by Paata Ivanisvili
# Theorem 2 (d=3) with the polynomial of the paper: solve (8.3) for Lambda, form psi = D^{1/2} Lambda, and
# evaluate B(a,b)(u) from its definition on the circles C_u.
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.special import gamma, poch, factorial
d = 3; m = 0.5; w0 = 0.5
gam = [1.0]
for i in range(6): gam.append(gam[-1]*(2*i+1)/(2*i+d-1))
Dl = P.polymul([0, 1], P.polymul([1, -2, 1], [-0.8, 1]))
be = np.array([0]+[Dl[j]/(1-gam[j]) for j in range(1, 5)]); bb = np.array([0]+[gam[j]*Dl[j]/(1-gam[j]) for j in range(1, 5)])
k = np.array([be[j]/w0**j for j in range(5)])           # k(t)=beta(t/w0)
kbar = np.array([bb[j]/w0**j for j in range(5)])
dk = P.polyder(k)
delta = lambda r: P.polyval(r/w0, Dl)
gam_ = lambda r: m*P.polyval(r, dk)
print("sigma_3 =", P.polyval(1.0, P.polyder(be)), 184/25575, " beta-bar'(1) =", P.polyval(1.0, P.polyder(bb)))
# kappa(r,t) = hat kappa(r-t) with k(r-w)=sum c_j(r) w^j ; hat kappa = sum c_j (m)_j/(j-1)! w^{j-1}
fac = [0]+[poch(m, j)/factorial(j-1) for j in range(1, 5)]
derk = [P.polyder(k, j) if j else k for j in range(5)]
def kap_t(r, t):
    """d/dt kappa(r,t)"""
    w = r-t; s = 0
    for j in range(2, 5):
        cj = P.polyval(r, derk[j])*(-1)**j/factorial(j)
        s = s-cj*fac[j]*(j-1)*w**(j-2)
    return s
def kap(r, t):
    w = r-t; s = 0
    for j in range(1, 5):
        cj = P.polyval(r, derk[j])*(-1)**j/factorial(j)
        s = s+cj*fac[j]*w**(j-1)
    return s
print("kappa(r,r)+m k'(r) at r=.8:", kap(.8, .8)+m*P.polyval(.8, dk))
# graded mesh in s=r-w0
br = [2.2e-4]          # below w0+2.2e-4 the function varpi is smaller than 1e-17 and is replaced by 0
while br[-1] < 0.5: br.append(br[-1]*1.12)
br[-1] = 0.5; br = np.array(br)
nd = 12; gl, gw = np.polynomial.legendre.leggauss(nd)
R = np.concatenate([w0+a+(b-a)*(gl+1)/2 for a, b in zip(br[:-1], br[1:])]); n = len(R)
# integration matrix on panels (from left end of the panel to the nodes)
V = np.vander((gl+1)/2, nd, increasing=True); VI = np.array([[((x+1)/2)**(j+1)/(j+1) for j in range(nd)] for x in gl]); IM = VI@np.linalg.inv(V)
def cum(f):
    out = np.zeros(n); acc = 0
    for i, (a, b) in enumerate(zip(br[:-1], br[1:])):
        s = slice(i*nd, (i+1)*nd); out[s] = acc+(b-a)*IM@f[s]; acc += (b-a)*np.sum(gw/2*f[s])
    return out, acc
q = gam_(R)/delta(R)
c, tot = cum(q); logw = c-tot                     # log varpi = -int_r^1 gamma/delta
# g by Picard iteration for (8.5)
W = np.exp(logw); g = np.ones(n)
def volt(g):
    out = np.zeros(n)
    # int_{w0}^r d_t kappa(r,t) W(t) g(t) dt ; kernel is a polynomial in (r,t): expand by powers of (r-t)
    for i in range(n):
        p = i//nd; full = slice(0, p*nd)
        wts = np.concatenate([(b-a)*gw/2 for a, b in zip(br[:-1], br[1:])])
        val = np.sum(wts[full]*kap_t(R[i], R[full])*W[full]*g[full])
        a, b = br[p], br[p+1]; s = slice(p*nd, (p+1)*nd)
        t = w0+a+(R[i]-w0-a)*(gl+1)/2
        # interpolate W*g/W(R[i]) on the panel through the polynomial basis of log
        L = np.linalg.solve(V, logw[s]) if (p, 'L') not in cache else cache[(p, 'L')]; cache[(p, 'L')] = L
        gc = np.linalg.solve(V, g[s])
        x = (t-w0-a)/(b-a)
        lw = np.polynomial.polynomial.polyval(x, L); gv = np.polynomial.polynomial.polyval(x, gc)
        val2 = np.sum((R[i]-w0-a)*gw/2*kap_t(R[i], t)*np.exp(lw-logw[i])*gv)
        out[i] = (val/W[i] if W[i] > 1e-280 else 0)+val2
    return out/delta(R)
cache = {}
for it in range(60):
    gn = 1+cum(volt(g))[0]; e = np.max(np.abs(gn-g)); g = gn
    if e < 1e-14: break
print("Picard steps", it+1, "last change", e, " g(1) ~", g[-1])
Lam = W*g
I0 = volt(g)*delta(R)*W
Lam1 = (gam_(R)*Lam+I0)/delta(R)                    # Lambda'
print("Lambda at r-w0 =", [(f"{R[i]-w0:.4f}", f"{Lam[i]:.3e}") for i in range(0, n, 3*nd)])
def interp(vals, r):
    r = np.atleast_1d(r); out = np.zeros(r.shape); p = np.clip(np.searchsorted(br, r-w0, side='right')-1, 0, len(br)-2)
    for q_ in np.unique(p):
        mm = p == q_; a, b = br[q_], br[q_+1]; co = np.linalg.solve(V, vals[q_*nd:(q_+1)*nd]); out[mm] = P.polyval((r[mm]-w0-a)/(b-a), co)
    out[r <= w0+br[0]] = 0
    return out
# residual of the original equation: Delta(r/w0) Lambda' + int kappa Lambda' = 0
wts = np.concatenate([(b-a)*gw/2 for a, b in zip(br[:-1], br[1:])])
def quad(f, lo, hi):
    pts = [w0+b for b in br if lo < w0+b < hi]+[hi]; s = 0
    for a, b in zip(pts[:-1], pts[1:]):
        t = a+(b-a)*(gl+1)/2; s += np.sum(gw/2*(b-a)*f(t))
    return s
res = [delta(r)*interp(Lam1, r)[0]+quad(lambda t: kap(r, t)*interp(Lam1, t), w0, r) for r in (0.52, 0.55, 0.6, 0.75, 0.95)]
print("residual of the equation before (8.3):", ["%.1e" % x for x in res], " size of the first term:", ["%.1e" % (delta(r)*interp(Lam1, r)[0]) for r in (0.52, 0.55, 0.6, 0.75, 0.95)])
# psi = I^{1/2} Lambda'  (= D^{1/2} Lambda for flat Lambda); psi' by differentiating on panels
def half(vals, r):
    L = np.sqrt(r-w0); L0=np.sqrt(max(r-w0-br[0],0)); pts = sorted({0.0, L0} | {np.sqrt(r-w0-b) for b in br if 0 < b < r-w0}); s = 0
    for a, b in zip(pts[:-1], pts[1:]):
        x = a+(b-a)*(gl+1)/2; s += np.sum(gw/2*(b-a)*2*interp(vals, r-x*x))
    return s/gamma(.5)
psi = np.array([half(Lam1, r) for r in R])
DM = np.array([[j*((x+1)/2)**(j-1) if j else 0 for j in range(nd)] for x in gl])@np.linalg.inv(V)
psi1 = np.concatenate([DM@psi[i*nd:(i+1)*nd]/(b-a) for i, (a, b) in enumerate(zip(br[:-1], br[1:]))])
print("psi: max", np.max(np.abs(psi)), " psi(w0+):", psi[0])
# B(a,b)(u) from the definition: <theta,e> = sqrt(r) cos(f), d_u a = s alpha, d_u b = s b0'(<theta,e>), b0'(y)=2|y| psi'(y^2)
al = lambda y: P.polyval(y*y, k)
def Bval(r):
    s2 = 1-r
    # four equal arcs; on (0,f0) y^2 = r cos^2 f > w0 ; substitute t=y^2 on panels: f = arccos sqrt(t/r)
    f0 = np.arccos(np.sqrt((w0+br[0])/r))
    fb = sorted({0.0, f0} | {np.arccos(np.sqrt((w0+b)/r)) for b in br if 0 < b < r-w0})
    I1 = I2 = A1 = 0
    for a, b in zip(fb[:-1], fb[1:]):
        f = a+(b-a)*(gl+1)/2; w = gw/2*(b-a); y = np.sqrt(r)*np.cos(f); bp = 2*y*interp(psi1, y*y)
        I1 += np.sum(w*al(y)*bp); I2 += np.sum(w*bp); A1 += np.sum(w*np.abs(al(y)*bp))
    N = 400; ff = (np.arange(N)+.5)*2*np.pi/N; mean_al = np.mean(al(np.sqrt(r)*np.cos(ff)))
    return s2*4*(I1-mean_al*I2), s2*4*A1, s2*4*I2
for r in (0.505, 0.51, 0.52, 0.55, 0.6, 0.7, 0.8, 0.9, 0.97):
    v, a1, i2 = Bval(r)
    print(f" r=1-<u,e>^2={r:.3f}  B(a,b)(u)={v:+.2e}   int|d_u a d_u b|={a1:.3e}  int d_u b={i2:+.3e}")
