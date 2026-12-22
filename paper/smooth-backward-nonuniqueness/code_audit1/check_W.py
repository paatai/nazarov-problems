"""Lemma 4.4 and Subsection 4.5.
Part A: (4.10), (4.11), (4.13) for random probability measures m and random (xi,z).
Part B: W by the contour integral itself (contour through r_0, no use of (4.12)); (4.9), (W1), (W2), (W4)."""
import numpy as np
from math import lgamma
rng = np.random.default_rng(3)
de = np.pi/8; cp = 0.19

def gl(a, b, n):                                   # composite Gauss-Legendre
    x, w = np.polynomial.legendre.leggauss(16)
    e = np.linspace(a, b, n+1); h = np.diff(e)/2; c = (e[1:]+e[:-1])/2
    return (c[:, None]+h[:, None]*x).ravel(), (h[:, None]*w).ravel()

# ---------- Part A
g = lambda c: c*np.sin(de)+0.5*np.log(1-2*c*np.sin(de)+c*c)
c = 10**np.linspace(-6, 6, 200001)
gp = c*(np.cos(2*de)+c*np.sin(de))/(1-2*c*np.sin(de)+c*c)
print("A: inf g'(chi)/min(chi,1) = %.4f (paper: >= 0.19)" % (gp/np.minimum(c, 1)).min())
wd = np.inf; wc = 0; wj = [np.inf, 0]; wcur = 0; wX = 0
for trial in range(1500):
    k = rng.integers(1, 7)
    al = 10**(-rng.uniform(0, 6, k)) if trial % 2 else rng.uniform(0, 1, k)
    p = rng.dirichlet(np.ones(k)*rng.choice([.1, 1, 10]))
    vp = 2.8e-3*rng.uniform(0, 1); sp = rng.uniform()
    xi = vp*sp*np.exp(2j*np.pi*rng.uniform()); z = vp*(1-sp)*np.exp(2j*np.pi*rng.uniform())
    lg = lambda w: (al*w[..., None]-np.log1p(al*w[..., None]))/al**2
    def phi(w):                                    # stable for small alpha*w
        aw = al*w[..., None]; s = np.where(np.abs(aw) < 1e-3, w[..., None]**2*(0.5-aw/3+aw**2/4-aw**3/5), lg(w))
        return (p*s).sum(-1)
    Psi = lambda w: phi(w)+xi*(1+w)+1j*z*np.sqrt(1+w)
    dphi = lambda w: (p*w/(1+al*w)).sum()
    w = 0j
    for _ in range(60): w = w-(dphi(w)+xi+0.5j*z/np.sqrt(1+w))
    assert abs(w) <= 2*vp+1e-15
    wc = max(wc, abs(1j*np.sqrt(1+w)-1j)/(2*(abs(xi)+abs(z))))
    s = np.concatenate([-10**np.linspace(-3, 4, 400), 10**np.linspace(-3, 4, 400)])
    ws = 1j*s*np.exp(1j*de*np.sign(s))
    D = Psi(w+ws)-Psi(np.array(w))
    wd = min(wd, (-D.real/np.minimum(s*s, abs(s))).min())
    wX = max(wX, (abs(D-phi(ws))/np.minimum(s*s, abs(s))).max()/max(vp, 1e-12))
    for V0 in (1e3, 1e5):
        t, q = gl(0, 60, 60); J = 0
        for sg in (1, -1):
            dd = Psi(w+1j*sg*t/np.sqrt(V0)*np.exp(1j*de*sg))-Psi(np.array(w))
            J = J+(q*np.exp(V0*dd)*1j*np.exp(1j*de*sg)).sum()
        psi2 = (p/(1+al*w)**2).sum()-0.25j*z*(1+w)**-1.5
        wj = [min(wj[0], abs(J)), max(wj[1], abs(J))]
        if V0 == 1e5: wcur = max(wcur, abs(J-1j*np.sqrt(2*np.pi/psi2)))
print("A: 1500 random measures, varpi<=0.0028:  min -Re D/min(s^2,|s|) = %.4f,  max |Xi|/(varpi min(s^2,|s|)) = %.2f (paper: 17)" % (wd, wX))
print("A: max |d_z Sigma-i|/(2 varpi) = %.3f;  |J| in [%.3f, %.3f] for V0=1e3,1e5;  distance to the limit at V0=1e5: %.1e" % (wc, wj[0], wj[1], wcur))

