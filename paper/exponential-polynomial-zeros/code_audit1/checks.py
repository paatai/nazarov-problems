"""Independent numerical checks for paper audit 1 of paper/exponential-polynomial-zeros.
Written from the statements of the paper. Nothing here is used in a proof."""
import mpmath as mp, random, math
mp.mp.dps = 80
random.seed(20261222)
C0 = lambda R: R*mp.sqrt(random.random())*mp.expjpi(2*random.random())

# ---------------------------------------------------------------- 1. constants
print('1. constants')
print('  log(4e/60) =', mp.nstr(mp.log(4*mp.e/60), 8), '< -1.708 ;  log 60 - 1/4 =', mp.nstr(mp.log(60)-mp.mpf(1)/4, 8), '> 3.84 ;  721/450 =', mp.nstr(mp.mpf(721)/450, 6),
      '< 1.69 ;  3.84*190 =', 3.84*190, '> 721')
print('  beta+beta^2 =', mp.nstr(mp.mpf(1)/60+mp.mpf(1)/3600, 6), ';  64 e^4 =', mp.nstr(64*mp.e**4, 8), ';  1/4+1/16+1/3494+1/2-3/2 =', mp.nstr(mp.mpf(1)/4+mp.mpf(1)/16+mp.mpf(1)/3494-1, 6))
print('  (3500 pi/8 - 1)^2 =', mp.nstr((3500*mp.pi/8-1)**2, 8), '(Khovanskii-Yakovenko bound smaller than 3500 Delta r up to this n)')

# ---------------------------------------------------------------- 2. identity (2.1), multiple frequencies and multiple zeros
def polydiv_rem_interp(gderivs, nodes_mult):
    """coefficients of the polynomial of degree < n with given derivatives at nodes: gderivs[(mu,i)]"""
    n = len(gderivs)
    A = mp.matrix(n, n); b = mp.matrix(n, 1)
    for row, ((mu, i), val) in enumerate(gderivs):
        for k in range(n):
            A[row, k] = mp.ff(k, i)*mu**(k-i) if k >= i else 0
        b[row] = val
    return mp.lu_solve(A, b)
def divdiff(derivs, nodes):
    """Hermite divided difference on a list of nodes sorted so that equal nodes are adjacent; derivs(z,i) = i-th derivative"""
    m = len(nodes)
    T = [derivs(z, 0) for z in nodes]
    for s in range(1, m):
        for a in range(m-1, s-1, -1):
            if nodes[a] == nodes[a-s]: T[a] = derivs(nodes[a], s)/mp.factorial(s)
            else: T[a] = (T[a]-T[a-1])/(nodes[a]-nodes[a-s])
    return T[-1]
print('2. identity (2.1): max relative error')
for (mm, zz) in [([1,1,1],[1,1,1,1]), ([3],[2,1]), ([2,1,2],[3,1,2]), ([4,2],[5,3]), ([1]*6,[1]*8)]:
    mus = [C0(1) for _ in mm]; n = sum(mm)
    zs = [C0(1) for _ in zz]; N = sum(zz)
    w = C0(1)
    nodes = [z for z, m in zip(zs, zz) for _ in range(m)]+[w]
    # p(z) = sum c_{mu,i} z^i e^{mu z}: arbitrary element of V_Q; compare divided difference with sum F_k(w) p^(k)(0)
    c = {(a, i): C0(1) for a in range(len(mm)) for i in range(mm[a])}
    def p(z, d):   # d-th derivative
        return mp.fsum(c[a, i]*mp.fsum(mp.binomial(d, l)*mp.ff(i, l)*z**(i-l)*mus[a]**(d-l) for l in range(0, min(i, d)+1))*mp.exp(mus[a]*z) for (a, i) in c)
    lhs = divdiff(p, nodes)
    # G_w(x) = divided difference in v of e^{xv}  (Hermite-Genocchi); derivatives in x: v^i e^{xv}
    def Gder(x, i):
        return divdiff(lambda v, d: mp.fsum(mp.binomial(d, l)*mp.ff(i, l)*v**(i-l)*x**(d-l) for l in range(0, min(i, d)+1))*mp.exp(x*v), nodes)
    F = polydiv_rem_interp([((mus[a], i), Gder(mus[a], i)) for a in range(len(mm)) for i in range(mm[a])], None)
    rhs = mp.fsum(F[k]*p(mp.mpf(0), k) for k in range(n))
    print('  multiplicities of frequencies', mm, 'and of points', zz, ':', mp.nstr(abs(lhs-rhs)/abs(lhs), 3))

