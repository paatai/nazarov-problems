# Curated by Paata Ivanisvili
"""EXACT (rational arithmetic) proof of the polynomial facts about the tail kernels, PROOFS.md R.8.     usage: python3 check_kernels.py
s=t^2, z=sqrt(1-s), w'_k=k^2 binom(k,k/2)/2^k, N_0=126 or 155.
 (T1) basic kernel, k=10,12: the coefficients p_i=(3/2)_i/i!(1+i/6) of F_k=s^{k/2}(1-3s/4)(1-s)^{-5/2} satisfy p_i>=w'_{k+2i}/w'_k for all i>=0
 (T2) kernel 1: the coefficients d_i of F=s^5(1-1.17s+.30s^2)(1-s)^{-5/2} satisfy d_i>=w'_{10+2i}/w'_10 for all i>=0
 (T3) F_c=F+N_0^{-5} sum_{i<=4}c_i(N_0 s)^i, truncated after s^20, has positive multipliers in the degrees 0,2,...,8 on the sphere of dimension N_0 (kernel 1: N_0=126, kernel 2: N_0=155)
 (T4) |F_c|<=F[1-(1-s)^m]^3+(A+B N_0 s)/N_0^5 on [0,1): (m,A,B)=(4,280,900) for kernel 1, (5,300,1100) for kernel 2
 (T5) the functions g of the three kernels are increasing and convex on [0,oo) ; g/y^8 decreases for kernel 1 ; (83+26y)(1+y)>=.8(100+83y+13y^2)"""
from flint import fmpq, fmpq_poly, arb
from math import comb, factorial
P = fmpq_poly
def nonneg(p): return all(p[i] >= 0 for i in range(p.degree()+1))
def rep(name, ok):
    print(('OK   ' if ok else 'FAIL ')+name, flush=True); assert ok, name
def poch(a, i):
    r = fmpq(1)
    for l in range(i): r *= a+l
    return r
