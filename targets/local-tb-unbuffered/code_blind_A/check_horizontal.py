"""Section 5, Step 2: algebra of exit links with horizontal necklaces (non-parallel pairs (g,A), (h,B)).
Cubes Q1 (contains P1,P2,P3) inside Q2 (contains P1..P5). Every P has a chain of balls; chain of P exits Q1 (if P in Q1)
and later Q2. Horizontal necklaces of Q1 (Q2) join the exit links of the P's in Q1 (Q2) and carry the flux of (b1_Q,b2_Q).
Check: T b1_Q = -A_Q chi_P on Q, T* b2_Q = -B_Q chi_P on Q for both cubes, for random data with sum N_Q(P)=0."""
import numpy as np
rng = np.random.default_rng(3)
u = np.array([1., -1, 1, -1]); one = np.ones(4)
balls = []                                             # (name, volume)
def new(name, vol): balls.append((name, vol)); return len(balls)-1
E, E2, rv = 7., 5., .02
Ps = range(5); inQ1 = [0, 1, 2]; chain = {}; ex = {}
for P in Ps:
    chain[P] = [new(("P", P), 1.0)]+[new(("c", P, i), rv) for i in range(1, 9)]
    ex[(P, 2)] = 6 if P % 2 else 7                       # last index inside Q2
    if P in inQ1: ex[(P, 1)] = 3
H = {}
for Q, mem in ((1, inQ1), (2, list(Ps))):
    for l in range(len(mem)-1): H[(Q, l)] = [new(("h", Q, l, i), rv) for i in range(5)]
nb = len(balls); n = 4*nb; w = np.repeat([b[1]/4 for b in balls], 4)
ip = lambda f, g: (w*f*g).sum()
def on(b, vec=one): f = np.zeros(n); f[4*b:4*b+4] = vec; return f
e1 = np.zeros(n); e2 = np.zeros(n); h1 = np.zeros(n); h2 = np.zeros(n)
for P in Ps:
    for k, b in enumerate(chain[P]):
        s, s2 = (1., 1.) if k == 0 else (E, E2)
        e1 += on(b, s*one); e2 += on(b, s*u); h1 += on(b, s2*one); h2 += on(b, s2*u)
def dual(b, F):                                         # dual to F*1, F*u on ball b
    v = balls[b][1]; return on(b, one)/(F*v), on(b, u)/(F*v)
def FR(fs, ns, beta, fp, npr, betap):
    K = np.zeros((n, n))
    for a in range(len(fs)):
        K += np.outer(beta[a], ns[a])
        for b in range(len(fp)):
            c1, c2 = ip(beta[a], fp[b]), ip(fs[a], betap[b]); assert abs(c1-c2) < 1e-9*(1+abs(c1)), (a, b, c1, c2)
            K -= c1*np.outer(npr[b], ns[a])
    for b in range(len(fp)): K += np.outer(npr[b], betap[b])
    for a in range(len(fs)):
        for c in range(len(fs)): assert abs(ip(ns[a], fs[c])-(a == c)) < 1e-9
    return K
# random data with zero total N on each cube
data = {}
for Q, mem in ((1, inQ1), (2, list(Ps))):
    g, A, h, B = rng.normal(size=(4, len(mem)))*np.array([[1], [9], [1], [9]])
    A -= (h*A-g*B).sum()/h.sum()                        # constant shift of A_Q: sum(hA-gB)=0
    data[Q] = dict(zip(mem, zip(g, A, h, B)))
K = np.zeros((n, n)); th = lambda b: on(b)
flux = {}
for Q, mem in ((1, inQ1), (2, list(Ps))):
    F = 0; flux[(Q, -1)] = 0
    for l, P in enumerate(mem):
        g, A, h, B = data[Q][P]; F += h*A-g*B; flux[(Q, l)] = F
    assert abs(F) < 1e-9
