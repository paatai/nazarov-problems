# Curated by Paata Ivanisvili
# Independent sanity checks for the hostile audit of constructor_A.md (target bumps-for-measures).  Evidence only, not part of any proof.
# usage: python3 audit_checks.py [A B C D E F G H I J]      (one process, about three minutes; output in audit_checks_output.txt)
import sys
import numpy as np
rng = np.random.default_rng(2026)
todo = set(sys.argv[1:]) or set("ABCDEFGHIJ")

# ---------------------------------------------------------------- A: one-third trick (L)
if "A" in todo:
    worst = 0.0; bad = 0
    for n in (1, 2, 3):
        for _ in range(20000):
            h = 2.0**rng.uniform(-8, 8); a = rng.uniform(-50, 50, n)*h
            if rng.random() < .5: a = np.round(a/h*rng.integers(1, 5))*h/rng.integers(1, 5)      # many cubes with special endpoints
            k = -int(np.ceil(np.log2(3*h) - 1e-12)); s = 2.0**(-k)
            if not (3*h <= s*(1+1e-12) and s < 6*h): bad += 1
            for x in a:                                              # one coordinate: does [x, x+h) lie in one interval of one of the two lattices?
                ok = False
                for t in (0.0, (-1.0)**k/3):
                    j = np.floor(x/s - t + 1e-12)
                    if x + h <= (j+1+t)*s*(1+1e-12) + 1e-9*s: ok = True
                bad += not ok
            worst = max(worst, s/h)
    print("A  one-third trick: failures", bad, " largest l(Q*)/l(Q) = %.5f (< 6)" % worst)

# ---------------------------------------------------------------- B: Lemma 3.1 and Theorem 2(ii), also for a non-doubling, irregular Young function
def conj_table(Phi, s):                                              # A(s) = sup_t (s t - Phi(t^2)) on a log grid of t
    t = np.exp(np.linspace(-12, 14, 40001)); P = Phi(t*t)
    return np.array([max(0.0, np.max(x*t - P)) for x in s])
def make_lux(fun):                                                   # Luxemburg norm of a step function with equal steps
    def lux(g):
        lo, hi = 1e-12, g.max()*1e6+1e-12
        for _ in range(200):
            m = np.sqrt(lo*hi)
            if np.mean(fun(g/m)) <= 1: hi = m
            else: lo = m
        return hi
    return lux
if "B" in todo:
    def Phi1(t): return t*(1+np.log(np.maximum(t, 1)))**1.2
    knots = [1.0, 2.0]                                               # slopes constant on very long intervals: Phi(2t)/Phi(t) is not bounded
    for _ in range(6): knots.append(knots[-1]**2 if knots[-1] > 2 else 8.0)
    kn = np.array(knots); sl = np.concatenate([[1.0], (2.0+np.log(kn))**2.5*4.0**np.arange(len(kn))])
    def Phi2(t):
        t = np.asarray(t, float); out = np.minimum(t, kn[0])*sl[0]
        for i in range(len(kn)):
            up = kn[i+1] if i+1 < len(kn) else np.inf
            out = out + np.clip(np.minimum(t, up)-kn[i], 0, None)*sl[i+1]
        return out
    for name, Phi in (("log bump", Phi1), ("irregular", Phi2)):
        sg = np.exp(np.linspace(-6, 12, 3001)); Ag = conj_table(Phi, sg)
        A = lambda x, sg=sg, Ag=Ag: np.interp(np.log(np.maximum(x, 1e-300)), np.log(sg), Ag, left=0.0)
        ds = np.diff(sg); f = Ag/sg**3; m = sg[:-1] >= 1
        I = np.sum(((f[1:]+f[:-1])/2*ds)[m])
        w = np.exp(np.linspace(0, 60, 200001)); g = 1/np.maximum(Phi(w), 1e-300); I2 = np.sum((g[1:]+g[:-1])/2*np.diff(w))
        lp, la = make_lux(Phi), make_lux(A); r = 0.0
        for _ in range(400):
            v = np.exp(rng.normal(size=64)*rng.choice([.3, 1, 2, 3]))
            if rng.random() < .4: v *= rng.random(64) < .1
            if v.max() == 0: continue
            r = max(r, v.mean()**2/(la(np.sqrt(v))**2*lp(v)))
        print("B  %-10s int_1^S A(s)s^-3 ds = %.3f <= 1 + (1/2) int_1^oo dt/Phi = %.3f ;  max <s>^2/(|s^(1/2)|_A^2 |s|_Phi) = %.3f (<= 4)" % (name, I, 1+I2/2, r))

