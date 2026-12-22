# Curated by Paata Ivanisvili
# Own numerical checks of constructor_A.md (mpmath, 40 digits; v from the constraints, not from the formulas of the file):
# (1) Lemma 3.1: derivative of e^{2 mu(T)} cost^2 in arbitrary real directions nu (new atoms, negative parts);  (2) Proposition 4 for arbitrary measures;
# (3) the kernel formula for |D| and the bathtub inequality of Corollary 5(ii) for random polynomials with a maximum at a given point;  (4) numbers quoted in Sections 4 and 5;
# (5) the constants in Corollary 3 (ii), (iii) by quadrature.
import mpmath as mp, random
mp.mp.dps = 40; random.seed(11)
def moms(w, x, N): return [mp.fsum(a*mp.expjpi(-2*q*b) for a, b in zip(w, x)) for q in range(N+1)]
def delta(c, N):
    d = [mp.mpc(1)]
    for k in range(1, N+1): d.append(-mp.mpf(2)/k*mp.fsum(q*c[q]*d[k-q] for q in range(1, k+1)))
    return d
def minim(d, K):
    n = len(K); m = max(K); A = mp.matrix(n, m); b = mp.matrix(n, 1)
    for r, k in enumerate(K):
        b[r] = -d[k]
        for i in range(1, k+1): A[r, i-1] = d[k-i]
    return [mp.mpc(1)]+list(A.H*mp.lu_solve(A*A.H, b))
n2 = lambda v: mp.fsum(abs(t)**2 for t in v)
val = lambda f, x: mp.fsum(a*mp.expjpi(2*i*x) for i, a in enumerate(f))
def absD(v, x):                                                                       # (|D| |v|^2)(e(x)) from the Fourier coefficients of |v|^2
    N = len(v)-1; r = [mp.fsum(v[q+i]*mp.conj(v[q]) for q in range(N+1-i)) for i in range(N+1)]; return 2*mp.fsum(i*(r[i]*mp.expjpi(2*i*x)).real for i in range(1, N+1))
e1 = e2 = 0
for _ in range(60):
    J = random.randint(1, 5); w = [mp.mpf(random.expovariate(1))*mp.mpf(10)**random.uniform(-1, .6) for _ in range(J)]; x = [mp.mpf(random.random()) for _ in range(J)]; n = random.randint(1, 4); K = sorted(random.sample(range(1, 13), n)); N = K[-1]; M = mp.fsum(w)
    nu = [mp.mpf(random.gauss(0, 1)) for _ in range(J+2)]; y = x+[mp.mpf(random.random()), mp.mpf(random.random())]; h = mp.mpf(10)**-13; W = w+[mp.mpf(0)]*2
    F = lambda s: mp.e**(2*(M+s*mp.fsum(nu)))*n2(minim(delta(moms([a+s*b for a, b in zip(W, nu)], y, N), N), K)); v = minim(delta(moms(w, x, N), N), K)
    r = 2*mp.e**(2*M)*mp.fsum(b*abs(val(v, t))**2 for b, t in zip(nu, y)); e1 = max(e1, abs((F(h)-F(-h))/(2*h)-r)/(1+abs(r)))
    L = mp.fsum(a*absD(v, t) for a, t in zip(w, x)); R = mp.fsum(q*abs(t)**2 for q, t in enumerate(v)); e2 = max(e2, abs(L-R)/(1+R))
print('(1) derivative of e^{2 mu(T)} cost^2 in real directions: rel. error', mp.nstr(e1, 3), '; (2) int |D||v|^2 dmu = sum q|v(q)|^2: rel. error', mp.nstr(e2, 3))
import numpy as np
rng = np.random.default_rng(3); worst = 9; ek = 0
for _ in range(300):
    N = int(rng.integers(1, 12)); G = 4096; s = 2*np.pi*(np.arange(G)+.5)/G; v = rng.normal(size=N+1)+1j*rng.normal(size=N+1); v *= np.exp(-rng.uniform(0, .5)*np.arange(N+1)); g = lambda t: abs(np.exp(1j*np.outer(t, np.arange(N+1)))@v)**2
    t = np.linspace(0, 2*np.pi, 20001); t0 = t[g(t).argmax()]
    for z in range(6): h = 1e-4/2**z; a, b, c = g(np.array([t0-h, t0, t0+h])); t0 = t0+h*(a-c)/(2*(a-2*b+c)) if abs(a-2*b+c) > 1e-14 else t0
    V2 = g(np.array([t0]))[0]; I = ((V2-g(t0+s))/(2*np.sin(s/2)**2)).mean(); r = [np.vdot(v[:N+1-i], v[i:]) for i in range(N+1)]; D = 2*sum(i*(r[i]*np.exp(1j*i*t0)).real for i in range(1, N+1)); ek = max(ek, abs(I-D)/D)
    eta = (abs(v)**2).sum()/V2; worst = min(worst, I/(V2/np.pi/np.tan(np.pi*eta/2)))
print('(3) |D| as an integral at a maximum: rel. error %.1e; int (V^2-g)w dm / ((V^2/pi) cot(pi eta/2)) >= %.4f (must be >= 1)' % (ek, worst))
def E(M, n): return [t.real for t in delta([-mp.mpf(M)]*(n+1), n)]
e = E(5, 400); print('(4) U = Lambda^2/D^2 for M = 5, n = 400:', mp.nstr(sum(e)**2/sum(t*t for t in e), 6), ', (2n/M)^(1/2) =', mp.nstr(mp.sqrt(160), 6), '; D(1.0275,4) =', mp.nstr(mp.sqrt(sum(t*t for t in E('1.0275', 4))), 8))
w = [mp.mpf(t) for t in ('0.3513', '0.2839', '0.0185', '0.0429', '0.0106', '0.2929')]; s = sum(w); w = [t/s*mp.mpf('1.0275') for t in w]; x = [mp.mpf(t) for t in ('0.62066', '0.95487', '0.96006', '0.96457', '0.75003', '0.2908')]; print('    cost of the measure of [S5b, Section 5, item 3]:', mp.nstr(mp.sqrt(n2(minim(delta(moms(w, x, 12), 12), [3, 6, 9, 12]))), 8))
bad = 0
for _ in range(300):
    A, B, c1, C, ep, M, n = [mp.mpf(random.uniform(*r)) for r in ((0, 5), (0, 3), (1, 4), (1, 5), (.05, 1), (.01, 9), (1, 9))]; n = mp.floor(n)
    I2 = mp.e**(-2*M)*(1+2*c1**2*mp.e**(2*B*n)*(mp.e**(2*(1+A)*M)-1)/(2*(1+A))); I3 = (C-1)*M+C*n**(1-ep)*M**ep/ep; bad += (I2 > (1+c1**2)*mp.e**(2*B*n+2*A*M)) + (I3 > (2*C-1)*M+C/ep*n) + (A/(2*(1+A)) >= 1-1/(2*(1+A))) + ((2*C-1)/(4*C) >= 1-1/(4*C))
print('(5) Corollary 3: violations of the displayed inequalities in 300 random parameter sets:', bad)
