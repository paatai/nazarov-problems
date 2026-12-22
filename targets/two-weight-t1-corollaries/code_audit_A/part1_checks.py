# Curated by Paata Ivanisvili
# Sanity checks (not proofs) for the second check of arXiv:2612.32079v1 (Theorem 3.1 and Theorem 1.1).  One process.
# 1. Lemma 2.1, Step 1:   sqrt(M(Q)) <= n^(n/2) * (local tests on Q) * l(Q)^n   for random atomic measures with common atoms, n = 1,2,3
# 2. (3.11): for random (very non-doubling) tree measures   sum_{P in C_R, P in S} nu(P) <= 3 sigma(S);
#    and the same sum over ALL non-regular cubes (which the Remark after Proposition 3.2 (Remark 3.3) says is unbounded)
# 3. (3.13): the summation by parts identity, random coefficients
# 4. (3.8): the arithmetic  a_j^(n+1)/(U p_j^g p_{i+1}^(1-g))^(2n+1) = 2^(2n-h/2) p_j^n/p_i^(2n)
# 5. (6.8): flatness: sup_A|q| + l(A) sup_A|grad q| <= C inf_A|q| when 10 sqrt(n) A misses the zeros of q and of its non-zero first derivatives
# 6. the pointwise inequality with the normal vector before (7.3); (8.2) comparison of m_t K_tau with k_tau, for random graphs with small slope
import numpy as np, itertools, sys
rng = np.random.default_rng(20261222)

def check1():
    for n in (1, 2, 3):
        worst = 0
        for trial in range(4000):
            k = rng.integers(1, 7); l = rng.integers(1, 7); c = rng.integers(0, 3)
            com = rng.random((c, n)); sc = 10.0**(-rng.integers(0, 4)); z = rng.random(n)*(1-sc)
            x = np.vstack([com, z+sc*rng.random((k, n))]); y = np.vstack([com, z+sc*rng.random((l, n)) if rng.random() < .5 else rng.random((l, n))])
            w = np.exp(3*rng.normal(size=len(x))); s = np.exp(3*rng.normal(size=len(y)))
            d = x[:, None]-y[None]; r = np.linalg.norm(d, axis=2); off = r > 0
            K = np.where(off[..., None], d/np.where(off, r, 1)[..., None]**(n+1), 0)
            M = (w[:, None]*s[None]*off).sum()
            T = np.sqrt((w*((K*s[None, :, None]).sum(1)**2).sum(1)).sum()/s.sum()); Ts = np.sqrt((s*((K*w[:, None, None]).sum(0)**2).sum(1)).sum()/w.sum())
            if M > 0: worst = max(worst, np.sqrt(M)/(n**(n/2)*(T+Ts)))
        print('1. n=%d  max sqrt(M)/(n^(n/2)(T0+T0*)) = %.4f  (must be <= 1)' % (n, worst))

def cascade(n, m, kind):
    s = [np.array([1.0])]
    for j in range(m):
        p = s[-1]
        if kind == 0: u = rng.dirichlet(np.full(2**n, 10.0**rng.uniform(-1.5, 1)), size=len(p))
        elif kind == 1:
            e = 10.0**rng.uniform(-4, -1); u = np.full((len(p), 2**n), (1-e)/(2**n-1)); u[np.arange(len(p)), rng.integers(0, 2**n, len(p))] = e
        else:
            u = np.full((len(p), 2**n), 2.0**-n); i = rng.random(len(p)) < .3; u[i] = 1e-3/(2**n); u[i, 0] = 1-1e-3
            u /= u.sum(1, keepdims=True)
        s.append((p[:, None]*u).ravel())
    return s

def tree_quantities(n, s):
    m = len(s)-1; mm = [s[0].copy()]
    for j in range(1, m+1): mm.append(s[j]+4.0**-n*np.repeat(mm[-1], 2**n))
    rho = [a/np.where(b > 0, b, 1) for a, b in zip(s, mm)]; reg = [r >= 4.0**-n for r in rho]; nu = [a*r for a, r in zip(s, rho)]
    return mm, rho, reg, nu