# ---------------------------------------------------------------- C: Lemma 4.2 (first term) with the constant 4/eta * sum 1/psi(2^k), adversarial sigma
if "C" in todo:
    L = 11; N = 2**L; best = 0.0
    for trial in range(300):
        p = rng.uniform(.2, 3); psi = lambda t: (1+np.abs(np.log2(t)))**(1+p); S1 = np.sum(1/(1.0+np.abs(np.arange(-4000, 4001)))**(1+p))
        m = np.array([2.0**rng.uniform(-6, 6)])
        for _ in range(L):
            a = rng.beta(*([rng.choice([.05, .2, 1, 5])]*2), size=m.size); a = np.clip(a, 1e-12, 1-1e-12); m = np.stack([2*m*a, 2*m*(1-a)], 1).ravel()
        av = [None]*(L+1); av[L] = m
        for k in range(L-1, -1, -1): av[k] = av[k+1].reshape(-1, 2).mean(1)
        # greedy 1/2-sparse family: Q, then the heavier child of every selected cube (|E_Q| = |Q|/2)
        sel = np.zeros(1, bool); sel[0] = True; tot = np.zeros(1)
        acc = np.zeros(N)
        for k in range(L+1):
            acc += np.repeat(np.where(sel, av[k]/psi(av[k]), 0), 2**(L-k))
            if k < L:
                l, r = av[k+1][0::2], av[k+1][1::2]; ns = np.zeros(2**(k+1), bool); ns[0::2] = sel & (l >= r); ns[1::2] = sel & (l < r); sel = ns
        lhs = acc.mean(); best = max(best, lhs/(8*S1*av[0][0]))
    print("C  Lemma 4.2, first term: largest (left side)/(right side with C = 4/eta sum 1/psi) = %.3f (<= 1)" % best)

# ---------------------------------------------------------------- D: identity (5.1) with a multiplication operator inside T:  T = H + b(x), n = 1
def smooth(t):                                                       # chi: 0 on (-oo,1], 1 on [2,oo), C^infinity
    t = np.clip(t-1, 0, 1); e = lambda u: np.where(u > 0, np.exp(-1/np.maximum(u, 1e-300)), 0)
    return e(t)/(e(t)+e(1-t))
if "D" in todo:
    Lx = 64.0; N = 2**14; dx = Lx/N; x = (np.arange(N)-N/2)*dx; xi = 2*np.pi*np.fft.fftfreq(N, dx)
    bump = lambda c, w: np.where(np.abs((x-c)/w) < 1, np.exp(-1/np.maximum(1-((x-c)/w)**2, 1e-300)), 0)
    F = bump(0.1, 1.0)*(1+x); G = bump(0.4, 1.3)*np.cos(3*x); b = np.sin(x)+2
    H = lambda f: np.fft.ifft(-1j*np.sign(xi)*np.fft.fft(f))           # kernel 1/(pi (x-y)) up to the periodization (Lx large)
    T = lambda f: H(f)+b*f
    for delta in (0.2, 0.5):
        z = (np.arange(4096)-2048)*(8/4096); hz = 1-smooth(np.abs(z)); X = np.linspace(-120, 120, 2401); dX = X[1]-X[0]
        hh = np.array([np.sum(hz*np.cos(z*s))*(8/4096) for s in X])
        U = 0.0
        for s, c in zip(X, hh):
            e = np.exp(-1j*s*x/delta); U += c*np.sum(T(e*F)*np.conj(e*G))*dx
        U *= dX/(2*np.pi)
        lhs = np.sum(T(F)*G)*dx-U
        ix = np.where(np.abs(G) > 0)[0][::4]; iy = np.where(np.abs(F) > 0)[0][::4]
        D = x[ix][:, None]-x[iy][None, :]; K = np.where(np.abs(D) > delta, smooth(np.abs(D)/delta)/np.where(D == 0, 1, np.pi*D), 0)
        rhs = G[ix]@K@F[iy]*(4*dx)**2
        print("D  (5.1), T = H + b, delta = %.1f: <TF,G>-<U_d F,G> = %.6f%+.1ei,  double integral of K_delta = %.6f   (<bF,G> = %.3f cancels)" % (delta, lhs.real, lhs.imag, rhs, np.sum(b*F*G)*dx))

