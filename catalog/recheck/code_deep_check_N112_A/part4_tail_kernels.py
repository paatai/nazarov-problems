# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854, Section 25 "Positive kernels for the tail": exact check (rationals) of both corrected tenth-order kernels.
#  N0=126: F=s^5(1-1.17s+.30s^2)/(1-s)^{5/2};  N0=155: F=s^5(1-3s/4)/(1-s)^{5/2};  F_c=F+N0^{-5} sum c_i (N0 s)^i
#  (a) coefficients of F dominate w'_{10+2i}/w'_{10}, w'_j=j^2 binom(j,j/2)2^{-j}; (b) F_c is a positive semidefinite kernel on S^{N0-1}
#  (degrees 0..8 through the truncation at s^20, higher degrees trivially), hence on all smaller spheres; (c) the absolute bounds.  Usage: python3 part4_tail_kernels.py
from flint import fmpq, fmpq_poly, fmpz
from math import factorial as f, comb
Q = fmpq
def rf(a, i):
    r = Q(1)
    for k in range(i): r *= a+k
    return r
def wp(j): return Q(j*j*comb(j, j//2), 2**j)
def coefF(num, i):     # coefficient of s^{5+i} of s^5 num(s)(1-s)^{-5/2}
    return sum((num[k]*rf(Q(5, 2), i-k)/f(i-k) for k in range(len(num)) if i >= k), Q(0))
A = [Q(1), Q(-117, 100), Q(30, 100)]; B = [Q(1), Q(-3, 4)]
for i in range(0, 400):
    d = rf(Q(3, 2), i)/f(i)*(1+Q(13*i, 150)-Q(3*i, 10*i+5)); assert coefF(A, i) == d
    diff = (coefF(A, i)-wp(10+2*i)/wp(10))/(Q(comb(2*i, i))/4**i)
    P = Q(i*(34*i**5+1183*i**4+7650*i**3+14705*i**2-544*i-15468), 3150*(i+1)*(i+2)*(i+3)*(i+4)); assert diff == P and diff >= 0
    assert coefF(B, i) >= wp(10+2*i)/wp(10)
    assert coefF(B, i) == rf(Q(3, 2), i)/f(i)*Q(i+6, 6)
print('(a) printed coefficient formulas verified for i<400; polynomial in i has positive coefficients at i=1+u:',
      all(c > 0 for c in fmpq_poly([-15468, -544, 14705, 7650, 1183, 34])(fmpq_poly([1, 1])).coeffs()))
# for the second kernel: ratio test for all i: coefF(B,i) = C(2i,i)4^-i (2i+1)(i+6)/6, w'_{10+2i}/w'_10: difference polynomial
# w'_{10+2i}/w'_{10}=((5+i)/5)^2 C(10+2i,5+i)/(C(10,5)4^i); C(10+2i,5+i)/C(2i,i)= prod_{k=1}^{5} (2i+2k)(2i+2k-1)/(i+k)^2 = prod 2(2i+2k-1)/(i+k)
u = fmpq_poly([0, 1]); num = fmpq_poly([1]); den = fmpq_poly([1])
for k in range(1, 6): num *= fmpq_poly([2*(2*k-1), 4]); den *= fmpq_poly([k, 1])
lhs = fmpq_poly([1, 2])*fmpq_poly([6, 1])*den*Q(25*comb(10, 5)); rhs = 6*fmpq_poly([5, 1])**2*num; D = lhs-rhs
print('    second kernel: difference polynomial in i, coefficients >=0:', [str(c) for c in D.coeffs()], all(c >= 0 for c in D(fmpq_poly([1, 1])).coeffs()) and D(Q(0)) >= 0)
def multipliers(num, c, N0, terms=16):
    b = c+[coefF(num, i)/Q(N0)**i for i in range(terms)]      # b_j, polynomial = N0^-5 sum b_j (N0 s)^j, j<=4+terms
    out = []
    for i in range(5):
        s = Q(0)
        for j in range(i, len(b)):
            p = Q(1)
            for l in range(2*i, i+j): p *= Q(N0, N0+2*l)
            s += b[j]*Q(f(2*j), f(2*i)*2**(j-i)*f(j-i))*p
        out.append(s)
    return out
c1 = [Q(v, 10**7) for v in (-2611183890, 30288395446, -25522178147, 6125890545, -494390536)]; c2 = [Q(v, 10**3) for v in (-230045, 3015950, -2604016, 628559, -50478)]
m1 = multipliers(A, c1, 126); m2 = multipliers(B, c2, 155); fl = lambda q: float(q.p)/float(q.q)
print('(b) N0=126: normalized multipliers in degrees 0,2,4,6,8:', ['%.4f' % fl(v) for v in m1], ' printed: >178,1,22,1,7 :', all(v > t for v, t in zip(m1, (178, 1, 22, 1, 7))))
print('    N0=155:                                            ', ['%.4f' % fl(v) for v in m2], ' printed: >178,.452,30,1.438,8.25 :', all(v > t for v, t in zip(m2, (178, Q(452, 1000), 30, Q(1438, 1000), Q(825, 100)))))
# check of the multiplier formula itself: expansion of t^{2j} on S^{N-1} by the recurrence for even powers (Laplacian): t^{2j} = sum_i a_{j,i} P_{2i}, P normalized 1 at 1
def expand(N, J):
    # monic harmonic polynomials: use E t^{2j} P_{2i}: compute through c_{j,k}: zonal polynomials Z_{2i}(t) with leading coefficient 1; t^{2j}=sum beta_{j,i} Z_{2i}
    # Z_{2i} eigenfunction of L p=(1-t^2)p''-(N-1)t p' with eigenvalue -2i(2i+N-2)
    x = fmpq_poly([0, 1]); Z = []
    for i in range(J+1):
        co = [Q(0)]*(2*i+1); co[2*i] = Q(1)
        for k in range(2*i, 1, -2): co[k-2] = -co[k]*k*(k-1)/(Q(2*i*(2*i+N-2))-(k-2)*(k-2+N-2))
        Z.append(fmpq_poly(co))
    beta = []
    for j in range(J+1):
        p = x**(2*j); r = [Q(0)]*(J+1)
        for i in range(j, -1, -1):
            r[i] = p[2*i]; p = p-Z[i]*r[i]
        assert p == 0; beta.append(r)
    return beta
N = 126; be = expand(N, 8)
okf = all(be[j][i] == Q(f(2*j), f(2*i)*2**(j-i)*f(j-i))*Q(1, N**(j-i))*(lambda p: p)(__import__('functools').reduce(lambda a, l: a*Q(N, N+2*l), range(2*i, i+j), Q(1))) for j in range(9) for i in range(j+1))
print('    multiplier formula checked against the harmonic expansion of t^{2j}, j<=8:', okf)
# (c) |F_c| <= F [1-(1-s)^k]^3 + (al+be N0 s)/N0^5, k=4 or 5; z=sqrt(1-s), s=1-z^2; multiply by z^5 N0^5
def pos(p, depth=0, l=Q(0), r=Q(1)):
    D = p.degree(); a = p(fmpq_poly([l, r-l])); rev = fmpq_poly([a[i] for i in range(D+1)][::-1]); sh = rev(fmpq_poly([1, 1]))
    if all(sh[i] >= 0 for i in range(D+1)) and p(l) >= 0 and p(r) >= 0: return 1
    if depth > 18: return -10**9
    m = (l+r)/2; return pos(p, depth+1, l, m)+pos(p, depth+1, m, r)
z = fmpq_poly([0, 1]); s = 1-z*z
for name, num, c, N0, k, al, bb in (('N0=126', A, c1, 126, 4, 280, 900), ('N0=155', B, c2, 155, 5, 300, 1100)):
    Fz = (N0*s)**5*sum((num[i]*s**i for i in range(len(num))), fmpq_poly([0]))       # F z^5 N0^5
    C = sum((c[i]*(N0*s)**i for i in range(5)), fmpq_poly([0])); aff = al+bb*N0*s; cut = (1-z**(2*k))**3
    up = aff*z**5-C*z**5+Fz*(cut-1); lo = aff*z**5+C*z**5+Fz*(cut+1)
    v = 0
    while up[v] == 0: v += 1
    upd = fmpq_poly([up[i] for i in range(v, up.degree()+1)])
    print('(c) %s: upper sign pieces %d (after cancelling z^%d), lower sign pieces %d' % (name, pos(upd), v, pos(lo)))
    assert pos(upd) > 0 and pos(lo) > 0
print('ALL OK')
