# Curated by Paata Ivanisvili
"""Tests with the functions psi of Corollaries 3 and 5: F a finite union of arcs, |F|=nu, l=log(1/rho), psi=exp(2l sum_{k>=1} chi_F^(k) z^k).
All Taylor coefficients come from the recursion for the exponential, 60 digits.  Tested, in logarithms:
 (1) cost_psi(K')^2 = D(K')/D({0}uK') against the least norm computed from the linear system for v (independent of the determinants);
 (2) Theorem 1 with r=1,2,3 and L>=0, both inequalities;   (3) (2.4) and cost_psi([1,L]) <= 2^L rho^{-2(1-nu)};
 (4) Lemma 2.4, second bound, and Lemma 2.5, both bounds;   (5) Theorem 4 / Corollary 5 with several long clusters (p=0..3) and r=1,2;
 (6) the exact value of sup|h^(N)| for the head K' (the extremal h) against Corollaries 3 and 5.
Usage: check_psi.py seed cases"""
import random, sys
import mpmath as mp
mp.mp.dps = 60
random.seed(int(sys.argv[1])); CASES = int(sys.argv[2])


def psi_coeffs(arcs, l, n):
    # arcs: list of (a,b) in units of the circle; chi^(k) = sum (e^{-2 pi i k a}-e^{-2 pi i k b})/(2 pi i k)
    c = [mp.mpc(0)]+[sum((mp.expjpi(-2*k*a)-mp.expjpi(-2*k*b)) for a, b in arcs)/(2j*mp.pi*k) for k in range(1, n+1)]
    d = [mp.mpc(1)]
    for k in range(1, n+1):
        d.append(2*l*sum(j*c[j]*d[k-j] for j in range(1, k+1))/k)
    return d


def G(d, S):
    return mp.matrix([[sum(mp.conj(d[s-m])*d[t-m] for m in range(min(s, t)+1)) for t in S] for s in S])


def ld(d, S):
    return mp.log(mp.re(mp.det(G(d, S)))) if S else mp.mpf(0)


def eigs(A):
    return [mp.re(x) for x in mp.eighe((A+A.H)/2, eigvals_only=True)]


def top(A, B):                                        # largest eigenvalue of the pencil (A,B)
    Li = mp.cholesky(B)**-1
    return max(eigs(Li*A*Li.H))


mx = {}
def rec(name, val):                                   # val <= 0 is claimed
    mx[name] = max(mx.get(name, mp.mpf(-10)**9), val)
    assert val <= mp.mpf(10)**-25, (name, val)


for case in range(CASES):
    q0 = random.randint(1, 3); pts = sorted(random.random() for _ in range(2*q0))
    arcs = [(mp.mpf(pts[2*i]), mp.mpf(pts[2*i+1])) for i in range(q0)]
    nu = sum(b-a for a, b in arcs)
    if random.random() < .5:                          # large sets
        arcs = [(b, a+1) if i == q0-1 else None for i, (a, b) in enumerate(arcs)]
        arcs = [(mp.mpf(pts[2*i+1]), mp.mpf(pts[2*i+2]) if 2*i+2 < 2*q0 else mp.mpf(pts[0])+1) for i in range(q0)]; nu = sum(b-a for a, b in arcs)
    l = mp.mpf(random.choice([.3, 1, 3, 8])); r = random.choice([1, 1, 2]); w = random.randint(0, 2); L = random.randint(0, 3)
    p = random.choice([0, 0, 1, 2, 3]); m = random.randint(0 if p else 1, 3)
    kinds = ["P"]*p+["s"]*m; random.shuffle(kinds)
    K, prev, xs, P = [], L, [], []
    for kd in kinds:
        width = w if kd == "s" else random.randint(2, 5)
        lo = prev+1
        if kd == "s" and len(xs) >= r:
            lo = max(lo, xs[len(xs)-r]+prev+1)
        x = lo+random.choice([0, 0, 1]); T = [0]+[t for t in range(1, width+1) if random.random() < .6]
        Kj = [x+t for t in T]; K.append((kd, Kj, prev)); prev = Kj[-1]
        (xs if kd == "s" else P).append(x)
        if prev > 40: break
    p = sum(k[0] == "P" for k in K); m = len(K)-p
    n = prev+w+1; d = psi_coeffs(arcs, l, n)
    head = list(range(1, L+1)); A = head+[k for _, B, _ in K for k in B]
    lc = lambda S: ld(d, S)-ld(d, [0]+S)
    # (1) least norm: v = sum_{k in {0}uA} c_k C_k, <v,C_0>=1, <v,C_k>=0
    Gr = G(d, [0]+A); e0 = mp.matrix(len(A)+1, 1); e0[0] = 1
    c = mp.lu_solve(Gr.T, e0); norm2 = mp.re(c[0])    # <v,v> = conj(c_0)<v,C_0>
    assert abs(mp.log(norm2)-lc(A)) < 1e-20
    rec("(1.1)-type bound: log cost^2 >= 0", -lc(A))
    npsi = 2*(1-nu)*l                                  # log of rho^{-2(1-nu)} >= log||psi||_2^2
    rec("||C_n||^2 <= rho^{-2(1-nu)}", mp.log(sum(abs(x)**2 for x in d))-npsi)
    if L:
        rec("cost([1,L]) <= 2^L rho^{-2(1-nu)}", lc(head)-2*L*mp.log(2)-2*npsi)
    bound = lc(head); AA = list(head)
    for kd, B, kap in K:
        step = lc(AA+B)-lc(AA); lt = mp.log(top(G(d, B), G(d, [b-kap-1 for b in B]))); det = ld(d, B)-ld(d, [b-kap-1 for b in B])
        rec("Lemma 2.4 second bound", step-lt); rec("Lemma 2.4 first bound", step-det); rec("second <= first", lt-det)
        if kd == "P":
            s = B[-1]-B[0]+1; lem = 2*((s-1)*mp.log(2))+2*npsi+npsi
            rec("Lemma 2.5 (quotient of the two bounds)", lt-lem); bound += lem
            G1 = max(eigs(G(d, B))); G0 = min(eigs(G(d, [b-kap-1 for b in B])))
            rec("Lemma 2.5 upper", mp.log(G1)-npsi); rec("Lemma 2.5 lower", -mp.log(G0)-2*(s-1)*mp.log(2)-2*npsi)
        AA += B
    ss = min(m, r)
    if p == 0:
        rec("Theorem 1, first inequality", lc(A)-bound-sum((ld(d, list(range(x, x+w+1))) for x in xs[len(xs)-ss:]), mp.mpf(0)))
    bound += ss*(w+1)*npsi
    rec("Theorem 4", lc(A)-bound)
    # (6) sup{|h^(N)|: head in K', int |h|^2 |Omega|^2 <= 2}: by duality it is sqrt2 rho^nu cost; compare with Corollaries 3 and 5
    N = prev+random.randint(0, 2); eps = 1 if L else 0
    lhs = mp.log(2)/2-nu*l+lc(A)/2
    cor = mp.log(2)/2+(L+sum(B[-1]-B[0] for kd, B, _ in K if kd == "P"))*mp.log(2)-l*(nu-(2*eps+3*p+ss*(w+1))*(1-nu))
    rec("Corollary 5 (p=0: Corollary 3)", lhs-cor)
print("seed", sys.argv[1], "cases", CASES, "- all assertions hold; largest value of (left side - right side), logarithms:")
for k, v in mx.items():
    print("  %-48s %s" % (k, mp.nstr(v, 5)))
