# Curated by Paata Ivanisvili
# Paper audit of "Shock profiles of the Boltzmann equation at every Mach number": tests of single estimates.
# Samples only; no proof uses them. Numbers in brackets: the claim in the paper.
import numpy as np
from scipy.special import exp1
from scipy.integrate import quad
rng = np.random.default_rng(183)
def unit(n): x = rng.normal(size=(n, 3)); return x/np.linalg.norm(x, axis=1)[:, None]
def pairs(n, spread=6):
    v = unit(n)*np.exp(rng.uniform(-spread, spread, n))[:, None]; w = unit(n)*np.exp(rng.uniform(-spread, spread, n))[:, None]
    k = rng.random(n) < .3; w[k] = v[k]+unit(k.sum())*np.exp(rng.uniform(-spread, spread, k.sum()))[:, None]     # close pairs
    k = rng.random(n) < .2; w[k] = -v[k]+unit(k.sum())*np.exp(rng.uniform(-spread, spread, k.sum()))[:, None]; return v, w
M = 20000
def coll(v, w, m=M):
    s = unit(m); V = (v+w)/2; g = np.linalg.norm(v-w); return V+g/2*s, V-g/2*s, g

# ---- Lemma 2.1 (iii),(v), Lemma 2.2, Lemma 9.2
v, w = pairs(400); worst = {'ii': 9., 'v3': 0., 'v4': 0.}
for a, b in zip(v, w):
    p, q, g = coll(a, b); S = a@a+b@b
    worst['ii'] = min(worst['ii'], np.mean(abs(p[:, 0])+abs(q[:, 0]))/(g/2))
    for s in (3, 4): worst['v%d' % s] = max(worst['v%d' % s], np.mean(np.linalg.norm(p, axis=1)**s+np.linalg.norm(q, axis=1)**s)/S**(s/2)*(s+2)/4)
print('Lemma 2.1: (ii) min E(|xi\'|+|xi*\'|)/r = %.3f [>=1 up to sampling]; (v) max ratio to 4/(s+2) S^(s/2): s=3 %.3f, s=4 %.3f [<=1]' % (worst['ii'], worst['v3'], worst['v4']))
def lem22(s, tau):
    f = lambda t: np.max(ww[ww >= t]**s*np.exp(-tau*ww[ww >= t]/(2*t)))/t if (ww >= t).any() else 0
    ww = np.linspace(1e-6, 1, 4001); ts = np.exp(np.linspace(-14, -1e-9, 1500)); y = np.array([f(t) for t in ts]); return 2*np.trapezoid(y*ts, np.log(ts))/((1+max(np.log(1/tau), 0))*np.exp(-tau/4))
print('Lemma 2.2: sup over tau of integral/K(tau): s=2 %.2f, s=5 %.2f, s=20 %.2f [bounded, not increasing in s]' % tuple(max(lem22(s, t) for t in np.exp(np.linspace(-6, 4, 21))) for s in (2, 5, 20)))
def ring_density(vp, wp, m, r, tau):
    # g E[ |xi'|^-1 exp(-tau|v'|/(2|xi'|)) ] by quadrature in t=xi' and the azimuth
    t = m-r+2*r*(np.arange(4000)+.5)/4000; rt = np.sqrt(np.maximum(r*r-(t-m)**2, 0)); ph = 2*np.pi*(np.arange(64)+.5)/64
    d = np.sqrt((vp+rt[:, None]*np.cos(ph))**2+(rt[:, None]*np.sin(ph))**2+t[:, None]**2); return np.mean(np.exp(-tau*d/(2*abs(t)[:, None]))/abs(t)[:, None])*2*r
w92 = 0
for _ in range(3000):
    r = np.exp(rng.uniform(-3, 3)); m = r*rng.uniform(-3, 3); vp = r*np.exp(rng.uniform(-6, 2)); tau = np.exp(rng.uniform(-9, 3)); w92 = max(w92, ring_density(vp, 0, m, r, tau)/((1+tau**-.5)*np.exp(-tau/4)))
print('Lemma 9.2: sup of ratio to K_0(tau) = %.2f [bounded]' % w92)

# ---- production of |xi|, part (i) of the proof of Lemma 5.2, without cut-off
t1 = min(((np.mean(abs(coll(a, b)[0][:, 0])+abs(coll(a, b)[1][:, 0]))-abs(a[0])-abs(b[0]))*np.linalg.norm(a-b)-np.sum((a-b)**2)/4)/(a[0]**2+b[0]**2) for a, b in zip(v, w))
print('(i) in Lemma 5.2: min of [production - g^2/4]/(xi^2+xi*^2) = %.2f [bounded below]' % t1)

