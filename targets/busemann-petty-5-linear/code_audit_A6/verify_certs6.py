# Curated by Paata Ivanisvili
# Independent verification of the certificates of part A6 (n = 13), own derivation and own arithmetic; no common code with verify6.cpp.
#   usage: python3 verify_certs6.py ../code_A6/certs_n13.txt [part parts]
# Built on ../code_audit_A4/verify_certs4.py (Bernstein bounds in (D,c), Taylor expansion in rho, ball arithmetic).  New terms (constructor_A6.md, Section 2):
#   Phi + k0 - m3 rho^n - m5 rho^(n+2) + sum q (1-r^(n-1)) (rho^(a_i)-r^(a_i)):  added as an exact Laurent polynomial in rho with rational coefficients.
#   M_l - sum (q/2) P_l(t) (e e_i^T+e_i e^T):  for l <= L the numbers P_l(t) come from the three term recurrence in ball arithmetic with at least 2000 bits;
#   for l > L: |P_l(t)| <= B_L(t) = mean of (t^2+(1-t^2)x^2)^(L/2) for the density const (1-x^2)^((n-4)/2) on [-1,1] (Laplace integral, decreasing in l).
#   So sum over the terms with index i of (q/2) P_l(t) lies in [-C_i,C_i].  The matrix A(nu)+lam_L B(nu)-sum c_i (e e_i^T+e_i e^T) is affine in (c_0,...,c_3) and concave in nu,
#   if eta <= Z lam_L; so it is positive definite for all these values if it is so at the 2*2^4 vertices; the rest is as in verify_certs4.py (B(nu) > 0 at nu = +-nu_L).
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit_A4'))
import verify_certs4 as V4
from flint import arb, fmpq, ctx
W = V4.W; V1 = W.V1; q = W.q

def read6(fn):
    """the blocks of the file; the common part is parsed by read3, the new numbers are attached"""
    L = [l for l in open(fn) if not l.startswith('#') and l.strip()]; out = []; i = 0; tmp = []
    while i < len(L):
        n, k, near, nom, nt, nF = map(int, L[i].split()); m = 8+nom+nt+nF; blk = L[i:i+m]; i += m
        ex = [float(x) for x in L[i].split()]; i += 1; nT = int(L[i]); i += 1; tr = [L[i+j].split() for j in range(nT)]; i += nT
        assert len(ex) == 3; tmp.append((blk, ex, tr))
    fd = '/tmp/_audit_A6_%d.txt' % os.getpid(); open(fd, 'w').writelines(x for b, _, _ in tmp for x in b); C = W.read3(fd); os.remove(fd); assert len(C) == len(tmp)
    for c, (b, ex, tr) in zip(C, tmp):
        c.ex = ex; c.m3, c.m5, c.k0 = map(q, ex); c.tr = [(int(a), q(float(t)), q(float(w))) for a, t, w in tr]
        assert all(0 <= a < c.k and c.a[a] > 0 and -1 < t < 1 and w >= 0 for a, t, w in c.tr)
        if c.near: assert c.m3 == c.m5 == c.k0 == 0 and not c.tr
    return C

table3 = W.table
def table6(C, seg):
    T, kap, Ky, A2, G = table3(C, seg); add = {0: C.k0, C.n: -C.m3, C.n+2: -C.m5}; pm = 1-C.r**(C.n-1)
    for i, t, w in C.tr: a = C.a[i]; add[a] = add.get(a, fmpq(0))+w*pm; add[0] = add[0]-w*pm*C.r**a
    T[(0, 0, 0, 0)] = W.add(T[(0, 0, 0, 0)], add); return T, kap, Ky, A2, G
W.table = table6

def gegenbauer(n, t, L):                      # P_0,...,P_L at t: (l+n-2) P_{l+1} = (2l+n-2) t P_l - l P_{l-1}
    old = ctx.prec; ctx.prec = max(2000, 3*L); t = arb(t); P = [arb(1), t]
    for l in range(1, L): P.append(((2*l+n-2)*t*P[l]-l*P[l-1])/(l+n-2))
    ctx.prec = old; assert max(float(x.rad()) for x in P) < 1e-60; return P