# ---------------------------------------------------------------- E: Theorem 3, n = 1
if "E" in todo:
    # (iii): v = |x|/(1+|log|x||), psi_1 = 1+|log t|, psi_2 = (1+|log t|)^2, A_2(t) = t ; sup over intervals containing 0
    y = np.concatenate([[0], np.exp(np.linspace(-60, 60, 240001))]); v = np.where(y > 0, y/(1+np.abs(np.log(np.maximum(y, 1e-300)))), 0)
    V = np.concatenate([[0], np.cumsum((v[1:]+v[:-1])/2*np.diff(y))]); rv = np.sqrt(v); R = np.concatenate([[0], np.cumsum((rv[1:]+rv[:-1])/2*np.diff(y))])
    best = 0
    for l in np.exp(np.linspace(-50, 50, 401)):
        for th in (0, .01, .1, .3, .5):
            q = (np.interp(th*l, y, V)+np.interp((1-th)*l, y, V))/l; rr = (np.interp(th*l, y, R)+np.interp((1-th)*l, y, R))/l
            lam2 = min((1+abs(np.log(q)))**2, q/rr**2); best = max(best, (1+abs(np.log(l)))/l*q*lam2)
    tr = [2*(np.log(1+T)) for T in (10, 100, 1000, 10000)]
    print("E  Theorem 3(iii), n = 1: D <= %.2f over lengths e^-50..e^50, while int |x|^-2 dv over e^-T<|x|<1 is %s for T = 10, 10^2, 10^3, 10^4" % (best, np.round(tr, 1)))
    # (ii), second part: random a_k with the comparison property, the construction of psi_1
    worst = 0; mono = True; smax = 0
    for _ in range(2000):
        K = 200; C0 = rng.uniform(1, 5); up = np.cumsum(rng.exponential(size=K)*rng.choice([.02, .2, 1])); dn = np.cumsum(rng.exponential(size=K)*rng.choice([.02, .2, 1])); s = 10**rng.uniform(-2, 2)
        a = np.zeros(2*K+1); a[K] = s; a[K+1:] = s*np.exp(-up); a[:K] = s*np.exp(-dn[::-1]); a *= C0**(-rng.random(2*K+1))        # a_j <= C0 a_k outward
        k = np.arange(-K, K+1); star = np.where(k >= 1, np.maximum.accumulate(a[::-1])[::-1], np.maximum.accumulate(a)); th = np.minimum(1, star+2.0**-np.abs(k))
        mono &= bool(np.all(np.diff(th[k >= 1]) <= 1e-15) and np.all(np.diff(th[k <= 0]) >= -1e-15)); worst = max(worst, (a/th/max(1, a.max())).max()); smax = max(smax, th.sum()/(C0*a.sum()+4))
    print("E  Theorem 3(ii): theta_k monotone on both sides:", mono, ";  max a_k/theta_k / max(1, sup a) = %.3f (<= 1);  sum theta_k/(C_0 sum a_k + 4) = %.3f (<= 1)" % (worst, smax))

# ---------------------------------------------------------------- F: the lattice pair of Theorem 2(iv), n = 1: Hilbert matrix versus the positive kernel
if "F" in todo:
    for N in (50, 200, 800):
        m = np.arange(N); M = 1/(m[:, None]-m[None, :]-.5); print("F  Z versus Z+1/2, N = %4d: norm of 1/(x-y) = %.4f (limit pi), norm of 1/|x-y| = %.2f (grows like 2 log N)" % (N, np.linalg.norm(M, 2), np.linalg.norm(np.abs(M), 2)))

