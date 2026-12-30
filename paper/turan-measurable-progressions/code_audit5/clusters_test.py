# Curated by Paata Ivanisvili
# Own tests of Section 12 (evidence, not a proof). 1: Proposition 12.2 (sign of the collocation determinant). 2: Theorem 12.4 (zeros in the
# closed strip, functions with n-1 prescribed zeros). 3: Proposition 12.5 with a search for the worst points. Each test has a control.
import numpy as np, mpmath as mp, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7); mp.mp.dps = 60
def lam(K, D, N): return [k+D*(j-(N-1)/2) for k in K for j in range(N)]
def signs(L, length, trials):
    """signs of det(real basis of H_L at n increasing points) in an open interval of the given length, normalized by the points"""
    n = len(L); mult = {}; fr = []
    for l in sorted(L, key=abs):
        key = round(abs(l), 12); fr.append(key)
    F = []; seen = {}
    pos = sorted(set(round(abs(l), 12) for l in L)); cnt = {p: sum(1 for l in L if abs(abs(l)-p) < 1e-9) for p in pos}
    for p in pos:
        m = cnt[p] if p == 0 else cnt[p]//2
        for r in range(m): F += [(p, r, 0)]+([(p, r, 1)] if p else [])
    assert len(F) == n
    s = set()
    for _ in range(trials):
        c = rng.integers(0, 4)
        if c == 0: x = rng.random(n)
        elif c == 1: x = np.where(rng.random(n) < .5, rng.random(n)*1e-2, 1-rng.random(n)*1e-2)   # clusters at both ends
        elif c == 2: x = rng.beta(.3, .3, n)
        else: x = np.concatenate([[1e-6*(i+1) for i in range(n//2)], [1-1e-6*(i+1) for i in range(n-n//2)]])
        x = np.sort(x)*length-length/2
        if min(np.diff(x)) < 1e-9*length: continue
        M = mp.matrix(n, n)
        for i in range(n):
            for j, (p, r, t) in enumerate(F): M[i, j] = mp.mpf(x[i])**r*(mp.sin(p*mp.mpf(x[i])) if t else mp.cos(p*mp.mpf(x[i])))
        s.add(int(mp.sign(mp.det(M))))
    return s
print('1. Proposition 12.2: signs of the determinant on intervals of length 0.9999*2pi/max D (must be one sign) | control: 1.03*2pi/D for one progression, N >= 2')
bad = 0; tot = 0
for t in range(26):
    parts = []; L = []
    for _ in range(int(rng.integers(1, 3))):
        D = rng.uniform(.4, 2); q = int(rng.integers(1, 3)); K = sorted(set([float(v)*s for v in rng.uniform(.02, .499, q)*D for s in (1, -1)]+([0.0] if rng.random() < .4 else [])))
        N = int(rng.integers(1, 4)); parts.append((K, D, N)); L += lam(K, D, N)
    if not 2 <= len(L) <= 11: continue
    s = signs(L, .9999*2*np.pi/max(p[1] for p in parts), 40); tot += 1; bad += len(s-{0}) > 1 or 0 in s
print('   lists:', tot, ' lists with two signs or a zero:', bad)
print('   control, progressions with N = 2, 3, 4 on 1.03*2pi/D: signs', [sorted(signs(lam([0.0], 1.0, N), 1.03*2*np.pi, 120)) for N in (2, 3, 4)])
# one progression together with a dense second list: is 2pi/D_1 still best possible?
for L2 in (3, 6):
    L = lam([0.0], 1.0, 2)+lam([0.0], .02, L2)
    for f in (1.03, 1.2, 1.35): print('   union of {-1/2,1/2} and %d frequencies with step 0.02, interval %.2f*2pi: signs %s' % (L2, f, sorted(signs(L, f*2*np.pi, 150))))
def coeffs(z, S):
    """exact coefficients (minors, 60 digits) of the function with the zeros z"""
    A = [[mp.expj(mp.mpf(l)*mp.mpc(w)) for l in S] for w in z]; n = len(S)
    C = [(-1)**j*mp.det(mp.matrix([[r[i] for i in range(n) if i != j] for r in A])) if n > 1 else mp.mpf(1) for j in range(n)]
    m = max(abs(v) for v in C); return [v/m for v in C]
def zeros_in_strip(S, C, w=2*np.pi, tol=1e-12):
    """different zeros in 0 <= Re x <= w: Newton from a grid in double precision, then every candidate is refined with 60 digits
    (in double precision one zero of a cluster is found several times; without the refinement the count is wrong)"""
    L = np.array(S); c = np.array([complex(v) for v in C]); f = lambda x: np.exp(1j*np.outer(x, L)) @ c; d = lambda x: np.exp(1j*np.outer(x, L)) @ (1j*L*c)
    X, Y = np.meshgrid(np.linspace(-.05, w+.05, 60), np.linspace(-14, 14, 90)); x = (X+1j*Y).ravel()
    with np.errstate(all='ignore'):
        for _ in range(60): x = x-f(x)/d(x)
        sc = np.exp(-np.outer(x.imag, L)) @ np.abs(c); ok = np.isfinite(x) & (np.abs(f(x)) < 1e-8*sc) & (x.real > -.01) & (x.real < w+.01) & (abs(x.imag) < 40)
    cand = []
    for z in x[ok]:
        if all(abs(z-y) > 1e-6 for y in cand): cand.append(z)
    r = []; T = [mp.mpf(l) for l in S]
    for z in cand:
        q = mp.mpc(z)
        for _ in range(9):
            e = [a*mp.expj(l*q) for a, l in zip(C, T)]; dq = mp.fsum(e)/mp.fsum(1j*l*v for l, v in zip(T, e)); q -= dq
        if abs(dq) < mp.mpf(10)**-35 and -tol <= q.real <= w+tol and all(abs(q-y) > mp.mpf(10)**-20 for y in r): r.append(q)
    return r
print('2. Theorem 12.4: number of zeros in the closed strip minus (n-1), functions with n-1 prescribed zeros in the strip')
for name, w in (('width 2pi/D', 2*np.pi), ('control: width 1.25*2pi/D', 1.25*2*np.pi)):
    m = {}; cnt = 0
    for t in range(170):
        n = int(rng.integers(2, 9)); e = rng.uniform(.03, .97); S = sorted([float(j) for j in range((n+1)//2)]+[j+e for j in range(n//2)])
        k = rng.integers(0, 3); re = rng.random(n-1)*2*np.pi if k == 0 else rng.integers(0, 2, n-1)*2*np.pi if k == 1 else rng.beta(.2, .2, n-1)*2*np.pi
        z = re+1j*rng.normal(0, 1.3, n-1)
        if n > 2 and min(abs(z[i]-z[j]) for i in range(n-1) for j in range(i)) < .05: continue
        m[n] = max(m.get(n, -9), len(zeros_in_strip(S, coeffs(z, S), w=w))-(n-1)); cnt += 1
    print('   %-26s %d functions, largest excess for n = 2..8: %s' % (name, cnt, [m[k] for k in sorted(m)]))
def q5(y, t, e):
    n = len(y); S = sorted([mp.mpf(j) for j in range((n+1)//2)]+[j+e for j in range(n//2)]); A = mp.matrix(n, n); B = mp.matrix(n, n)
    for i in range(n):
        for j in range(n): B[i, j] = mp.exp(-S[j]*y[i]); A[i, j] = B[i, j]*mp.expj(2*mp.pi*S[j]*t[i])
    return abs(mp.det(A))/abs(mp.det(B))
low = mp.mpf(10); ctrl = mp.mpf(10)
for t in range(150):
    n = int(rng.integers(2, 8)); e = mp.mpf(rng.uniform(.01, .99)); T = rng.integers(0, 2, n); y = [mp.mpf(v) for v in rng.normal(0, 1.5, n)]; cur = q5(y, T, e); st = .6
    if len(set(T)) == 1: continue
    for _ in range(25):
        z = [a+mp.mpf(rng.normal(0, st)) for a in y]
        v = q5(z, T, e)
        if v < cur: y, cur = z, v
        else: st *= .85
    low = min(low, cur)
    ctrl = min([ctrl]+[q5(y, T*rng.uniform(1.1, 3), e) for _ in range(6)])
print('3. Proposition 12.5: smallest quotient minus 1 =', mp.nstr(low-1, 5), '| control (second line at a distance between 1.1 and 3 times 2pi/D): smallest quotient', mp.nstr(ctrl, 5))