# ---------------------------------------------------------------- 3. n zeros in a disc of radius < (2 n!)^{1/n}
print('3. sum_k exp(w^k z): modulus of the n first zeros;  (2 n!)^(1/n);  pi(n-1)/2;  modulus/n')
def first_zero(n, b):
    A = mp.factorial(n+b)/mp.factorial(b)
    f = lambda u: mp.nsum(lambda j: 0, [0, 0]) + mp.fsum(mp.factorial(b)*u**j/mp.factorial(n*j+b) for j in range(0, 40))
    lo, hi = -2*A, mp.mpf(0)
    assert f(lo) < 0 < f(hi)
    for _ in range(120):
        m = (lo+hi)/2
        if f(m) < 0: lo = m
        else: hi = m
    return (-hi)**(mp.mpf(1)/n), (2*A)**(mp.mpf(1)/n)
for n in [2, 3, 4, 5, 10, 20, 50, 100, 300]:
    R, B = first_zero(n, 0)
    print('  n=%3d  %-10s %-10s %-10s %s' % (n, mp.nstr(R, 7), mp.nstr(B, 7), mp.nstr(mp.pi*(n-1)/2, 6), mp.nstr(R/n, 5)))

# ---------------------------------------------------------------- 4. g_b: n+b zeros, excess b+1
print('4. g_b(z) = sum_k w^{-bk} exp(w^k z): radius r of a disc about 0 with n+b zeros, r/n, (excess)/r; check |g_b(zero)|')
for n, b in [(3,0),(3,2),(5,2),(12,3),(12,11),(60,6),(60,30),(200,20),(200,199)]:
    R, B = first_zero(n, b)
    z = R*mp.expjpi(mp.mpf(1)/n)
    g = mp.fsum(mp.expjpi(-mp.mpf(2*b*k)/n)*mp.exp(mp.expjpi(mp.mpf(2*k)/n)*z) for k in range(n))
    scale = mp.exp(R)
    print('  n=%3d b=%3d  r=%-10s bound %-10s r/n=%-8s excess/r=%-8s |g|/e^r=%s' % (n, b, mp.nstr(R, 7), mp.nstr(B, 7), mp.nstr(R/n, 5), mp.nstr((b+1)/R, 4), mp.nstr(abs(g)/scale, 3)))

# ---------------------------------------------------------------- 5. the regular n-gon, large r: number of zeros on the n rays
print('5. zeros of sum_k exp(w^k z) on the rays arg z = pi(2l+1)/n, |z| < r (sign changes), compared with (n/pi) sin(pi/n) r')
for n, r in [(3, 60), (5, 80), (8, 60)]:
    h = lambda t: mp.re(mp.fsum(mp.exp(mp.expjpi(mp.mpf(2*k+1)/n)*t) for k in range(n)))
    cnt = 0; prev = h(mp.mpf(0)); steps = 40*r
    for i in range(1, steps+1):
        cur = h(mp.mpf(r)*i/steps)
        if cur*prev < 0: cnt += 1
        prev = cur
    print('  n=%d r=%d: %d zeros, expected %s' % (n, r, n*cnt, mp.nstr(n/mp.pi*mp.sin(mp.pi/n)*r, 6)))