w = lambda k: fmpq(k*k*comb(k, k//2), 2**k)
fl = lambda x: float(arb(x))
# (T1) p_0=1 and p_{i+1}/p_i=(i+3/2)(i+7)/((i+1)(i+6)) >= w'_{j+2}/w'_j=(j+2)(j+1)/j^2, j=k+2i
for k in (10, 12):
    i, j = P([0, 1]), P([k, 2]); d = (i+fmpq(3, 2))*(i+7)*j**2-(j+2)*(j+1)*(i+1)*(i+6)
    rep('(T1) k=%d: difference of the cross products = %s' % (k, ' + '.join('%s i^%d' % (d[l], l) for l in range(d.degree()+1))), nonneg(d))
# (T2) both identities are identities between rational functions of i of degree < 30, so 60 values prove them
d1 = lambda i: poch(fmpq(3, 2), i)/factorial(i)*(1+fmpq(13*i, 150)-fmpq(3*i, 10*i+5))
c52 = lambda i: poch(fmpq(5, 2), i)/factorial(i) if i >= 0 else fmpq(0)
rep('(T2) d_i=(3/2)_i/i!(1+13i/150-3i/(10i+5))', all(d1(i) == c52(i)-fmpq(117, 100)*c52(i-1)+fmpq(30, 100)*c52(i-2) for i in range(60)))
num = P([0, -15468, -544, 14705, 7650, 1183, 34])
rep("(T2) d_i-w'_{10+2i}/w'_10=binom(2i,i)4^{-i} i(34i^5+1183i^4+7650i^3+14705i^2-544i-15468)/(3150(i+1)(i+2)(i+3)(i+4))",
    all((d1(i)-w(10+2*i)/w(10))/fmpq(comb(2*i, i), 4**i) == num(fmpq(i))/(3150*(i+1)*(i+2)*(i+3)*(i+4)) for i in range(60)))
rep('(T2) the numerator is >=0 for i=0 and for i=1+u, u>=0', num(fmpq(0)) == 0 and nonneg(num(P([1, 1]))))
d2 = lambda i: poch(fmpq(3, 2), i)/factorial(i)*(1+fmpq(i, 6))
c = {126: [fmpq(x, 10**7) for x in (-2611183890, 30288395446, -25522178147, 6125890545, -494390536)], 155: [fmpq(x, 1000) for x in (-230045, 3015950, -2604016, 628559, -50478)]}
# (T3) (theta.theta')^{2j} has on degree 2i the multiplier (2j)!/(2^{j-i}(j-i)! prod_{l<i+j}(N_0+2l)); it is divided here by the one of (theta.theta')^{2i} and by N_0^{i-j}
for N0, dd in ((126, d1), (155, d2)):
    b = c[N0]+[dd(j-5)/fmpq(N0)**(j-5) for j in range(5, 21)]; res = []
    for i in range(5):
        tot = fmpq(0)
        for j in range(i, 21):
            m = b[j]*fmpq(factorial(2*j), factorial(2*i)*2**(j-i)*factorial(j-i))
            for l in range(2*i, i+j): m *= fmpq(N0, N0+2*l)
            tot += m
        res.append(tot)
    rep('(T3) N_0=%d: multipliers %s' % (N0, ', '.join('%.6f' % fl(x) for x in res)), all(x > 0 for x in res))
# (T4) multiplied by N_0^5 z^5
def positive(p):
    """p>0 on [0,1]: bisection; on a subinterval all partial sums of the coefficients of p(a+(b-a)x) are >0 (Abel summation)"""
    st = [(fmpq(0), fmpq(1), 0)]; cnt = 0
    while st:
        a, b, k = st.pop(); q = p(P([a, b-a])); s = fmpq(0); ok = True; cnt += 1
        for i in range(q.degree()+1):
            s += q[i]
            if s <= 0: ok = False; break
        if ok: continue
        if k > 14: return False, cnt
        m = (a+b)/2; st += [(a, m, k+1), (m, b, k+1)]
    return True, cnt
z = P([0, 1]); s = 1-z*z
for N0, base, m, A, B in ((126, 1-fmpq(117, 100)*s+fmpq(30, 100)*s*s, 4, 280, 900), (155, 1-fmpq(3, 4)*s, 5, 300, 1100)):
    S = N0*s; F5 = S**5*base; corr = sum((c[N0][i]*S**i for i in range(5)), P([0])); up = F5*(1-z**(2*m))**3+(A+B*S)*z**5
    for sg in (1, -1):
        q = up-sg*(F5+corr*z**5); k = 0
        while q(fmpq(0)) == 0: q = P([q[i] for i in range(1, q.degree()+1)]); k += 1
        ok, cnt = positive(q); rep('(T4) N_0=%d, sign %+d (factor z^%d cancelled): %d subintervals' % (N0, sg, k, cnt), ok)
# (T5) g=A(y)/(1+y)^m: numerators of g' and g''
y = P([0, 1])
def incconv(A, m, name):
    e1 = A.derivative()*(1+y)-m*A; e2 = e1.derivative()*(1+y)-(m+1)*e1; rep('(T5) %s: increasing and convex (coefficients >=0)' % name, nonneg(e1) and nonneg(e2))
incconv(y**5*(4+y), 4, 'kernel 0, k=10'); incconv(y**6*(4+y), 5, 'kernel 0, k=12')
A1 = y**5*(100+83*y+13*y*y)*((1+y)**4-1)**3; incconv(A1, 17, 'kernel 1'); incconv(y**5*(4+y)*((1+y)**5-1)**3, 19, 'kernel 2')
rep('(T5) kernel 1: g/y^8 decreasing', nonneg(8*A1*(1+y)-(A1.derivative()*(1+y)-17*A1)*y))
rep('(T5) (83+26y)(1+y)>=.8(100+83y+13y^2)', nonneg(10*(83+26*y)*(1+y)-8*(100+83*y+13*y*y)))
print('ALL OK')