# ---------------------------------------------------------------- G: the condition for singular continuous pairs (n = 1)
psi = lambda t, e=.3: (1+np.abs(np.log(t)))**(1+e)
if "G" in todo:
    # Riesz products mu = prod(1+a cos 2 pi 4^j x), nu = prod(1-a cos 2 pi 4^j x), k <= J ; cubes of length 4^-k at arbitrary position
    a = .8; J = 9; N = 4**J*2; x = (np.arange(N)+.5)/N; m = np.ones(N); w = np.ones(N)
    for j in range(J): c = np.cos(2*np.pi*4.0**j*x); m *= 1+a*c; w *= 1-a*c
    cm = np.concatenate([[0], np.cumsum(np.concatenate([m, m]))])/N; cw = np.concatenate([[0], np.cumsum(np.concatenate([w, w]))])/N; out = []
    for k in range(J):
        l = N//4**k; A = (cm[l:l+N]-cm[:N])*4.0**k; B = (cw[l:l+N]-cw[:N])*4.0**k; out.append(((A*B).max(), (A*psi(A)*B*psi(B)).max(), A.max()))
    print("G  Riesz products, a = 0.8: k, sup <mu><nu>, sup with both bumps, sup <mu>:", [(k, round(o[0], 4), round(o[1], 3), round(o[2], 1)) for k, o in enumerate(out)])
    # Cantor measure (middle thirds) and atoms of mass (2/9)^k k^-(2+2e) in the centres of the gaps of generation k
    for e in (0.0, 0.3):
        for J in (6, 8, 10):
            pts = np.array([0.0]); gaps = []; wt = []
            for k in range(1, J+1):
                gaps.append(pts+.5*3.0**(1-k)); wt.append(np.full(len(pts), (2/9)**k*k**(-(2+2*e)*(e > 0)))); pts = np.concatenate([pts, pts+2*3.0**-k])
            X = np.sort(pts)+.5*3.0**-J; mu = np.full(len(X), 2.0**-J); Y = np.concatenate(gaps); W = np.concatenate(wt)
            H = np.linalg.norm(np.sqrt(W)[:, None]/(Y[:, None]-X[None, :])*np.sqrt(mu)[None, :], 2)
            HS = np.sqrt((W[:, None]/(Y[:, None]-X[None, :])**2*mu[None, :]).sum())
            print("G  Cantor measure / atoms in the gaps, masses (2/9)^k%s, J = %2d: norm of H = %.2f, Hilbert-Schmidt norm = %.1f" % (" k^-2.6" if e else "       ", J, H, HS))

# ---------------------------------------------------------------- H: stress test of Theorem 1 (Hilbert transform, atomic measures with many scales, D over all intervals and all normalizations (t mu, nu/t))
def Dall(x, m, w, ts=(1.0,)):
    cm = np.concatenate([[0], np.cumsum(m)]); cw = np.concatenate([[0], np.cumsum(w)]); i, j = np.triu_indices(len(x), 1); l = x[j]-x[i]
    p = (cm[j+1]-cm[i])/l; q = (cw[j+1]-cw[i])/l; ok = (p > 0) & (q > 0); p, q = p[ok], q[ok]; r = np.inf
    for t in ts:
        b = 0.0
        for s in (1, .8, .6, .4, .2, .1, .03): b = max(b, (s*p*t*psi(s*p*t)*s*q/t*psi(s*q/t)).max())           # s: longer intervals with the same points
        r = min(r, b)
    return r