def check2():
    for n in (1, 2):
        worst = 0; allnr = []
        m = 12 if n == 1 else 6
        for trial in range(300):
            s = cascade(n, m, trial % 3); mm, rho, reg, nu = tree_quantities(n, s)
            # G[j][S] = sum of nu(P), P in S nonregular with no regular cube between P and S (S itself nonregular or not): sum over the class of S
            G = [None]*(m+1); G[m] = np.where(reg[m], 0, nu[m]); A = np.where(reg[m], 0, nu[m])
            H = [None]*(m+1); H[m] = np.where(reg[m], 0, 1)*nu[m]
            for j in range(m-1, -1, -1):
                ch = np.where(reg[j+1], 0, H[j+1]).reshape(-1, 2**n).sum(1)
                H[j] = np.where(reg[j], 0, nu[j])+ch        # S = nonregular: all of its class below;  S regular: the class C_S
                A = np.where(reg[j], 0, nu[j])+A.reshape(-1, 2**n).sum(1)
            worst = max(worst, max(np.where(s[j] > 0, H[j]/np.where(s[j] > 0, s[j], 1), 0).max() for j in range(m+1))); allnr.append(A[0]/s[0][0])
        print('2. n=%d  max over S, R of sum_{C_R, P in S} nu(P)/sigma(S) = %.4f (must be <= 3);  all non-regular cubes: up to %.3f' % (n, worst, max(allnr)))

def check3():
    n = 1; m = 7; err = 0
    for trial in range(60):
        s = cascade(n, m, trial % 3); mm, rho, reg, nu = tree_quantities(n, s); f = [rng.normal(size=len(a)) for a in s]
        for q in rng.integers(0, 2**m, 20):
            jq = rng.integers(0, m+1); idx = [q >> (m-j) for j in range(jq+1)]; a = rng.normal(size=jq+1)
            chain = [(j, idx[j]) for j in range(jq+1)]; F = [f[j][i] for j, i in chain]; Rg = [bool(reg[j][i]) for j, i in chain]
            R = lambda j: max(i for i in range(j+1) if Rg[i])
            b = a.sum(); lhs = sum(a[j]*F[j] for j in range(jq+1)); rhs = b*F[R(jq)]
            for j in range(1, jq+1):
                if Rg[j]:
                    par = max(i for i in range(j) if Rg[i]); rhs -= a[:j].sum()*(F[j]-F[par])
                else: rhs += a[j]*(F[j]-F[R(j)])
            err = max(err, abs(lhs-rhs))
    print('3. max error of the identity (3.13) = %.2e' % err)

def check4():
    e = 0
    for n in (1, 2, 3, 5):
        g = 1/(2*n+1)
        for h in (10, 13, 20):
            for i, j in ((0, 1), (2, 9), (5, 6), (0, 30)):
                pj, pi, pi1 = 2.0**-j, 2.0**-i, 2.0**-(i+1); U = 2**(-h/2); aj = 2.0**-h*pj
                e = max(e, abs(aj**(n+1)/(U*pj**g*pi1**(1-g))**(2*n+1)/(2**(2*n-h/2)*pj**n/pi**(2*n))-1))
    print('4. relative error of the arithmetic in (3.8): %.1e' % e)

def check5():
    # n = d = 2, degree <= 2 and n = d = 3 replaced by degree 3 in 2 horizontal variables (d = 2, n = 3)
    for n, d in ((2, 2), (3, 2), (2, 1), (3, 1)):
        mons = [a for a in itertools.product(range(n+1), repeat=d) if sum(a) <= n]; worst = 0; cnt = 0
        g = np.linspace(-1, 1, 41 if d == 1 else 21); big = np.array(list(itertools.product(g, repeat=d)))*5*np.sqrt(n)   # 10 sqrt(n) A for A = [-1/2,1/2]^d
        small = np.array(list(itertools.product(np.linspace(-.5, .5, 9), repeat=d)))
        def ev(c, P): return sum(ci*np.prod(P**np.array(a), axis=1) for ci, a in zip(c, mons))
        def der(c, P, i):
            out = 0
            for ci, a in zip(c, mons):
                if a[i]: b = list(a); b[i] -= 1; out = out+ci*a[i]*np.prod(P**np.array(b), axis=1)
            return out+np.zeros(len(P))
        for trial in range(60000):
            c = rng.normal(size=len(mons))*10.0**(-rng.uniform(0, 2, len(mons)))*(rng.random(len(mons)) < .8)
            if trial % 2:   # product of affine functions with zeros outside, more adversarial
                pts = [(rng.normal(size=d), None) for _ in range(n)]; c = None
                vals = []; V = np.ones(len(big)); S = np.ones(len(small)); D = [np.zeros(len(big)) for _ in range(d)]
                fac = [(v/np.linalg.norm(v), 5*np.sqrt(n)*np.sqrt(d)*(1+10.0**rng.uniform(-2, 1))) for v, _ in pts]
                Fb = [big@v+t for v, t in fac]; Fs = [small@v+t for v, t in fac]; V = np.prod(Fb, 0); S = np.prod(Fs, 0)
                ok = V.min() > 0
                for i in range(d):
                    Di = sum(np.prod([Fb[l] for l in range(n) if l != k], 0)*fac[k][0][i] if n > 1 else fac[k][0][i]*np.ones(len(big)) for k in range(n))
                    ok &= (Di.min() > 0 or Di.max() < 0)
                if not ok: continue
                cnt += 1; worst = max(worst, abs(S).max()/abs(S).min()); continue
            V = ev(c, big)
            if V.min() <= 0 <= V.max(): continue
            ok = True
            for i in range(d):
                Di = der(c, big, i)
                if np.abs(Di).max() > 0 and Di.min() <= 0 <= Di.max(): ok = False; break
            if not ok: continue
            cnt += 1; S = ev(c, small); worst = max(worst, abs(S).max()/abs(S).min())
        print('5. degree %d, d=%d: %5d admissible polynomials, max of sup_A|q|/inf_A|q| = %.3f' % (n, d, cnt, worst))

