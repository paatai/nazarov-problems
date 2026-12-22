"""Lemma B and Proposition C run with the true constants (120 digits).
Oracle 1 (adversary): for the vector b of Lemma A it returns ANY f with |f|_2 <= 1 and sum b_j|f_j| >= c; it is not tied to one space X; the norm of F is bounded by
the sum of the norms of the steps.  The free part of f is used to push indices outside S back to 0.  Oracle 2: a fixed Hilbert space (tight frame), (D) by greedy signs.
Checked: (2.4) at every stage, cost of every stage against (3/c)2^{-(3/2)^i}, |F| <= 6/c, |z_j+F_j| >= a_j/2, number of steps against the bound of Lemma B."""
import mpmath as mp, random, sys
mp.mp.dps = 120
random.seed(3); R = random.random; two = mp.mpf(2)


def T_of(a, c):
    T = 0
    while mp.mpf(24)/c*two**(-(mp.mpf(3)/2)**T) > a: T += 1
    return T


def phi(r, c):
    kap = c*c/8; rho = 2+2/kap
    return -r*r/2 if r <= 2 else (-2-2*(r-2)+kap*(r-2)**2/2 if r <= rho else -rho)


def Psi(V, al, c): return mp.fsum(a*a*phi(abs(v)/a, c) for v, a in zip(V, al))
def norm(v): return mp.sqrt(mp.fsum(abs(x)**2 for x in v))


def unit(cplx): return mp.expjpi(2*R()) if cplx else mp.mpf(random.choice([-1, 1]))


def adversary(V, al, S, b, c, cplx):
    m = len(V); f = [mp.mpf(0)]*m; r = R()
    lam = c if r < .7 else mp.mpf(1)                                   # sum b|f| = c exactly, or the friendly answer
    for j in S: f[j] = lam*b[j]*unit(cplx)
    rest = mp.sqrt(1-lam**2); O = [j for j in range(m) if j not in S]
    if rest > 0 and O:
        w = [mp.mpf(0)]*m
        if R() < .7:                                                   # aim at the outside indices with small |V_j|/alpha_j
            O = sorted(O, key=lambda j: abs(V[j])/al[j])[:max(1, int(len(O)*R()))]
            for j in O: w[j] = -V[j]
        else:
            for j in O: w[j] = mp.mpf(random.gauss(0, 1))*al[j]*unit(cplx)
        n = norm(w)
        if n > 0:
            for j in O: f[j] = rest*w[j]/n
    return f


class Frame:                                                            # K = A(B_2^k), A^T A = I, rows of norm >= beta
    def __init__(self, m, k, cplx):
        import numpy as np
        rng = np.random.default_rng(5); G = rng.normal(size=(m, k))+(1j*rng.normal(size=(m, k)) if cplx else 0); Q = np.linalg.qr(G)[0]
        self.A = [[mp.mpmathify(x) for x in row] for row in Q*(1-1e-14)]; self.beta = min(norm(r) for r in self.A); self.k = k

    def __call__(self, V, al, S, b, c, cplx):
        w = [mp.mpf(0)]*self.k                                         # greedy signs: |sum eps_j b_j row_j|^2 >= sum b_j^2 |row_j|^2
        for j in S:
            u = [b[j]*mp.conj(x) for x in self.A[j]]; ip = mp.re(mp.fsum(mp.conj(x)*y for x, y in zip(w, u))); e = 1 if ip >= 0 else -1; w = [x+e*y for x, y in zip(w, u)]
        n = norm(w); t = [x/n for x in w]; return [mp.fsum(x*y for x, y in zip(row, t)) for row in self.A]