# ---- Section 11, free paths of a shell: mean over the angle for gamma<1
def Kbar(gam, tau, h, z, zs, ph=np.linspace(-np.pi, np.pi, 2001)):
    g = np.sqrt((z[0]-zs[0])**2+z[1]**2+zs[1]**2-2*z[1]*zs[1]*np.cos(ph))+1e-300
    return np.mean(g**gam*np.minimum(2*exp1(tau)/g, (1+tau)*np.exp(-tau)/(2*h*tau)))
q = 0
for _ in range(20000):
    gam = rng.choice([0, .3, .7, 1]); al = np.exp(rng.uniform(-6, np.log(1/16))); tau = np.exp(rng.uniform(-6, 2.5)); ml = rng.integers(0, 5); l = 0; m = ml
    S = 4.**(2*m)*rng.uniform(1, 16); a = rng.random(); e1, e2 = S*a, S*(1-a); x1, x2 = np.sqrt(e1)*rng.uniform(-1, 1), np.sqrt(e2)*rng.uniform(-1, 1); z, zs = (x1, np.sqrt(e1-x1**2)), (x2, np.sqrt(e2-x2**2))
    if max(z[1], zs[1]) < .1*4.**m: continue
    q = max(q, Kbar(gam, tau, 4*al, z, zs)/(4.**(-m*(1-gam))*exp1(tau)*(1+abs(np.log(tau))+np.log(4.**m/al))))
print('Section 11, mean over the angle: sup of ratio = %.1f [bounded]' % q)

# ---- Lemma 10.4: constants of the L2 and Linfty bounds; Jacobians
print('Lemma 10.4: (1/2)int sin(th) sin(th/2)^(-3/2) = %.3f; int 4 s^(-1/2)(1-s^2)^(-3/4) ds = %.3f [finite]' % (quad(lambda t: .5*np.sin(t)*np.sin(t/2)**-1.5, 0, np.pi)[0], quad(lambda s: 4*s**-.5*(1-s*s)**-.75, 0, 1)[0]))
sig = unit(1)[0]; v0 = rng.normal(size=3)
def Jac(sgn, vs, h=1e-5):
    F = lambda x: (v0+x)/2+sgn*np.linalg.norm(v0-x)/2*sig
    return abs(np.linalg.det(np.array([(F(vs+h*e)-F(vs-h*e))/(2*h) for e in np.eye(3)]).T))
for sgn in (1, -1):
    vs = rng.normal(size=3); k = (v0-vs)/np.linalg.norm(v0-vs); print('  Jacobian of v*->v%s: %.6f, formula %.6f' % ("'" if sgn > 0 else "*'", Jac(sgn, vs), (1-sgn*sig@k)/8))

# ---- Lemma 10.6: the sphere identity for the Fourier transform, on Gaussians g1=g2=exp(-|v|^2/2) with the factor |v-v*|
#  FT of Q+ at zeta against the mean over sigma of Phi(zeta+,zeta-): both sides by Monte Carlo
n = 400000; a, b = rng.normal(size=(n, 3)), rng.normal(size=(n, 3)); g = np.linalg.norm(a-b, axis=1); s = unit(n); z = np.array([.7, -.4, .5])
lhs = np.mean(g*np.exp(-1j*(((a+b)/2+g[:, None]/2*s)@z))); zp, zm = (z+np.linalg.norm(z)*s)/2, (z-np.linalg.norm(z)*s)/2
rhs = np.mean(g*np.exp(-1j*((zp*a).sum(1)+(zm*b).sum(1)))); print('Lemma 10.6: %.4f%+.4fi against %.4f%+.4fi; |zeta+ . zeta-| max %.1e' % (lhs.real, lhs.imag, rhs.real, rhs.imag, abs((zp*zm).sum(1)).max()))

# ---- jump conditions, entropy, threshold
for Mach in (1.01, 1.5, 1.9389, 3, 10, 100):
    u, T = Mach*np.sqrt(5/3), 1.; rho = 1.; a = u+T/u; up = 1.25*a-u; Tp = up*(a-up); r = Tp/T; H = (np.log(rho)-1.5*np.log(T))-(np.log(u/up)-1.5*np.log(Tp))
    print('  Mach %7.4f: T+/T- = %9.4f, formula %9.4f; H_inf/j = %.5f [>0]; E j/P^2 = %.4f; a^2/u_-^2 = %.3f [<=2.56]' % (Mach, r, (5*Mach**2-1)*(Mach**2+3)/16/Mach**2, H, (u*u+5*T)/a**2, a*a/u/u))
print('threshold sqrt((9+4 sqrt 6)/5) = %.5f' % np.sqrt((9+4*np.sqrt(6))/5))
