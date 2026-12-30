# Curated by Paata Ivanisvili
# N121, audit 1: numerical test of all identities of Part II (Lemma II.1, (2.7)-(2.9), A1, A2, Step 1, (2.10), (2.11), dZ/dtau, rho>=0, II.7, J6).
import numpy as np, math
from scipy.integrate import quad
from scipy.optimize import brentq
rng = np.random.default_rng(5); mx = {}
def up(n, v): mx[n] = max(mx.get(n, -9e9), v)
for _ in range(400):                                     # Lemma II.1 on random polygons
    n = rng.integers(3, 9); th = np.sort(rng.uniform(0, 2*np.pi, n)); U = np.stack([np.sin(th), np.cos(th)])
    from scipy.optimize import nnls
    l0 = rng.random(n); sol, r = nnls(np.r_[U*50, np.eye(n)], np.r_[0, 0, l0]); 
    if np.linalg.norm(U @ sol) > 1e-3: continue
    A = U; l = sol-A.T @ np.linalg.solve(A @ A.T, A @ sol)
    if l.min() < 0: continue
    T = np.stack([np.cos(th), -np.sin(th)], 1); V = np.r_[[[0, 0]], np.cumsum(l[:, None]*T, 0)]; L = l.sum(); b = (l*(V[:-1, 1]+V[1:, 1])/2).sum()/L
    g = np.diff(np.r_[th, th[0]+2*np.pi]); s = (g*V[1:, 1]).sum()/(2*np.pi)
    J = L*(b-s); N = np.cumsum(l); tot = 0
    for i in range(n):
        a, c = th[i], th[i]+g[i]; tot += quad(lambda t: (N[i]-L*t/(2*np.pi))**2*math.cos(t), a, c, epsabs=1e-12)[0]
    up('Lemma II.1', abs(J+tot/2))
for _ in range(3000):                                    # right hand part of Delta
    chi = rng.uniform(.05, 3.0); t = (chi-math.sin(chi))/(1-math.cos(chi)); eps = rng.uniform(0, min(math.atan(t), chi)); q = math.pi/2+eps-chi
    if not -math.pi/2 < q < math.pi/2: continue
    p = math.pi/2-eps; b = math.sin(chi-eps)*(t*math.cos(eps)-math.sin(eps)); B = -b
    D = lambda x: x*math.sin(q+x)+math.cos(q+x)-math.cos(q)+B*(1-math.cos(x))/math.cos(q)
    up('(2.8)', abs(D(chi))); R = quad(D, 0, chi)[0]
    A1 = 2*(1-math.cos(chi))-chi*math.sin(chi)-t*(chi-math.sin(chi)); A2 = chi*(2+math.cos(chi))-3*math.sin(chi)
    up('R1=A1cos+A2sin', abs(R-A1*math.cos(eps)-A2*math.sin(eps)))
    l1 = 2*(chi+b*(math.tan(p)+math.tan(q))); up('l1 cos p', abs(l1*math.cos(p)-(2*(chi-math.sin(chi))*math.sin(eps)+2*t*math.sin(chi)*math.cos(eps))))
    if chi >= 1.6: up('violation of X1cos+X2sin>1 for chi>=1.6', 1-((2*t*math.sin(chi)-math.cos(chi))*math.cos(eps)+(2*chi-3*math.sin(chi))*math.sin(eps)))
    else: up('R1-0.2', R-.2)
k = lambda s: s*math.sin(s)+math.cos(s)
for _ in range(20000):                                   # Section II.6
    a, c = np.sort(rng.uniform(-math.pi/2, math.pi/2, 2)); B = rng.exponential(1); d = c-a; pb = (a+c)/2; sg = d-math.sin(d)
    if d < 1e-3: continue
    kap = lambda x: x+B*math.tan(x); n = (k(c)-k(a))/(math.sin(c)-math.sin(a))+B*math.tan(pb); l1, l2 = 2*(n-kap(a)), 2*(kap(c)-n); H = 2*l1*l2/(l1+l2)
    up('Step 1 violation', (sg-H*math.sin(d/2)**2)/d**3); up('rho<0', .5*sg/math.tan(d/2)-2*math.sin(d/2)**2)
for _ in range(300):                                     # (2.10), (2.11), dZ/dtau by finite differences
    a, c = np.sort(rng.uniform(-1.3, 1.3, 2)); 
    if c-a < .2: continue
    l1, l2 = rng.uniform(.3, 3, 2); n = rng.normal(); w = l1*np.array([math.sin(a), math.cos(a)])+l2*np.array([math.sin(c), math.cos(c)])
    def pos(tau):
        x = np.array([a, c]); L1, L2 = l1+tau, l2-tau
        for _ in range(40):
            F = L1*np.array([math.sin(x[0]), math.cos(x[0])])+L2*np.array([math.sin(x[1]), math.cos(x[1])])-w; Jm = np.array([[L1*math.cos(x[0]), L2*math.cos(x[1])], [-L1*math.sin(x[0]), -L2*math.sin(x[1])]]); x = x-np.linalg.solve(Jm, F)
        return x
    def J(tau):
        x = pos(tau); n0 = n-l1; I = lambda m, u, v: quad(lambda s: (m-s)**2*math.cos(s), u, v, epsabs=1e-13)[0]
        return .5*(I(n0, -math.pi/2, x[0])+I(n0+l1+tau, x[0], x[1])+I(n+l2, x[1], math.pi/2))
    def Z(tau):
        x = pos(tau); d = x[1]-x[0]; return .5*((l1+tau)*math.cos(x[0])-(l2-tau)*math.cos(x[1]))*math.sin(d/2)-(d-math.sin(d))*math.sin(sum(x)/2)
    e = 1e-4; d = c-a; up('(2.11)', abs((J(e)-J(-e))/(2*e)-Z(0)/math.cos(d/2))); xp = (pos(e)-pos(-e))/(2*e); up('(2.10)', max(abs(l1*xp[0]-math.tan(d/2)), abs(l2*xp[1]-math.tan(d/2))))
    pb = (a+c)/2; sg = d-math.sin(d); H = 2*l1*l2/(l1+l2); dp = math.tan(d/2)*(l1-l2)/(l1*l2); x = .5*(l1*math.cos(a)-l2*math.cos(c))
    dZ = math.cos(pb)*math.tan(d/2)+.5*x*math.cos(d/2)*dp-2*math.sin(d/2)**2*math.sin(pb)*dp-sg*math.cos(pb)*math.tan(d/2)/H; up('dZ/dtau (general form)', abs((Z(e)-Z(-e))/(2*e)-dZ))
for a, v in mx.items(): print(f'{a:45s} max {v:.2e}')
p6 = brentq(lambda p: p+2*math.sin(p)+math.cos(p)*math.log((1+math.sin(p))/math.cos(p))-math.pi, .5, 1.2); J6 = (2-math.cos(p6))*(math.pi-p6)-3*math.sin(p6)
B = math.cos(p6); l = 2*(math.pi-p6-math.sin(p6)); M = lambda t: B*math.tan(t) if abs(t) <= p6 else (B*math.tan(p6)-(t-p6) if t > 0 else -B*math.tan(p6)-(t+p6))
print('J6 formula', J6, ' -1/2 int M^2 cos =', -.5*sum(quad(lambda t: M(t)**2*math.cos(t), u, v, epsabs=1e-13)[0] for u, v in ((-math.pi, -p6), (-p6, p6), (p6, math.pi))))