sval = lambda Q, l: flux[(Q, l)]/(E2*rv)
for (Q, l), hs in H.items():                            # horizontal links: T f=-s th_i+s th_{i+1}, T* f'=0
    for i in range(len(hs)-1):
        f, fp = E*(on(hs[i])+on(hs[i+1])), E2*(on(hs[i])+on(hs[i+1])); s = sval(Q, l)
        K += FR([f], [dual(hs[i], E)[0]], [-s*th(hs[i])+s*th(hs[i+1])], [fp], [dual(hs[i], E2)[0]], [np.zeros(n)])
for P in Ps:
    ch = chain[P]; t = [1/ip(th(ch[i+1]), h1) for i in range(8)]; t2 = [1/ip(th(ch[i+1]), e1) for i in range(8)]
    for i in range(8):
        b, bp = ch[i], ch[i+1]; reg = on(b)+on(bp)
        be = (-th(b) if i == 0 else -t[i-1]*th(b))+t[i]*th(bp); bq = (-th(b) if i == 0 else -t2[i-1]*th(b))+t2[i]*th(bp)
        s1, s2 = (1., 1.) if i == 0 else (E, E2)
        Qx = [Q for Q in (1, 2) if ex.get((P, Q)) == i]
        if not Qx:
            K += FR([e1*reg, e2*reg], dual(b, s1), [np.zeros(n), be], [h1*reg, h2*reg], dual(b, s2), [np.zeros(n), bq]); continue
        Q = Qx[0]; mem = inQ1 if Q == 1 else list(Ps); l = mem.index(P); g, A, h, B = data[Q][P]
        Hm = H[(Q, l-1)][-1] if l > 0 else None; Hp = H[(Q, l)][0] if l < len(mem)-1 else None
        Hs = [x for x in (Hm, Hp) if x is not None]
        f3 = g*e1*on(b)+A*e2*on(b)+sum(E*on(x) for x in Hs); f3p = h*h1*on(b)+B*h2*on(b)+sum(E2*on(x) for x in Hs)
        dq1, dq2 = dual(bp, E2); dp1, dp2 = dual(bp, E)
        psi = A*dq1-g*dq2; psip = B*dp1-h*dp2           # <psi,e1'>=A, <psi,e2'>=-g ; <psi',e1>=B, <psi',e2>=-h   (|P|=1)
        T3 = -A*t[i-1]*th(b)+psi; T3p = -B*t2[i-1]*th(b)+psip
        if Hm is not None: T3 = T3-sval(Q, l-1)*th(Hm)
        if Hp is not None: T3 = T3+sval(Q, l)*th(Hp)
        n3 = dual(Hs[0], E)[0]; m3 = dual(Hs[0], E2)[0]
        K += FR([e1*reg, e2*reg, f3], [*dual(bp, E), n3], [np.zeros(n), be, T3], [h1*reg, h2*reg, f3p], [*dual(bp, E2), m3], [np.zeros(n), bq, T3p])
T = lambda f: K@(w*f); Ts = lambda f: K.T@(w*f)
for Q, mem in ((1, inQ1), (2, list(Ps))):
    b1 = np.zeros(n); b2 = np.zeros(n); ins = np.zeros(n); tar1 = np.zeros(n); tar2 = np.zeros(n)
    for P in mem:
        g, A, h, B = data[Q][P]
        for i, b in enumerate(chain[P]):
            if i <= ex[(P, Q)]: b1 += (g*e1+A*e2)*on(b); b2 += (h*h1+B*h2)*on(b); ins += on(b)
        tar1 -= A*on(chain[P][0]); tar2 -= B*on(chain[P][0])
    for (R, l), hs in H.items():
        for b in hs:
            if R == Q: b1 += E*on(b); b2 += E2*on(b)
            if R <= Q: ins += on(b)                      # necklaces of the smaller cube also lie in Q
    print("Q%d: max|T b1+A chi| on Q = %.2e, max|T* b2+B chi| on Q = %.2e, max|T b1| outside Q = %.2f; <Tb1,b2>-<b1,T*b2>=%.1e"
          % (Q, np.abs((T(b1)-tar1)*ins).max(), np.abs((Ts(b2)-tar2)*ins).max(), np.abs(T(b1)*(1-ins)).max(), ip(T(b1), b2)-ip(b1, Ts(b2))))
