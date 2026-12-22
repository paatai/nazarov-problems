# Independent numerical checks for the second audit of paper/boltzmann-shock-profiles (evidence only).
# (A) Lemma 2.1, 2.2; (B) exact lattice collisions: symmetry (3.3) and conservation; (C) Lemma 5.2 (production of |xi|)
# (D) Lemma 9.2 (kernel K_0); (E) (10.7), mean of K(t) over the angle; (F) (10.11), Povzner-type inequality with exponent 5/4
# (G) jump conditions, entropy, threshold T_+ = 2 T_-; (H) the lower bound (10.13) coefficient sums.
import numpy as np
from math import log, exp, sqrt, pi, gamma
from scipy.special import exp1
from scipy.integrate import quad
rng = np.random.default_rng(20261222)

def sphere(m):
    z = rng.uniform(-1, 1, m); p = rng.uniform(0, 2*pi, m); s = np.sqrt(1-z*z)
    return np.stack([z, s*np.cos(p), s*np.sin(p)], 1)      # first coordinate = xi

def post(v, w, s):
    g = np.linalg.norm(v-w, axis=1)[:, None]
    return (v+w)/2 + g*s/2, (v+w)/2 - g*s/2

print('(A) Lemma 2.1')
m = 400000; bad = 0
for _ in range(20):
    v = rng.normal(size=3)*rng.uniform(0.1, 3); w = rng.normal(size=3)*rng.uniform(0.1, 3) + np.array([rng.normal(), 0, 0])
    V = np.tile(v, (m, 1)); W = np.tile(w, (m, 1)); s = sphere(m); a, b = post(V, W, s)
    r = np.linalg.norm(v-w)/2; S = v@v + w@w
    e1 = np.mean(np.abs(a[:, 0])+np.abs(b[:, 0])); bad += e1 < r*(1-4e-3)
    for d in (0.05, 0.3):
        bad += np.mean(np.abs(a[:, 0]) < d) > d/r + 5e-3
        bad += np.mean(np.linalg.norm(a[:, 1:], axis=1) < d) > d/r + 5e-3
        bad += np.mean(np.linalg.norm(a, axis=1) < d) > 4*d*d/r**2 + 5e-3
    for q in (2, 3, 4, 6.5):
        lhs = np.mean(np.linalg.norm(a, axis=1)**q + np.linalg.norm(b, axis=1)**q); bad += lhs > 4/(q+2)*S**(q/2)*(1+6e-3)
print('   violations:', bad)

print('(A2) Lemma 2.2: sup over s, tau of LHS/(S^{s/2} K(tau))')
best = 0
for s_ in (2, 3, 5, 10):
    for tau in np.logspace(-4, 2, 25):
        t = np.concatenate([np.logspace(-9, 0, 4001)]); t = (t[1:]+t[:-1])/2; dt = np.diff(np.logspace(-9, 0, 4001))
        ws = np.maximum(t, np.minimum(1, 2*t*s_/tau)); f = ws**s_*np.exp(-tau*ws/(2*t))/t
        I = 2*np.sum(f*dt); K = (1+max(0, log(1/tau)))*exp(-tau/4); best = max(best, I/K)
print('   max ratio (finite, uniform in s): %.3f' % best)

print('(B) lattice collisions: symmetry and conservation, coarse lattice h = 0.25, N = 3, eta = 0.5')
h, N, eta = 0.25, 3.0, 0.5
pts = [(a, b) for a in np.arange(-N-h/2, N+h, h) for b in np.arange(0, N*N+h, h)
       if abs(a) >= eta+2*h and b-2*h >= (abs(a)+2*h)**2+eta**2 and b+2*h <= N*N]
P = np.array(pts); idx = {(round(a/h*2), round(b/h)): i for i, (a, b) in enumerate(pts)}
print('   lattice points:', len(P))
def ring(z, ang):   # z=(xi,e) arrays
    pr = np.sqrt(np.maximum(z[:, 1]-z[:, 0]**2, 0)); return np.stack([z[:, 0], pr*np.cos(ang), pr*np.sin(ang)], 1)