if "H" in todo:
    res = {}
    for n in (12, 24, 48, 96):
        best = 0
        for rs in range(3):
            if rs == 0: x = np.arange(2*n)/1.0; side = np.arange(2*n) % 2 == 0
            elif rs == 1: x = np.sort(np.concatenate([2.0**-np.arange(n)*1.0, 2.0**-np.arange(n)*1.4])); side = np.arange(2*n) % 2 == 0
            else: x = np.sort(rng.random(2*n)); side = rng.random(2*n) < .5
            z = np.zeros(2*n)
            if rs == 1: z = np.where(side, 0, 2*np.log(x))-1.6*np.log(1+np.abs(np.log(x)))
            def ratio(x, z):
                o = np.argsort(x); xx, zz, ss = x[o], z[o], side[o]
                if (np.diff(xx) <= 1e-9*np.abs(xx[1:])).any(): return 0
                m = np.where(ss, np.exp(zz), 0); w = np.where(ss, 0, np.exp(zz)); K = 1/(xx[~ss][:, None]-xx[ss][None, :])
                return np.linalg.norm(np.sqrt(w[~ss])[:, None]*K*np.sqrt(m[ss])[None, :], 2)/np.sqrt(Dall(xx, m, w, (1.0,)))
            r = ratio(x, z); it = {12: 2500, 24: 2000, 48: 900, 96: 250}[n]; ini = r
            for _ in range(it):
                J = rng.integers(0, 2*n, size=max(1, int(rng.choice([1, 2, n//3])))); x2, z2 = x.copy(), z.copy(); z2[J] += rng.normal(size=len(J))*rng.choice([.1, .5, 2]); 
                if rng.random() < .5: x2[J] *= np.exp(rng.normal(size=len(J))*10.0**rng.uniform(-4, -.5))
                if rng.random() < .2: z2 += np.where(side, 1, -1)*rng.normal()
                r2 = ratio(x2, z2)
                if r2 > r: r, x, z = r2, x2, z2
            best = max(best, r); res[n, rs] = (round(ini, 3), round(r, 3))
        print("H  %3d atoms: largest norm(H)/D^(1/2) found %.3f   (start -> end: lattice, dyadic chain, random)" % (2*n, best), [res[n, i] for i in range(3)])

# ---------------------------------------------------------------- I: Section 3.7 of the audit: mu = delta_0, nu = sum 4^-k eta_k delta_{2^-k} (n = 1), eta_k = k^-2 and k^-(3/2)
if "I" in todo:
    k = np.arange(1, 400001, dtype=float)
    for q in (2.0, 1.5):
        eta = k**-q; lb = np.cumsum(np.sqrt(eta))**2; hs = np.cumsum(eta)
        print("I  eta_k = k^-%.1f: int |x|^-2 dnu = %.2f (all T_mu bounded);  (sum_{k<=K} sqrt(eta_k))^2 = %s for K = 10, 10^2, ..., 10^5 (lower bound for D up to a constant, for every admissible choice with sum 1/psi_i(2^j) <= 1)"
              % (q, hs[-1], np.round(lb[[9, 99, 999, 9999, 99999]], 1)))
        # Lerner's separated conditions with psi = (1+|log t|)^(5/4), phi(u) = (1+log u)^2, on the cubes [-2^-k,2^-k): log-arithmetic
        kk = np.arange(1, 5001, dtype=float); L2 = np.log(2.0); la = (kk-1)*L2; e1 = (kk+1)**-q; lb1 = -(kk+1)*2*L2+np.log(e1)+(kk-1)*L2     # log <mu>, log <nu> (first atom only)
        P = lambda l: (1+np.abs(l))**1.25; nu2 = lambda l: np.where(l < 0, P(l)*(1+np.log(P(l)))**2, P(l)); pr = np.exp(la+lb1)
        joint = pr*P(la)*P(lb1)
        print("I     sup over k <= 5000: separated conditions %.2f and %.2f, joint condition with the same psi %.2f (at k = 10, 100, 1000: %s)" % ((pr*nu2(la)).max(), (pr*nu2(lb1)).max(), joint.max(), np.round(joint[[9, 99, 999]], 2)))

# ---------------------------------------------------------------- J: (A2)(d),(e) of the audit.  mu = natural measure of the Cantor set with first intervals [0,1/4), [3/4,1);
#    nu = atoms of mass 8^-k eta_k in the gap of every construction interval of generation k (all intervals dyadic, <mu><nu> ~ eta_k).
#    Sparse form over all construction intervals, and the Hilbert transform with the atoms next to the left end of the gap (there H mu is large).
if "J" in todo:
    for q in (0.0, 1.0, 1.3, 2.6):
        row = []
        for J in (4, 6, 8, 10):
            left = np.array([0.0]); xs = left; Y = []; W = []; gen = []; par = []
            for k in range(J):
                eta = (k+1.0)**-q; Y.append(xs+.3*4.0**-k); W.append(np.full(len(xs), 8.0**-k*eta)); gen.append(np.full(len(xs), k)); par.append(xs.copy()); xs = np.concatenate([xs, xs+.75*4.0**-k])
            xs = np.sort(xs); mu = np.full(len(xs), 2.0**-J); Y = np.concatenate(Y); W = np.concatenate(W); gen = np.concatenate(gen)
            A = np.zeros((len(Y), len(xs)))
            for k in range(J):
                iy = np.floor(Y*4.0**k+1e-12); ix = np.floor(xs*4.0**k+1e-12); A += np.where((gen[:, None] >= k) & (iy[:, None] == ix[None, :]), 4.0**k, 0)
            w = np.sqrt(W)[:, None]*np.sqrt(mu)[None, :]; e = np.arange(1, J+1.0)**-q
            row.append((J, round(np.linalg.norm(A*w, 2)**2, 2), round(np.linalg.norm(w/(Y[:, None]-xs[None, :]), 2)**2, 2), round(e.sum(), 2), round(np.sqrt(e).sum()**2, 2)))
        print("J  eta_k = k^-%.1f: (generations, norm^2 of the sparse form, norm^2 of H, sum eta, (sum eta^(1/2))^2) =" % q, row)
