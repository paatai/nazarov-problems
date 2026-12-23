# Curated by Paata Ivanisvili
# Small numerical checks for the paper audit 1 (formulas and constants; no proof depends on them).
import math, itertools
import mpmath as mp
import numpy as np
mp.mp.dps = 25

def p(m, nu, th):
    return mp.sin(th)**m * mp.hyp2f1(m-nu, m+nu+1, m+1, mp.sin(th/2)**2)

def dp(m, nu, th):
    return mp.diff(lambda t: p(m, nu, t), th)

def root(m, j, g):
    """nu_{m,j}(gamma), followed from gamma=pi/2 in small steps."""
    nu = mp.mpf(m+2*j+1)
    steps = max(4, int(abs(g-mp.pi/2)*(nu+1)*4)+1)
    for i in range(1, steps+1):
        th = mp.pi/2+(g-mp.pi/2)*i/steps
        nu = mp.findroot(lambda x: p(m, x, th), nu)
    return nu

print("1. (C1): value at pi/2, derivative formula, identity of Remark 9.3")
for m, j in [(0, 0), (0, 3), (1, 0), (3, 1), (7, 0)]:
    for g in [mp.pi/2, mp.pi/2-mp.mpf('0.15'), mp.pi/2+mp.mpf('0.15')]:
        nu = root(m, j, g)
        h = mp.mpf('1e-6')
        fd = (root(m, j, g+h)-root(m, j, g-h))/(2*h)
        I = mp.quad(lambda t: p(m, nu, t)**2*mp.sin(t), [0, g/2, g])
        I2 = mp.quad(lambda t: p(m, nu, t)**2*mp.sin(t)*mp.cos(t), [0, g/2, g])
        d = dp(m, nu, g)
        f = -mp.sin(g)*d**2/((2*nu+1)*I)
        ident = mp.sin(g)**2*d**2/(2*nu*(nu+1)*I2)-1
        print(m, j, mp.nstr(g-mp.pi/2, 3), "nu=", mp.nstr(nu, 8), "nu'(fd)/formula-1=", mp.nstr(fd/f-1, 2), "identity:", mp.nstr(ident, 2))

print("2. Lemma 2.2: smallest j (up to 40) from which the order is exchanged")
for dl in ['0.2', '0.1', '0.05']:
    dl = mp.mpf(dl)
    ja = [j for j in range(0, 41) if root(0, j, mp.pi/2-dl) > root(2*j+1, 0, mp.pi/2-dl)]
    jb = [j for j in range(0, 41) if root(2*j+1, 0, mp.pi/2+dl) > root(0, j+1, mp.pi/2+dl)]
    print("delta", mp.nstr(dl, 3), "(a) from", ja[0] if ja else None, "contiguous", ja == list(range(ja[0], 41)) if ja else None,
          " (b) from", jb[0] if jb else None, "contiguous", jb == list(range(jb[0], 41)) if jb else None)

print("3. Lemma 6.4: the five multiplier bounds (4, 2, 1/2, 1, 4), maxima over a grid")
M = np.zeros(5)
xi = np.concatenate([np.linspace(0, 5, 501), np.logspace(0.7, 5, 400)])
for d in range(2, 8):
    for k in list(range(1, 30))+[100, 1000]:
        kap = k+0.5
        for n in list(range(1, 60))+[k-1, k, k+1, 5*k]:
            if n < 1: continue
            K = np.abs((1j*xi+kap-n)*(1j*xi+kap+n+d-2))
            v = [np.max(np.abs(1j*xi+kap+d-2)/K), np.max(math.sqrt(n*(n+d-2))/K), np.max(xi/K), np.max(1/K), np.max((2*kap+d-2)/K)]
            M = np.maximum(M, v)
print("maxima", np.round(M, 4))

print("4. (7.4) for the weight: largest value of phi''(nu,nu)+phi''(xi,xi) divided by kappa (must be <= -1)")
rng = np.random.default_rng(1)
for c in [1.0, 0.3]:
    kap = c*c/576; kp = kap/8
    for d in [2, 3, 5]:
        eps = 1e-3*math.sqrt(kap)      # epsilon small depending on kappa
        worst = -1e9
        for _ in range(4000):
            X = rng.uniform(0.9, 1.1)
            x = np.zeros(d); u = rng.normal(size=d-1); u /= np.linalg.norm(u)
            x[:-1] = u*eps*rng.uniform(0, 1); x[-1] = X+rng.uniform(-1/8, 1/8)
            r = np.linalg.norm(x); e = x/r
            grad = x/r**2; grad[:-1] -= 2*kap*x[:-1]; grad[-1] += 2*kp*(x[-1]-X)
            Hs = (np.eye(d)-2*np.outer(e, e))/r**2
            Hs[range(d-1), range(d-1)] -= 2*kap
            Hs[-1, -1] += 2*kp
            nu = grad/np.linalg.norm(grad)
            Q, _ = np.linalg.qr(np.column_stack([nu, rng.normal(size=(d, d-1))]))
            B = Q[:, 1:]
            lam = np.linalg.eigvalsh(B.T@Hs@B)[-1]
            worst = max(worst, (nu@Hs@nu+lam)/kap)
        print("c", c, "d", d, "worst", round(worst, 4))