def rate(i, j, M=200000):
    z = rng.uniform(-h, h, (M, 2))/2; v = ring(P[i]+z, rng.uniform(0, 2*pi, M)); w = ring(P[j]-z, rng.uniform(0, 2*pi, M))
    a, b = post(v, w, sphere(M)); g = np.linalg.norm(v-w, axis=1); Z = P[i]+P[j]
    wp = np.stack([a[:, 0]-b[:, 0], (a**2).sum(1)-(b**2).sum(1)], 1)
    k = np.round(((Z+wp)/2-np.array([h/2, 0]))/h)*h+np.array([h/2, 0]); ks = Z-k
    cons = np.abs((v**2).sum(1)+(w**2).sum(1)-P[i, 1]-P[j, 1]).max()
    out = {}
    for a_, b_, gg in zip(k, ks, g):
        ka = (round(a_[0]/h*2), round(a_[1]/h)); kb = (round(b_[0]/h*2), round(b_[1]/h))
        if ka in idx and kb in idx: out[(idx[ka], idx[kb])] = out.get((idx[ka], idx[kb]), 0)+gg/M
    return out, cons
maxdev = 0; cmax = 0
for _ in range(6):
    i, j = rng.integers(0, len(P), 2); o, c = rate(i, j); cmax = max(cmax, c)
    if not o: continue
    (k, l), val = max(o.items(), key=lambda x: x[1]); o2, _ = rate(k, l); maxdev = max(maxdev, abs(o2.get((i, j), 0)-val)/val)
print('   energy error of the experiment: %.1e; relative deviation Gamma_ij^kl vs Gamma_kl^ij: %.3f (Monte Carlo)' % (cmax, maxdev))

print('(C) Lemma 5.2 on random states with P fixed: min of (production of |xi| + 3 rho P)/(rho m2), full kernel, no cut-off')
def prod_xi(F, z):
    i = rng.choice(len(F), 200000, p=F/F.sum()); j = rng.choice(len(F), 200000, p=F/F.sum())
    v = ring(z[i], rng.uniform(0, 2*pi, len(i))); w = ring(z[j], rng.uniform(0, 2*pi, len(i))); g = np.linalg.norm(v-w, axis=1)
    a, b = post(v, w, sphere(len(i))); return 0.5*F.sum()**2*np.mean(g*(abs(a[:, 0])+abs(b[:, 0])-abs(v[:, 0])-abs(w[:, 0])))
mn = 9
for _ in range(60):
    k = rng.integers(2, 40); xi = rng.normal(size=k)*10**rng.uniform(-3, 0.5, k); pr = 10**rng.uniform(-2, 2, k)
    z = np.stack([xi, xi**2+pr**2], 1); F = rng.exponential(size=k)*10**rng.uniform(-2, 0, k)
    rho = F.sum(); PP = (F*xi**2).sum(); m2 = (F*z[:, 1]).sum(); mn = min(mn, (prod_xi(F, z)+3*rho*PP)/(rho*m2))
print('   min = %.3f (positive: production controls rho*m2 up to C rho P)' % mn)

print('(D) Lemma 9.2: max over v,v_*,tau of g E[|xi|^{-1} e^{-tau|v|/(2|xi|)}]/K_0(tau)')
best = 0
for _ in range(400):
    v = rng.normal(size=3)*10**rng.uniform(-2, 1); w = rng.normal(size=3)*10**rng.uniform(-2, 1)
    if rng.random() < 0.3: w = v*np.array([1, -1, -1])*rng.uniform(0.9, 1.1)
    g = np.linalg.norm(v-w); c = (v+w)/2; r = g/2; t = c[0]+r*np.linspace(-1, 1, 20001)[1:-1]; rt = np.sqrt(np.maximum(r*r-(t-c[0])**2, 0))
    Vp = np.linalg.norm(c[1:])
    for tau in np.logspace(-3, 2, 12):
        ph = np.linspace(0, pi, 41); val = np.zeros(len(t))
        for p in ph: val += np.exp(-tau*np.sqrt(t**2+Vp**2+rt**2+2*Vp*rt*np.cos(p))/(2*np.abs(t)))
        val /= len(ph); I = np.sum(val/np.abs(t))*(t[1]-t[0]); best = max(best, I/((1+tau**-0.5)*exp(-tau/4)))
