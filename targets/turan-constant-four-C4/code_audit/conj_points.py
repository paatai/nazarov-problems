# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Theorem 1.1: first conjugate point of H_Lambda, Lambda = Lambda(K,1,N).
# phi = fundamental solution (divided difference of e^{i lambda x}); the space of functions with a zero of
# order >= n-s at 0 is span(phi,phi',..,phi^{(s-1)}); a zero of order s at x exists iff
# H_s(x) = det(phi^{(i+j)}(x))_{i,j<s} = 0.  Theorem 1.1 (with multiplicities) says H_s != 0 on (0,2 pi).
# Ball arithmetic (Arb): signs on the grid are certified; the grid is fine compared with the zeros.
import sys, random
sys.path.insert(0, '/tmp/pylib')
from flint import arb, acb, acb_mat, ctx

def lam_list(K, N):
    return [k + (j - arb(N - 1) / 2) for j in range(N) for k in K]

def signs(lams, x, smax):
    n = len(lams)
    I = acb(0, 1)
    w = []
    for j in range(n):
        q = acb(1)
        for l in range(n):
            if l != j:
                q *= I * (lams[j] - lams[l])
        w.append((I * lams[j] * x).exp() / q)
    d = []
    pw = [acb(1)] * n
    for r in range(2 * smax - 1):
        s = acb(0)
        for j in range(n):
            s += w[j] * pw[j]
        d.append(s)
        pw = [pw[j] * I * lams[j] for j in range(n)]
    out = []
    for s in range(1, smax + 1):
        M = acb_mat([[d[i + j] for j in range(s)] for i in range(s)])
        v = M.det().real
        out.append(1 if v > 0 else (-1 if v < 0 else 0))
    return out

def first_conj(K, N, xmax, step):
    lams = lam_list(K, N)
    n = len(lams)
    smax = max(1, n // 2)
    pi = arb.pi()
    x = step
    base = None
    while x <= xmax + 1e-12:
        sg = signs(lams, 2 * pi * arb(x), smax)
        want = [(-1) ** (s * (s - 1) // 2) for s in range(1, smax + 1)]
        for s in range(1, smax + 1):
            if sg[s - 1] == 0:
                return x, s, 'undecided'
            if sg[s - 1] != want[s - 1]:
                return x, s, 'sign'
        x += step
    return None, None, 'none up to xmax'

def refine(K, N, x, step, s):
    lams = lam_list(K, N); smax = max(1, len(lams) // 2)
    lo, hi = x - step, x
    want = [(-1) ** (r * (r - 1) // 2) for r in range(1, smax + 1)]
    for _ in range(24):
        mid = (lo + hi) / 2
        sg = signs(lams, 2 * arb.pi() * arb(mid), smax)
        if all(sg[r] == want[r] for r in range(smax)):
            lo = mid
        else:
            hi = mid
    return hi

def symK(k, rnd, mode):
    # k different numbers in (-1/2,1/2), K = -K
    h = k // 2
    while True:
        if mode == 0:
            a = sorted(rnd.uniform(0.002, 0.498) for _ in range(h))
        elif mode == 1:   # tight cluster
            a = sorted(rnd.uniform(0.001, 0.03) for _ in range(h))
        elif mode == 2:   # near the ends +-1/2
            a = sorted(rnd.uniform(0.45, 0.499) for _ in range(h))
        else:             # mixture
            a = sorted(rnd.choice([rnd.uniform(0.001, 0.03), rnd.uniform(0.2, 0.3), rnd.uniform(0.47, 0.4995)]) for _ in range(h))
        ok = all(a[i + 1] - a[i] > 1e-3 for i in range(h - 1))
        if ok:
            break
    K = [arb(-t) for t in a] + ([arb(0)] if k % 2 else []) + [arb(t) for t in a]
    return K, a

if __name__ == '__main__':
    ctx.prec = 700
    seed = int(sys.argv[1]); trials = int(sys.argv[2]); kmin = int(sys.argv[3]); kmax = int(sys.argv[4]); Nmax = int(sys.argv[5])
    rnd = random.Random(seed)
    step = 0.02
    for k in range(kmin, kmax + 1):
        for N in range(1, Nmax + 1):
            if k * N < 2:
                continue
            best = (9e9, None, None)
            und = 0
            for t in range(trials):
                mode = t % 4
                K, a = symK(k, rnd, mode)
                x, s, why = first_conj(K, N, 0.62 * k + 0.6, step)
                if why == 'undecided':
                    und += 1
                if x is not None and x - step < best[0]:
                    x = refine(K, N, x, step, s)
                    if x < best[0]:
                        best = (x, s, [round(v, 4) for v in a])
            print('k=%d N=%d n=%d trials=%d  min first conjugate point/(2 pi) = %.6f, s=%s, K+=%s, undecided=%d' %
                  (k, N, k * N, trials, best[0], best[1], best[2], und), flush=True)