def laplace_bound(n, t, l):                   # B_l for even l
    m = l//2; x = arb(t)**2; y = 1-x; s = arb(0); f = arb(1)
    for k in range(m+1):
        if k: f = f*(m-k+1)/k*(2*k-1)/(n-3+2*k)
        s += f*x**(m-k)*y**k
    return s.upper()
def spectral6(C):
    if not C.tr: return V4.spectral4(C)
    n, k = C.n, C.k; A = lambda M: [[arb(x) for x in r] for r in M]
    if not all(d > 0 for d in V1.minors(C.T0, list(range(1, k)))): return False, "l=0"
    T0, T1, s, t = A(C.T0), A(C.T1), [arb(x) for x in C.sig], [arb(x) for x in C.tau]; eta, Z = arb(C.eta), arb(C.Z); Om = arb(sum((o[2] for o in C.om), fmpq(0))); LM = 1024
    P = [gegenbauer(n, x, LM) for _, x, _ in C.tr]
    def pos(u, v, nu, c=None, extra=arb(0), skip=None):       # u*A(nu)+v*B(nu)-sum c_i (e e_i^T+e_i e^T)+extra*e e^T > 0 ?
        M = [[u*T0[i][j]+v*T1[i][j] for j in range(k)] for i in range(k)]
        for j in range(k):
            e = nu*(u*s[j]+v*t[j])-(c[j] if c else 0); M[0][j] = M[0][j]+e; M[j][0] = M[j][0]+e
        M[0][0] = M[0][0]+nu*nu*(u*eta-v*Z)+extra; idx = [i for i in range(k-1, -1, -1) if i != skip]
        return V1.ldl([[M[i][j] for j in idx] for i in idx])
    nu = arb(1); one = arb(1); nxt = 64
    for l in range(2, LM+1, 2):
        nu = -nu*(l-1)/(n-3+l); lam = arb(l*(l+n-2)); c = [arb(0)]*k
        for (i, _, w), p in zip(C.tr, P): c[i] = c[i]+arb(w)*p[l]/2
        if not (pos(one, lam, nu, c, Om, 1) if l == 2 else pos(one, lam, nu, c)): return False, "l=%d" % l
        if l == nxt:
            nxt *= 2; nb = abs(nu).upper(); B = [arb(0)]*k
            for i, x, w in C.tr: B[i] = B[i]+arb(w)*laplace_bound(n, x, l)/2
            B = [b.upper() for b in B]; I = [i for i in range(k) if B[i] > 0]
            if eta-Z*lam < 0 and all(pos(arb(0), one, x) for x in (nb, -nb)) and all(pos(one, lam, x, [sg[I.index(i)]*B[i] if i in I else arb(0) for i in range(k)]) for x in (nb, -nb) for sg in itertools.product((1, -1), repeat=len(I))):
                return True, "l<=%d one by one, l>%d by concavity and %d terms P_l" % (l, l, len(C.tr))
    return False, "tail"
W.spectral3 = spectral6; W.read3_old = W.read3

def main():
    import time
    fn = sys.argv[1]; part, parts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1); certs = read6(fn); good = tot = 0; t0 = time.time()
    if part == 0: print("# Curated by Paata Ivanisvili")
    for i, C in enumerate(certs):
        if i % parts != part: continue
        okS, msg = spectral6(C); skip = None; okN = True
        if C.near: skip = W.near_ball3(C); okN = skip is not None
        okP, nb, w = W.condP3(C, skip) if okS and okN else (False, 0, "")
        ok = okS and okN and okP; good += ok; tot += nb
        print("%d n=%d near=%d c=[%r,%r] r=%r R=%r m3=%r m5=%r k0=%r : %s  S: %s; %sP: %d boxes, largest %s" % (i, C.n, C.near, *C.fl, *C.ex, "VERIFIED" if ok else "NOT_VERIFIED", msg, ("ball: d=%s; " % (skip,)) if C.near else "", nb, "%.2e" % w if okP else w)); sys.stdout.flush()
    print("# part %d/%d: %d certificates in the file, %d verified in this part, %d boxes, %.0f s" % (part, parts, len(certs), good, tot, time.time()-t0))
if __name__ == "__main__": main()