print('   max ratio = %.2f (bounded)' % best)

print('(E) (10.7): max of <K(t)>/(4^{2l} 4^{-m(1-gamma)} E_1(tau)(1+|log tau|+log(4^{m-l}/alpha))), l = 0, b = 1')
best = 0
for gam in (0.0, 0.5, 1.0):
    for al in (1/16, 1/64):
        for _ in range(150):
            m_ = rng.integers(0, 6); S = 4.0**(2*m_)*rng.uniform(1, 16); x = rng.uniform(0, 1); th = rng.uniform(0, pi, 2)
            e1, e2 = S*x, S*(1-x)
            if e1 < 1: continue
            v0 = np.array([sqrt(e1)*np.cos(th[0]), sqrt(e1)*np.sin(th[0]), 0]); w0r = sqrt(e2)*np.sin(th[1]); w0x = sqrt(e2)*np.cos(th[1])
            hl = 4*al
            for tau in (1e-3, 0.03, 0.3, 2, 8):
                At = 4*hl*tau; tot = 0; nph = 60
                for ph in (np.arange(nph)+0.5)*pi/nph:
                    w0 = np.array([w0x, w0r*np.cos(ph), w0r*np.sin(ph)]); g = np.linalg.norm(v0-w0); c0 = (v0[0]+w0x)/2
                    lo, hi = max(-2*hl, c0-g/2), min(2*hl, c0+g/2)
                    if hi <= lo: continue
                    tt = np.linspace(lo, hi, 2001)[1:]; tt = tt[np.abs(tt) > 1e-14]
                    tot += 32*g**gam*np.sum(np.exp(-At/(2*np.abs(tt)))/np.abs(tt))*(hi-lo)/2000/g
                den = 4.0**(-m_*(1-gam))*exp1(tau)*(1+abs(log(tau))+log(4.0**m_/al)); best = max(best, tot/nph/den)
print('   max ratio = %.1f (bounded; log factor needed near coinciding velocities)' % best)

print('(F) (10.11): max over |mu|<=1 of ((1+mu)/2)^{5/4}+((1-mu)/2)^{5/4}+0.15(1-|mu|)-1')
mu = np.linspace(-1, 1, 200001); print('   %.4f at mu = %.3f' % ((((1+mu)/2)**1.25+((1-mu)/2)**1.25+0.15*(1-abs(mu))-1).max(), mu[np.argmax(((1+mu)/2)**1.25+((1-mu)/2)**1.25+0.15*(1-abs(mu)))]))

print('(G) jump conditions, entropy flux, threshold')
for M in (1.05, 1.5, 1.938, 3.0, 10.0):
    T = 1.0; u = M*sqrt(5/3); a = u+T/u; up = 5*a/4-u; Tp = up*(a-up); ro = 1.0; rop = ro*u/up
    fl = lambda r, U, th: np.array([r*U, r*(U*U+th), r*U*(U*U+5*th)])
    H = ro*u*((log(ro)-1.5*log(T))-(log(rop)-1.5*log(Tp)))
    print('   M=%.3f: flux error %.1e, H_inf/j = %.4f, T+/T- = %.4f, formula %.4f, Delta/(jT-) = %.3f' % (M, abs(fl(ro, u, T)-fl(rop, up, Tp)).max(), H/(ro*u), Tp/T, (5*M*M-1)*(M*M+3)/(16*M*M), 3-T/u**2))

print('(H) Lemma 10.3, Step 3: sum_{p>=1} 4^{3/2-(q-3/2)p} <= 2*4^{3-q}, and second sum <= 2*4^{(q-2)(m-l)}')
for q in (3, 3.5, 5, 9): print('   q=%.1f: %.4f <= %.4f; %.4f <= 2' % (q, sum(4**(1.5-(q-1.5)*p) for p in range(1, 60)), 2*4**(3-q), sum(4**(-(q-1.5)*p) for p in range(0, 60))))