# ---------- Part B
def sequence(name, n=200000):
    l = np.arange(1, n+1, dtype=float)
    lam = {"l^1.5": l**1.5, "l^1.2": l**1.2, "l(1+log(l)/4)^2": l*(1+np.log(l)/4)**2,       # lambda_l=M_l/M_{l-1}
           "steps": l*8.0**(0.4*np.floor(np.log2(l)/3+1e-9))}[name]
    return np.minimum(lam, lam[0]*l**1.5)
for name in ("l^1.2", "l^1.5", "l(1+log(l)/4)^2", "steps"):
    lam = sequence(name); cl = np.concatenate([[0], np.cumsum(np.log(lam))])
    def om(mu): k = np.searchsorted(lam, mu, side="right"); return k*np.log(mu)-cl[k]
    for kap in (0.25, 0.9):
        def L(sig):
            sig = np.atleast_1d(sig).astype(float); lo = np.zeros_like(sig); hi = np.full_like(sig, np.log(lam[-1]*0.98))
            for _ in range(60):
                m = (lo+hi)/2; ok = om(np.exp(m)) <= kap*sig/6; lo = np.where(ok, m, lo); hi = np.where(ok, hi, m)
            return np.exp(lo)
        umax = 2*(6/kap*om(lam[-1]*0.5))**2
        lu = np.linspace(np.log(2), np.log(umax), 6001); u = np.exp(lu); wt = np.gradient(lu)*u
        nu = 9*np.sqrt(u)/L(np.sqrt(u/2))*wt             # a positive (discrete) measure
        eta = kap/80
        for r0 in (1e4, 1e6):
            if r0 > umax/1e3: continue
            t0 = (nu/(r0+u)).sum(); V0 = (nu*(r0/(r0+u))**2).sum(); R = np.sqrt(r0)
            vr = eta*V0/r0; zmax = 7*R/V0
            sc = r0/np.sqrt(V0); t, q = gl(0, 60, 50)
            lm = np.concatenate([r0+1j*sc*t*np.exp(1j*de), r0-1j*sc*t*np.exp(-1j*de)])
            dl = np.concatenate([1j*np.exp(1j*de)*q, 1j*np.exp(-1j*de)*q])*sc/(2j*np.pi)
            Om = np.concatenate([(nu*np.log1p((x[:, None]-r0)/(u+r0))).sum(1) for x in np.array_split(lm, 20)])   # Omega(l)-Omega(r0)
            rt = np.sqrt(lm)
            def logW(tau, y):                      # log|W| up to a constant that depends on tau_0 only
                ex = (lm-r0)*(tau-t0)+(lm-r0)*t0+r0*(tau-t0)+1j*rt*y-Om
                m = ex.real.max(); v = (dl*np.exp(ex-m)).sum(); return m+np.log(abs(v))
            def cplx(rad): return rad*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())
            w49 = 0; w1 = 0; w2 = -np.inf
            for _ in range(250):
                tau = t0+vr*(np.exp(2j*np.pi*rng.uniform()) if _ % 2 else cplx(1))
                y, y2 = cplx(7), cplx(7)
                if _ % 3 == 0: y2 = y+cplx(1/R)
                d = logW(tau, y)-logW(tau, y2)+R*(y-y2).imag
                w49 = max(w49, abs(d)/(eta*R*abs(y-y2)))
                y = cplx(6); y2 = y+np.exp(2j*np.pi*rng.uniform())/R; w1 = max(w1, abs(logW(tau, y)-logW(tau, y2)))
                s = rng.uniform(1e-3, np.pi/3); x = np.pi/2+s; Y = lambda x: x+1j*kap*(1-np.cos(x))
                sg = rng.choice([-1, 1]); xf = np.pi-x
                w2 = max(w2, (logW(tau, Y(sg*x))-logW(tau, Y(sg*xf)))/(R*s))
            m = np.arange(0, 400); lgm = np.array([lgamma(i+1) for i in m])
            C4 = ((lgm-m*np.log(vr)-kap/6*R-cl[:400])/(m+1)).max()
            print("B: %-15s kappa=%.2f r0=%.0e V0=%.1e tau0=%.2e |z|<=%.1e | (4.9): max err/(eta sqrt(r0)|y-y'|)=%.2f (<=5) | (W1): %.2f (<=3) | (W2): %.3f (<=-kappa=%.2f) | (W4): log C=%.2f (paper %.2f)"
                  % (name, kap, r0, V0, t0, zmax, w49, w1, w2, -kap, C4, np.log(2*np.exp(kap/6)/eta)))
