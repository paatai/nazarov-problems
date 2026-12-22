# Curated by Paata Ivanisvili
# Floating-point tests of the hand-proved part (evidence only; no proof depends on them).  Own implementation.
import sys, math
import numpy as np
from scipy.special import eval_gegenbauer
from scipy.optimize import brentq
sys.argv = [sys.argv[0]]+sys.argv[1:]
src = open('verify_certs.py').read().replace('if __name__ == "__main__": main()', ''); exec(src)
rng = np.random.default_rng(11)

print("# Curated by Paata Ivanisvili")
print("1. Lemma 2.1: random concave g; V_flat(I) <= V <= V_sharp(I)")
def lemma21(n, trials=4000, N=2001):
    t = np.linspace(0, 1, N); w = np.ones(N); w[1:-1:2] = 4; w[2:-1:2] = 2; w /= 3*(N-1); worst = 9.
    for _ in range(trials):
        m = rng.integers(1, 5); sl = np.sort(rng.exponential(size=m)*rng.choice([.05, .5, 2.])); br = np.sort(rng.random(m)); br[0] *= rng.integers(0, 2)
        g = np.minimum.reduce([np.ones(N)]+[1-sl[i]*np.maximum(t-br[i], 0) for i in range(m)]); g = 1-(1-g)/max(1., 1-g[-1]) if g[-1] < 0 else g
        if np.any(np.diff(g, 2) > 1e-9): continue                       # concave only
        G = g**(n-1); I = w@G; V = w@(t*t*G)/I
        a = max(0., (n*I-1)/(n-1)); u = 1-a; lo = (a**3/3+u*(a*a/n+2*a*u/(n*(n+1))+2*u*u/(n*(n+1)*(n+2))))/I
        fs = lambda s: w@((1-s*t)**(n-1))-I; s = 0. if fs(0) <= 0 else 1. if fs(1) >= 0 else brentq(fs, 0, 1); G1 = (1-s*t)**(n-1); hi = w@(t*t*G1)/(w@G1)
        worst = min(worst, V-lo, hi-V)
    return worst
for n in (3, 6, 9): print("   n=%d: smallest slack %.1e" % (n, lemma21(n)))

print("2. (3.1)-(3.3) for random linear images of l_p balls (not isotropic, r = min h, R = max h from many directions)")
def pointwise(n, bodies=60, pts=25):
    w = [9., 9., 9.]
    for _ in range(bodies):
        p = rng.uniform(1.1, 9); ps = p/(p-1); A = np.eye(n)+.35*rng.normal(size=(n, n)); Ai = np.linalg.inv(A)
        h = lambda v: np.sum(abs(v@A)**ps, axis=-1)**(1/ps); rho = lambda v: np.sum(abs(v@Ai.T)**p, axis=-1)**(-1/p)
        V = rng.normal(size=(40000, n)); V /= np.linalg.norm(V, axis=1)[:, None]; H = h(V); r, R = rho(V).min(), H.max()
        for f, sgn in ((h, -1), (rho, 1)):                              # local improvement of r and R
            v = V[np.argmax(H)] if sgn == -1 else V[np.argmin(rho(V))]; st = .1
            for _i in range(300):
                u = v+st*rng.normal(size=(40, n)); u /= np.linalg.norm(u, axis=1)[:, None]; val = sgn*f(u); i = np.argmin(val)
                if val[i] < sgn*f(v): v = u[i]
                else: st *= .9
            if sgn == -1: R = max(R, f(v))
            else: r = min(r, f(v))
        for v in V[:pts]:
            Q, _q = np.linalg.qr(np.column_stack([v, rng.normal(size=(n, n-1))])); E = Q[:, 1:]; t = 1e-5
            gr = lambda F: np.array([(math.log(F(math.cos(t)*v+math.sin(t)*E[:, i]))-math.log(F(math.cos(t)*v-math.sin(t)*E[:, i])))/(2*math.sin(t)) for i in range(n-1)])
            a, b = gr(rho), gr(h); x, y = rho(v), h(v)
            w = [min(w[0], a@b-(1-x/y)), min(w[1], x*x/r**2-1-a@a), min(w[2], r*r/x+math.sqrt(max(0, (1-r*r/x**2)*(R*R-r*r)))-y)]
    return w