def smooth(t):
    t = np.clip(t, 0, 1); f = lambda s: np.where(s > 0, np.exp(-1/np.maximum(s, 1e-300)), 0.0)
    return f(t)/(f(t)+f(1-t))
chi = lambda r: smooth(r-1)
def ratio(a, b):
    return np.where(b > 0, a/np.where(b > 0, b, 1), np.inf)

def check6():
    for n, d in ((2, 1), (3, 1), (3, 2)):
        eps = 1/(10*np.sqrt(n)); L = 1.0; Cface = 1+4*np.sqrt(n); M = 4*Cface+8; th = min(2.0**-14, 1/(32*M), 1/(4*Cface)/(400*n)); c = 1/(2+1/th)
        w1 = -np.inf; w2 = 0
        for trial in range(200):
            W = rng.normal(size=(4, d)); A = rng.normal(size=(4, n-d)); ph = rng.random(4)*6
            nrm = sum(np.linalg.norm(W[i])*np.linalg.norm(A[i]) for i in range(4)); A *= eps/nrm
            C2 = sum(np.linalg.norm(W[i])**2*np.linalg.norm(A[i]) for i in range(4))
            phi = lambda u: np.sin(u@W.T+ph)@A
            Dphi = lambda u: np.einsum('ki,ij,il->kjl', np.cos(u@W.T+ph), A, W)
            N = 4000; ux = rng.normal(size=(N, d)); sc = 10.0**rng.uniform(-5, .3, (N, 1)); uy = ux+sc*rng.normal(size=(N, d))
            hx = rng.normal(size=(N, n-d))*10.0**rng.uniform(-6, 1, (N, 1)); hy = np.where(rng.random((N, 1)) < .5, hx+sc*rng.normal(size=(N, n-d)), rng.normal(size=(N, n-d))*10.0**rng.uniform(-6, 1, (N, 1)))
            hx *= (rng.random((N, 1)) > .1)
            vx = phi(ux)+hx; vy = phi(uy)+hy; X = np.hstack([ux, vx]); Y = np.hstack([uy, vy]); r = np.linalg.norm(X-Y, axis=1)
            tx = np.linalg.norm(hx, axis=1); ty = np.linalg.norm(hy, axis=1); e = np.where(tx[:, None] > 0, hx/np.where(tx > 0, tx, 1)[:, None], 0)
            J = Dphi(ux); Nx = np.hstack([-np.einsum('kj,kjl->kl', e, J), e])
            lhs = (tx+ty); rhs = (Nx*(X-Y)).sum(1)+2*ty+C2/2*r**2
            w1 = max(w1, ((lhs-rhs)/(lhs+rhs+1e-300)).max())
            a, b = np.sort(10.0**rng.uniform(-4, 0, 2))
            Z = np.hstack([ux-uy, phi(ux)-phi(uy)]); s = np.linalg.norm(Z, axis=1)
            Kt = lambda z, q: (chi(q/a)*chi(b/q))[:, None]*z/q[:, None]**(n+1)
            mt = chi(ratio(r, th*tx)); k = Kt(Z, s)*(chi(ratio(s, tx))*chi(ratio(s, ty)))[:, None]
            diff = np.linalg.norm(mt[:, None]*Kt(X-Y, r)-k, axis=1); T = np.maximum(tx, ty); inside = (r <= 3*L) & (r >= c*T)
            P = np.where(inside, (tx+ty)/r**(n+1), 0)
            bad = (diff > 1e-9*r**(-n)) & (P == 0); assert not bad.any()
            q = diff[P > 0]/P[P > 0]; w2 = max(w2, q.max() if len(q) else 0)
        print('6. n=%d d=%d: normal inequality: max relative violation %.2e (<= 0 up to rounding);  (8.2) max |difference|/P = %.2f' % (n, d, w1, w2))

for f in (check1, check2, check3, check4, check5, check6): f(); sys.stdout.flush()