def run(c, a, z, cplx, oracle, name):
    m = len(a); rho = 2+16/c**2; T = [T_of(x, c) for x in a]; A = [rho**t*x for t, x in zip(T, a)]; tot = mp.fsum(x*x for x in A); assert tot <= mp.mpf(1)/16
    V = list(z); F = [mp.mpf(0)]*m; cost = mp.mpf(0); nst = 0; worst = [mp.mpf(0)]*3
    W = [list(A)]                                                       # W[i][j] = alpha^(i)_j, computed once (V_j = alpha_j happens exactly for c=1)
    for i in range(max(T)): W.append([x/rho for x in W[-1]])
    for j in range(m): W[T[j]][j] = a[j]
    for i in range(max(T)):
        s0 = two**(-4*(mp.mpf(3)/2)**i); s1 = s0**mp.mpf('1.5'); al = W[i+1]; stage = mp.mpf(0); k = 0
        N = mp.fsum(x*x for v, x in zip(V, W[i]) if abs(v) < x); assert N <= s0, 'hypothesis (2.4)'
        mu = N/rho**2; summ = mp.mpf(0)
        while True:
            S = [j for j in range(m) if abs(V[j]) < al[j]]; M = mp.fsum(al[j]**2 for j in S)
            if M <= s1: break
            if R() < .5:                                                # a smaller S with mass > s/2, as the lemma allows
                random.shuffle(S); S2 = []; q = mp.mpf(0)
                for j in S:
                    S2.append(j); q += al[j]**2
                    if q > s1/2: break
                S = S2; M = q
            b = {j: al[j]/mp.sqrt(M) for j in S}; f = oracle(V, al, S, b, c, cplx)
            assert norm(f) <= 1+mp.mpf(10)**-60 and mp.fsum(b[j]*abs(f[j]) for j in S) >= c*(1-mp.mpf(10)**-60)
            y = [c/2*mp.sqrt(M)*x for x in f]; P0 = Psi(V, al, c); Vp = [v+x for v, x in zip(V, y)]; Vm = [v-x for v, x in zip(V, y)]; sg = 1
            Pp, Pm = Psi(Vp, al, c), Psi(Vm, al, c)
            if Pm < Pp: Vp, Pp, sg = Vm, Pm, -1
            assert Pp <= P0-c**4*M/64; worst[0] = max(worst[0], (c**4*M/64)/(P0-Pp)); V = Vp; F = [p+sg*x for p, x in zip(F, y)]; stage += c/2*mp.sqrt(M); summ += M; k += 1
        if k: worst[1] = max(worst[1], summ/(64*rho*mu/c**4)); worst[2] = max(worst[2], stage/(32*mp.sqrt(2)*rho*mu/(c**3*mp.sqrt(s1))))
        assert stage <= 3/c*two**(-(mp.mpf(3)/2)**i); cost += stage; nst += k
        for j in range(m):
            if T[j] == i+1: assert abs(V[j]) >= a[j], 'stage T(j)'
    ok = all(abs(zj+fj) >= x/2 for zj, fj, x in zip(z, F, a)); full = sum(1 for zj, fj, x in zip(z, F, a) if abs(zj+fj) >= x)
    print('%-34s c=%.2f E=%s m=%3d T=%d..%d  sum A^2=%.4f steps=%4d  cost=%.2e (bound 6/c=%.0f)  |z+F|>=a/2: %s (>=a: %d/%d); max ratio to the bounds: step %.2f, sum m_i %.1e, stage cost %.1e' % (name, c, 'C' if cplx else 'R', m, min(T), max(T), tot, nst, cost, 6/c, ok, full, m, *worst), flush=True)
    assert ok and cost <= 6/c


def targets(c, m, spread):
    rho = 2+16/c**2; a = [mp.mpf(10)**(-spread*R()) for _ in range(m)]; e = mp.mpf(1)      # scale until (2.3) is almost sharp
    f = lambda e: mp.fsum((rho**T_of(e*x, c)*e*x)**2 for x in a)
    while f(e) > mp.mpf(1)/16: e /= 1.3
    return [e*x for x in a]


for c in (mp.mpf(1), mp.mpf('.5'), mp.mpf('.2')):
    for cplx in (0, 1):
        for spread in (0, 3, 30):
            m = 40; a = targets(c, m, spread); rho = 2+16/c**2
            for zn, z in (('z=0', [mp.mpf(0)]*m), ('z of the size of the weights', [x*rho**random.randint(0, T_of(x, c))*mp.mpf(R())*unit(cplx) for x in a]), ('z huge or 0', [mp.mpf(10)**random.choice([-400, 0, 3, 9])*unit(cplx) for x in a])):
                run(c, a, z, cplx, adversary, 'adversary, spread 1e-%d, %s' % (spread, zn))
for cplx in (0, 1):
    fr = Frame(40, 20, cplx); c = fr.beta; a = targets(c, 40, 3); run(c, a, [mp.mpf(0)]*40, cplx, fr, 'Hilbert space, frame 40x20, z=0')
    run(c, a, [x*(2+16/c**2)**random.randint(0, 9)*unit(cplx) for x in a], cplx, fr, 'Hilbert space, frame 40x20, z')
