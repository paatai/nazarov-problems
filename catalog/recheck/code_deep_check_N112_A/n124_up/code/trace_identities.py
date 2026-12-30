# Curated by Paata Ivanisvili
"""EXACT (rational arithmetic) proof of the trace identities of PROOFS.md (9.5) for every dimension N0<=N<=N1.     usage: python3 trace_identities.py N0 N1
Both sides are multilinear in the symmetric trace-free tensors, and these tensors are spanned (over C) by the powers u^{(j)} of null vectors, u.u=0.  So it suffices to take T_j=u^{(j)}:
  H_4=L_4 x^2 u u^T,   D_j=L_j [x^{j-2}u u^T-x^{j-1}(theta u^T+u theta^T)+(j/(j-1))x^j theta theta^T-(x^j/(j-1)) Id],   x=u.theta,   L_j=r_j d_j/(N^{j/2}(j-2)!)
(D_j is the spherical Hessian of the part of degree j of z).  Averages over the sphere: <prod_i (u_i.theta)^{p_i}>=(1/d_m) sum of prod_{i<k}(u_i.u_k)^{m_ik} over the pairings without
internal pairs, 2m=sum p_i; for given multiplicities m_ik there are prod p_i!/prod m_ik! of them.
With [A]=<tr A>/W_4, W_4=l_4^2 r_4^2 d_4/(24N^4) |T_4|^2, the program checks
 (a) [D_4 H_4]=3/4            (b) [H_4^2]=m_2            (c) [H_4^3]=m_3 tr(T_4^3)/|T_4|^2
 (d) [D_4 H_4^2]=m_3 phi_1(N+6) tr(T_4^3)/|T_4|^2,  [D_6 H_4^2]=-c_6 <T_6,T_4:_1T_4>/|T_4|^2,  [D_8 H_4^2]=0
 (e) [H_4^4]=(m_4/|T_4|^2)(8 S_1+16 S_2+36 S_3), S_1, S_2, S_3 = contractions with edge multiplicities (3,1,0), (2,2,0), (2,1,1) at every vertex
with the constants m_2, m_3, m_4, c_6, phi_1 of (9.5)."""
import sys, itertools
from fractions import Fraction as F
from math import factorial
def prod(it):
    r = F(1)
    for x in it: r *= x
    return r
def pairings(p):
    """dictionary {multiplicities (m_ik), i<k : number of pairings} for the powers p, no internal pairs"""
    k = len(p); E = list(itertools.combinations(range(k), 2)); out = {}
    def rec(e, left, m):
        if e == len(E):
            if not any(left):
                c = 1
                for q in p: c *= factorial(q)
                for q in m: c //= factorial(q)
                out[tuple(m)] = c
            return
        i, j = E[e]
        for a in range(min(left[i], left[j])+1):
            l = list(left); l[i] -= a; l[j] -= a; rec(e+1, l, m+[a])
    rec(0, list(p), []); return out
def average_trace(factors, N):
    """<tr prod_i M_i> as {edge multiplicities: coefficient}; M_i is a list of terms (coefficient, power of x_i, left vector, right vector), vectors 'u','t', or None for the identity"""
    k = len(factors); E = list(itertools.combinations(range(k), 2)); poly = {}
    for terms in itertools.product(*factors):
        c = prod(t[0] for t in terms); p = [t[1] for t in terms]; g = [0]*len(E); sel = [i for i in range(k) if terms[i][2] is not None]; ok = True
        if not sel: c *= N
        for n, i in enumerate(sel):
            j = sel[(n+1) % len(sel)]; a, b = terms[i][3], terms[j][2]            # right vector of factor i times left vector of factor j
            if a == 't' and b == 't': continue
            if a == 't': p[j] += 1
            elif b == 't': p[i] += 1
            elif i == j: ok = False                                                 # u.u=0
            else: g[E.index((min(i, j), max(i, j)))] += 1
        if ok: poly[(tuple(p), tuple(g))] = poly.get((tuple(p), tuple(g)), F(0))+c
    out = {}
    for (p, g), c in poly.items():
        d = prod(F(N+2*l) for l in range(sum(p)//2))
        for m, cnt in pairings(p).items():
            e = tuple(a+b for a, b in zip(m, g)); out[e] = out.get(e, F(0))+c*cnt/d
    return {e: c for e, c in out.items() if c != 0}
def check(N):
    r = {0: F(1)}
    for j in range(0, 8, 2): r[j+2] = -r[j]*F(j+1, j+N-1)
    d = lambda j: prod(F(N+2*l) for l in range(j))
    L = {j: r[j]*d(j)/(F(N)**(j//2)*factorial(j-2)) for j in (4, 6, 8)}
    H = [(L[4], 2, 'u', 'u')]
    D = {j: [(L[j], j-2, 'u', 'u'), (-L[j], j-1, 't', 'u'), (-L[j], j-1, 'u', 't'), (L[j]*F(j, j-1), j, 't', 't'), (-L[j]/(j-1), j, None, None)] for j in (4, 6, 8)}
    W4 = F(4*(N+2))**2*r[4]**2*d(4)/(24*F(N)**4)                                     # W_4/|T_4|^2
    ph = lambda s: 1-F(10, s)+F(36, s*(s+2))
    m2 = F(3, 4)/(1-F(6, N+4)+F(16, (N+4)*(N+6))); L4 = F(3*(N+2)*(N+4)*(N+6), 2*N*(N*N-1)); m3 = 4*L4*m2/(N+4); m4 = m2*L4**2/(2*(N+4)*(N+6))
    L6 = 15*d(6)/F(N)**6*F(N**3, 24*(N-1)*(N+1)*(N+3)); c6 = 12*L6*m2/((N+4)*(N+6))*ph(N+8)
    assert L[4] == L4 and L[6] == -L6
    # edges in the order 01,02,12 (three factors), 01,02,03,12,13,23 (four factors)
    assert average_trace([D[4], H], N) == {(4,): F(3, 4)*W4}
    assert average_trace([H, H], N) == {(4,): m2*W4}
    assert average_trace([H, H, H], N) == {(2, 2, 2): m3*W4}
    assert average_trace([D[4], H, H], N) == {(2, 2, 2): m3*ph(N+6)*W4}
    assert average_trace([D[6], H, H], N) == {(3, 3, 1): -c6*W4}
    assert average_trace([D[8], H, H], N) == {}
    t = average_trace([H]*4, N); cnt = {(3, 1, 0): 0, (2, 2, 0): 0, (2, 1, 1): 0}
    for (a, b, c, d_, e, f), v in t.items():
        kinds = {tuple(sorted(x, reverse=True)) for x in ((a, b, c), (a, d_, e), (b, d_, f), (c, e, f))}; assert len(kinds) == 1
        cnt[kinds.pop()] += v
    assert cnt == {(3, 1, 0): 8*m4*W4, (2, 2, 0): 16*m4*W4, (2, 1, 1): 36*m4*W4}
if __name__ == '__main__':
    N0, N1 = int(sys.argv[1]), int(sys.argv[2])
    for N in range(N0, N1+1): check(N)
    print('trace identities (a)-(e): proved for every N in [%d,%d]' % (N0, N1))
