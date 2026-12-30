# Curated by Paata Ivanisvili
# Hostile audit of n129_C5: (5.4), (5.5), Lemma 5.2 and the sup norm inequality (5.1), own program, Arb arithmetic.
# I = [0,1], spread S = s*m.  A(x) = log|q_T(x)|-sum log|x-t_k| = log|I_Lambda(x,T)|+const.
#  g54 = max_x A(x*)-A(x)-sum log(1/|t_k-x*|)      (must be <= log C)
#  g55 = D_E(q_T;x*)-m log(1/cap E), E = P^{-1}([-1,1]) (equilibrium measure = pull back of the arcsine law; cap E = (2|lead|)^{-1/d})
import sys, random, math
sys.path.insert(0, '/tmp/pylib')
from flint import arb, acb, acb_mat, ctx
import numpy as np
ctx.prec = 2600
I1 = acb(0, 1)

def coeffs(lam, T):
    """cofactors: q_T(x) = sum_j c_j exp(i lam_j x) vanishes on T"""
    n = len(lam); m = n-1
    E = [[(I1*lam[j]*t).exp() for j in range(n)] for t in T]
    c = []
    for j in range(n):
        M = acb_mat([[E[k][i] for i in range(n) if i != j] for k in range(m)]) if m else None
        d = M.det() if m else acb(1)
        c.append(d if j % 2 == 0 else -d)
    return c

def lq(lam, c, x):
    v = acb(0)
    for l, a in zip(lam, c): v += a*(I1*l*x).exp()
    a = abs(v)
    return float(a.log()) if a > 0 else -1e300

def A(lam, c, T, x):
    return lq(lam, c, x)-sum(float(abs(x-t).log()) for t in T)

def sep(v, eps):
    """separate coinciding values by multiples of eps"""
    v = sorted(v); out = []
    for k, a in enumerate(v): out.append(arb(a)+arb(k)*eps)
    return out

def rand_list(rnd, m, s):
    n = m+1; S = s*m; kind = rnd.randint(0, 5)
    if kind == 0: l = [rnd.random() for _ in range(n)]
    elif kind == 1: k = rnd.randint(1, n-1); l = [0]*k+[1]*(n-k)
    elif kind == 2: l = [0]*(n-1)+[1]
    elif kind == 3: l = [j/(n-1) for j in range(n)]
    elif kind == 4: a = [rnd.random() for _ in range(3)]; l = [rnd.choice(a) for _ in range(n)]
    else: l = [rnd.betavariate(.3, .3) for _ in range(n)]
    lo, hi = min(l), max(l)
    if hi-lo < 1e-9: l[-1] = l[0]+1; lo, hi = min(l), max(l)
    return [S*(a-lo)/(hi-lo) for a in l], kind

def rand_E(rnd):
    """polynomial preimage inside [0,1]; returns (points of the discretised equilibrium measure, cap, membership test)"""
    while True:
        d = rnd.randint(1, 4)
        if d == 1:
            a = rnd.random(); b = rnd.random()
            if abs(a-b) < .03: continue
            a, b = min(a, b), max(a, b); P = np.poly1d([2/(b-a), -(a+b)/(b-a)])
        else:
            r = sorted(rnd.random() for _ in range(d))
            if min(r[i+1]-r[i] for i in range(d-1)) < .04: continue
            Q = np.poly1d(np.poly(r)); cr = np.real(Q.deriv().r)
            P = Q*(rnd.choice([1.0001, 1.5, 4, 30])/min(abs(Q(x)) for x in cr))
        M = max(12, 48//d); pts = []
        ok = True
        for k in range(M):
            w = np.roots((P-math.cos((2*k+1)*math.pi/(2*M))).coeffs)
            if np.max(np.abs(np.imag(w))) > 1e-7: ok = False; break
            pts += list(np.real(w))
        if not ok or min(pts) < 0 or max(pts) > 1: continue
        return sorted(pts), (1/(2*abs(P.coeffs[0])))**(1/d), P, d

if __name__ == '__main__':
    seed, trials, s, mmax = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    rnd = random.Random(seed); eps = arb('1e-9')
    b54 = (-9e9,); b55 = (-9e9,); n55 = 0
    for t in range(trials):
        m = rnd.randint(1, mmax)
        L, kind = rand_list(rnd, m, s); lam = sep(L, eps)
        pts, cap, P, d = rand_E(rnd)
        mode = rnd.randint(0, 4)
        if mode == 0: T = [rnd.choice(pts) for _ in range(m)]
        elif mode == 1: T = [pts[-1]]*m
        elif mode == 2: k = rnd.randint(0, m); T = [pts[0]]*k+[pts[-1]]*(m-k)
        elif mode == 3: a = [rnd.choice(pts) for _ in range(2)]; T = [rnd.choice(a) for _ in range(m)]
        else: T = [pts[min(len(pts)-1, int((j+.5)*len(pts)/m))] for j in range(m)]
        Ta = sep(T, eps); c = coeffs(lam, Ta)
        xs = [arb(x)+arb('3e-7') for x in np.linspace(0, 1, 15)]
        Av = [A(lam, c, Ta, x) for x in xs]; amin = min(Av)
        # int log|x-t_k| dw_E = log cap E exactly for t_k in E; A is smooth, so its mean over the discretised measure is accurate
        aw = [A(lam, c, Ta, arb(p)+arb('1.7e-7')) for p in pts]; mean = sum(aw)/len(aw)
        for i, x in enumerate(xs):
            sl = sum(-float(abs(x-u).log()) for u in Ta)
            g = Av[i]-amin-sl
            if g > b54[0]: b54 = (g, m, kind, mode, round(float(x), 3), [round(float(u), 3) for u in T])
            D = Av[i]-mean-sl
            if D/m > b55[0]: b55 = (D/m, m, kind, mode, d, round(float(x), 3), round(cap, 4))
        n55 += 1
    print('s=%.2f m<=%d cases=%d  max of (5.4) without log C: %.5f %s\n        max of (5.5)/m without log C: %.5f %s' % (s, mmax, n55, b54[0], b54[1:], b55[0], b55[1:]), flush=True)
