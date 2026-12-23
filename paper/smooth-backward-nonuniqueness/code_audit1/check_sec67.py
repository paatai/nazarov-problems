"""Lemma 6.2 on random matrices, and the construction of Section 7 (all blocks, approximate eigenvectors)."""
import numpy as np, mpmath as mp
rng = np.random.default_rng(4)
nrm = lambda X: np.linalg.norm(X, 2)

# ---------- Lemma 6.2 (L=1)
w = dict(T11=0, E=0, X=0, Dmin=np.inf, Dq=0, inv=0, schur=0, ad=0)
for trial in range(400):
    N = int(rng.integers(1, 6)); a = []
    a += list(np.exp(rng.uniform(np.log(1/11), np.log(11), N)))
    a += list(rng.uniform(-5, 1/11, 4))+list(-np.exp(rng.uniform(-9, 4, 2)))+list(11*np.exp(rng.uniform(0, 5, 3)))
    a = np.array(a); n = len(a); A = np.diag(a)
    P = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); P *= 0.25/nrm(P)
    if trial % 3 == 0: u, s, v = np.linalg.svd(P); P = 0.25*u@v
    I = np.eye(n)
    def parts(xi):
        T = I-P-xi*A; T11i = np.linalg.inv(T[N:, N:])
        S = T[:N, :N]-T[:N, N:]@T11i@T[N:, :N]; B = A[:N, :N]
        E = S+xi*B; X = np.linalg.inv(B)@E
        return T, T11i, S, E, X
    x0 = 1.5+44j; X = parts(x0)[4]
    w["Dmin"] = min(w["Dmin"], abs(np.linalg.det(x0*np.eye(N)-X)))
    for _ in range(30):
        xi = rng.uniform(.5, 2.5)+1j*rng.uniform(-90, 90)
        T, T11i, S, E, X = parts(xi); M = xi*np.eye(N)-X
        w["T11"] = max(w["T11"], nrm(T11i)); w["E"] = max(w["E"], nrm(E)); w["X"] = max(w["X"], nrm(X))
        w["Dq"] = max(w["Dq"], abs(np.linalg.det(M))**(1/N))
        w["schur"] = max(w["schur"], nrm(np.linalg.inv(T))/(2+2.25*nrm(np.linalg.inv(S))))
        w["ad"] = max(w["ad"], nrm(np.linalg.inv(M))*abs(np.linalg.det(M))/nrm(M)**(N-1))
        if abs(xi) >= 44: w["inv"] = max(w["inv"], 22*nrm(np.linalg.inv(M)))
print("Lemma 6.2: |T11^-1|<=%.3f (2)  |E|<=%.3f (1.375)  |X|<=%.2f (22)  |D(xi0)|>=%.1f (1)  |D|^(1/N)<=%.1f (120)" % (w["T11"], w["E"], w["X"], w["Dmin"], w["Dq"]))
print("           |T^-1|/(2+9/4|S^-1|)<=%.3f (1)  22|(xi-X)^-1|<=%.3f (1, |xi|>=44)  |S^-1||det S|/|S|^(N-1)<=%.6f (1)" % (w["schur"], w["inv"], w["ad"]))

# ---------- Section 7
mp.mp.dps = 60
def h(s):
    f = lambda s: mp.e**(-1/s) if s > 0 else mp.mpf(0)
    return f(s)/(f(s)+f(1-s))
hab = lambda a, b: (lambda t: h((t-a)/(b-a)))
# Lemma 7.1(b): |Q_i(z)| <= e sqrt(i)(5/8)^i for |z-tau|<=9T/16 as soon as rho=8i/(5 c mu)<=T/8
wq = 0
for i in range(1, 40):
    cmT = mp.mpf(64*i)/5
    for _ in range(60):                                      # Q_i=g^(i)/((c mu)^i g), g=exp(-c mu z^2/(2T)), T=1
        z = mp.mpf(9)/16*mp.sqrt(rng.uniform() if _ % 2 else 1)*mp.expjpi(2*rng.uniform())
        s = mp.sqrt(cmT/2); Q = (-s)**i*mp.hermite(i, s*z)/cmT**i
        wq = max(wq, abs(Q)/(mp.e*mp.sqrt(i)*(mp.mpf(5)/8)**i))
print("Lemma 7.1(b): max |Q_i|/(e sqrt(i)(5/8)^i) = %s (<=1), i<=39" % mp.nstr(wq, 4))

c = mp.mpf('0.25'); vr = 1+c/8; K0 = 600; KN = 4; d = {k: 2+(k % 3) for k in range(K0, K0+KN)}; n = {k: d[k]+2 for k in d}
mu = lambda k: vr**k; T = lambda k: mp.mpf(1)/k**2
tau = {K0: mp.mpf(0)}; sig = {K0-1: -mp.mpf(3)/8*T(K0)}
for k in range(K0, K0+KN+1):
    sig[k] = tau[k]+mp.mpf(3)/8*T(k); tau[k+1] = sig[k]+mp.mpf(3)/8*T(k+1)