for n in (3, 6): print("   n=%d: smallest slack in (3.1), (3.2), (3.3): %.1e %.1e %.1e" % ((n,)+tuple(pointwise(n))))

print("3. E Psi >= 0 (part (i)) for symmetric bodies of revolution in isotropic position, b = R rho^{n-1}, all certificates of the file")
def quad(N): return np.polynomial.legendre.leggauss(N)
def body(n, F, N=1200):
    """F(z,s) = norm in the half plane (axis, radius); returns weights and rho,b and derivatives with respect to the angle on the isotropic, normalized body"""
    x, w = quad(N); al = (x+1)*math.pi/2; W = w*np.sin(al)**(n-2); W /= W.sum(); c, s = np.cos(al), np.sin(al)
    nrm = lambda a, k: F(np.cos(a)/k, np.sin(a))                          # axis stretched by the factor k
    def an(k): r = 1/nrm(al, k); return np.sum(W*r**(n+2)*(n*c*c-1))
    k = brentq(an, .05, 20); r = 1/nrm(al, k); m = np.sum(W*r**(n-1))**(1/(n-1)); rho = lambda a: 1/nrm(a, k)/m
    y, u = quad(400); th = (y+1)*math.pi/2; U = u*np.sin(th)**(n-3); U /= U.sum(); p = lambda T: rho(np.arccos(np.clip(T, -1, 1)))**(n-1)
    b = lambda a: p(np.sin(a)[:, None]*np.cos(th)[None, :])@U; e = 1e-4
    return al, W, rho(al), (rho(al+1e-6)-rho(al-1e-6))/2e-6, b(al), (b(al+e)-b(al-e))/(2*e)
def EPsi(C, B):
    n = C.n; al, W, r, r1, b, b1 = B; f = lambda z: float(Fraction(int(z.p), int(z.q))); E = lambda z: float(np.sum(W*z)); k = C.k
    g = [r**a-1 for a in C.a]; d = [a*r**(a-1)*r1 for a in C.a]; t = 0.
    for i in range(k):
        t += 2*f(C.sig[i])*E((b-1)*g[i])+2*f(C.tau[i])*E(b1*d[i])
        for j in range(k): t += f(C.T0[i][j])*E(g[i]*g[j])+f(C.T1[i][j])*E(d[i]*d[j])
    t += f(C.eta)*E((b-1)**2)-f(C.Z)*E(b1**2)
    for a, ka, o in C.om: t += f(o)*E((g[0]-f(a)*g[1]+f(ka))**2)
    hats = [((n-1)*E(np.maximum(f(x)-r, 0)/r)-E((r1/r)**2*(r < f(x)))) for x, _ in C.hat]
    return t+sum(f(w)*h for (_, w), h in zip(C.hat, hats)), min(hats) if hats else 0.
norms = {"l_1.3-sum": lambda z, s: (abs(z)**1.3+s**1.3)**(1/1.3), "l_1.7-sum": lambda z, s: (abs(z)**1.7+s**1.7)**(1/1.7), "l_4-sum": lambda z, s: (z**4+s**4)**.25, "l_20-sum": lambda z, s: (abs(z)**20+s**20)**.05,
         "ball with 2 caps cut": lambda z, s: np.maximum(np.hypot(z, s), abs(z)/.85), "ball in a cylinder": lambda z, s: np.maximum(np.hypot(z, s), s/.93),
         "1-norm + 2-norm": lambda z, s: .5*(abs(z)+s)+.5*np.hypot(z, s), "12-gon": lambda z, s: np.max([abs(z*math.cos(j*math.pi/6)+s*math.sin(j*math.pi/6)) for j in range(12)], axis=0),
         "wavy": lambda z, s: np.hypot(z, s)*(1+.012*np.cos(6*np.arctan2(s, z)))}