th = lambda k: T(k+1)/8
ks = list(range(K0, K0+KN)); off = {}; dim = 1
for k in ks: off[k] = dim; dim += n[k]
eps = mp.mpf('1e-3')
A = mp.zeros(dim); A[0, 0] = 1; al = {}
for k in ks:
    a0 = vr**(-k-1)*(1+(vr-1)*mp.mpf(rng.uniform(.3, .7)))
    for i in range(n[k]):
        for j in range(i, n[k]):
            e_ = eps*a0*mp.mpf(rng.uniform(-1, 1)); A[off[k]+i, off[k]+j] = e_; A[off[k]+j, off[k]+i] = e_
        A[off[k]+i, off[k]+i] += a0
    for j in range(d[k]): al[k, j] = a0                      # A phi = alpha phi + r with r of size eps
def g(k, z): return mp.exp(-c*mu(k)/(2*T(k))*(z-tau[k])**2)
def Q(k, i, z):
    s = mp.sqrt(c*mu(k)/(2*T(k))); return (-s)**i*mp.hermite(i, s*(z-tau[k]))/(c*mu(k))**i
def logl(k, z): return -mu(k)*(z-tau[k])-c*mu(k)/(2*T(k))*(z-tau[k])**2
la = {K0: mp.mpf(0)}
for k in ks: la[k+1] = la[k]+logl(k, sig[k])-logl(k+1, sig[k])
one = lambda t: mp.mpf(1)
hon = {K0-1: one}; h0 = {K0-1: one}; hoff = {}
for k in ks:
    hon[k] = hab(sig[k]-th(k)/2, sig[k]-th(k)/4); h0[k] = hab(sig[k]-th(k)/8, sig[k]+th(k)/8); hoff[k] = hab(sig[k]+th(k)/4, sig[k]+th(k)/2)
chi = lambda k, t: hon[k-1](t)*(1-hoff[k](t)); pk = lambda k, t: h0[k-1](t)-h0[k](t)
def eta(k, t): return hab(sig[k-1]-th(k-1), sig[k-1]-th(k-1)/2)(t)*(1-hab(sig[k]+th(k)/2, sig[k]+th(k))(t))
def bvec(k, t): return [mp.exp(la[k]+logl(k, t))*chi(k, t)*Q(k, d[k]-1-j, t) for j in range(d[k])]
def e(t):
    v = mp.zeros(dim, 1)
    for k in ks:
        for j, b in enumerate(bvec(k, t)): v[off[k]+j] = b
    return v
def deriv(F, t): 
    H = T(K0)*mp.mpf('1e-18'); return (F(t+H)-F(t-H))/(2*H)
rel = 0; wpsi = 0; wp = 0
for k in ks[:-1]:
    pts = [sig[k]+th(k)*mp.mpf(x) for x in (-1.0, -.8, -.4, -.3, -.1, -.05, 0, .06, .1, .27, .3, .45, .7, 1)]+[sig[k-1]+(sig[k]-sig[k-1])*mp.mpf(rng.uniform())]
    for t in pts:
        ev = e(t); psi = mp.zeros(dim, 1)
        for i in ks:
            if pk(i, t) != 0: psi[off[i]+d[i]-1] = pk(i, t)*mp.exp(-la[i]-logl(i, t))
        wpsi = max(wpsi, abs((ev.T*psi)[0]-1)); wp = max(wp, abs(sum(pk(i, t) for i in ks)-1))
        B = mp.zeros(dim); S = mp.zeros(dim); R = mp.zeros(dim); Pi1 = mp.zeros(dim); f = mp.zeros(dim, 1)
        for i in ks:
            db = [deriv(lambda s: bvec(i, s)[j], t) for j in range(d[i])]
            dchi = deriv(lambda s: chi(i, s), t)
            for j in range(d[i]):
                p = off[i]+j; Pi1[p, p] = 1; B[p, p] = al[i, j]*mu(i)
                if j+1 < d[i]: S[p+1, p] = 1
                r = A[:, p]-al[i, j]*mp.matrix([1 if q_ == p else 0 for q_ in range(dim)])
                f += db[j]*r
                f[p] += B[p, p]*dchi/mu(i)*mp.exp(la[i]+logl(i, t))*Q(i, d[i]-1-j, t)
            R[off[i], off[i]+d[i]-1] += c*eta(i, t)*Q(i, d[i], t)
        Id = mp.eye(dim); P = (Id-B*(Id-c*S-R))*Pi1+f*psi.T
        lhs = A*deriv(e, t); rhs = -(Id-P)*ev
        rel = max(rel, mp.norm(lhs-rhs)/mp.norm(lhs))
print("Section 7: |<e,psi>-1|<=%s, |sum p_k-1|<=%s, relative residual of (Ae)'=-(I-P)e: %s (difference step 1e-18)" % (mp.nstr(wpsi, 2), mp.nstr(wp, 2), mp.nstr(rel, 3)))
lo = mp.inf; hi = 0
for k in ks[:-1]:
    for x in range(-20, 21):
        t = sig[k]+th(k)*x/20; D = deriv(lambda s: la[k+1]+logl(k+1, s)-la[k]-logl(k, s), t)/(c*mu(k)); lo = min(lo, D); hi = max(hi, D)
print("Section 7: D_k'/(c mu_k) in [%s, %s] (paper: [3/8, 1])" % (mp.nstr(lo, 5), mp.nstr(hi, 5)))