for fn in (sys.argv[1:] or ['../code_A2/certs_n6.txt']):
    certs = read(fn); n = certs[0].n; lo = 9.
    for name, F in norms.items():
        B = body(n, F); v = [EPsi(C, B) for C in certs]; e = [x[0] for x in v]; lo = min(lo, min(e))
        print("   n=%d %-22s rho in [%.3f,%.3f]: E Psi between %.2e and %.2e; smallest slack in Proposition 2: %.1e; E b - 1 = %.0e" % (n, name, B[2].min(), B[2].max(), min(e), max(e), min(x[1] for x in v), np.sum(B[1]*B[4])-1))
    print("   n=%d: smallest value of E Psi over %d certificates and %d bodies: %.2e" % (n, len(certs), len(norms), lo))

print("4. Proposition 2 with a fine quadrature (400000 points): (n-1)E[(t-rho)_+/rho] - E[y; rho<t], relative to the first term; equality is expected for the ball with two caps cut off, t <= radius")
def prop2(n, F, k, N=400000):
    al = (np.arange(N)+.5)*math.pi/N; W = np.sin(al)**(n-2); W /= W.sum(); rho = lambda a: 1/F(np.cos(a)/k, np.sin(a)); r = rho(al); d = (rho(al+1e-7)-rho(al-1e-7))/2e-7; out = []
    for t in np.quantile(r, [.02, .1, .3, .6, .9]):
        a = (n-1)*np.sum(W*np.maximum(t-r, 0)/r); b = np.sum(W*(d/r)**2*(r < t)); out.append((a-b)/max(a, 1e-12))
    return out
for n in (3, 6, 9):
    for name in ("l_20-sum", "ball with 2 caps cut", "12-gon", "ball in a cylinder", "l_1.3-sum"): print("   n=%d %-22s" % (n, name), " ".join("%8.1e" % x for x in prop2(n, norms[name], 1.0)))

print("5. (2.1) with all constants on real bodies: for every direction u, with c(u) = h(u) R(rho^{n-1})(u) and I = kappa_n v0/(2 kappa_{n-1} c(u)):  V_flat(I) <= tau^2/h(u)^2 <= V_sharp(I)")
from math import gamma, pi
kapf = lambda m: pi**(m/2)/gamma(m/2+1)
for n in (3, 6, 8):
    lo = hi = 9.; ident = 0.
    for name, F in norms.items():
        al, W, r, r1, b, b1 = body(n, F); E = lambda z: float(np.sum(W*z)); v0 = E(r**n); w = E(r**(n+2))/v0**3-1; tau2 = (1+w)*v0*v0/(n+2)
        c, s = np.cos(al), np.sin(al); X = r[:, None]*(c[:, None]*c[None, :]+s[:, None]*s[None, :]); h = X.max(0)      # sup over the profile curve
        ident = max(ident, abs(n*E(r**(n+2)*c*c)/((n+2)*v0)-tau2))
        for i in range(0, len(al), 37):
            I = kapf(n)*v0/(2*kapf(n-1)*h[i]*b[i]); a = max(0., (n*I-1)/(n-1)); u = 1-a; vf = (a**3/3+u*(a*a/n+2*a*u/(n*(n+1))+2*u*u/(n*(n+1)*(n+2))))/I
            g = lambda q: sum(q**k for k in range(n))/n-I; q = 0. if g(0) >= 0 else brentq(g, 0, 1); vs = sum(q**k*math.comb(n-1, k)*math.factorial(k+2)*math.factorial(n-1-k)/math.factorial(n+2) for k in range(n))/I
            V = tau2/h[i]**2; lo = min(lo, (V-vf)/V); hi = min(hi, (vs-V)/V)
    print("   n=%d: smallest relative slack below %.1e, above %.1e; largest error in tau^2 = (1+w) v0^2/(n+2): %.0e" % (n, lo, hi, ident))
