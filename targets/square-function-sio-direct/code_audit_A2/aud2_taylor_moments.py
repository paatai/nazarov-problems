# Curated by Paata Ivanisvili
# Section 8.4 of constructor_A2.md, for two DIFFERENT random radial profiles and degrees n = 1, 3, 5, non-integer s:
#   c_k = Phi_0 of the k-th Taylor term,  d_k = its Phi_1 (weight log|u|+log|v|+log sin(theta)).  Claim: both vanish for all k >= 1.
# Own program: the k-th directional derivative (v.grad)^k [rho1(|u|) Y(u)] summed over an orthonormal basis of harmonics is
#   (d/de)^k [ rho1(|u+e v|) P_n( cos angle(u+e v, v) ) ] at e = 0   (addition theorem), computed with truncated power series.
import mpmath as mp, random
mp.mp.dps = 20; random.seed(5)
def smul(a, b): return [mp.fsum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))]
def spow(a, al):                      # power series a^al, a[0] > 0
    b = [a[0]**al]
    for k in range(1, len(a)): b.append(mp.fsum((al*i-(k-i))*a[i]*b[k-i] for i in range(1, k+1))/(k*a[0]))
    return b
def slog(a):
    b = [mp.log(a[0])]
    for k in range(1, len(a)): b.append((a[k]-mp.fsum(i*b[i]*a[k-i] for i in range(1, k))/k)/a[0])
    return b
def sexp(a):
    b = [mp.exp(a[0])]
    for k in range(1, len(a)): b.append(mp.fsum(i*a[i]*b[k-i] for i in range(1, k+1))/k)
    return b
def gegen(n, d, c):                   # zonal polynomial of S^{d-1}, P_n(1)=1, argument a power series
    one = [mp.mpf(1)]+[mp.mpf(0)]*(len(c)-1); p, q = one, c
    if n == 0: return p
    for j in range(1, n):             # (j+d-2) P_{j+1} = (2j+d-2) c P_j - j P_{j-1}
        cq = smul(c, q); p, q = q, [((2*j+d-2)*cq[i]-j*p[i])/mp.mpf(j+d-2) for i in range(len(c))]
    return q
def profile():                        # exp(-(a (log r - b))^2) (1 + e log r + f log^2 r): a fast decaying smooth function of log r
    a, b, e, f = 2+random.random(), random.random()/4, random.random(), random.random()-.5
    val = lambda L: mp.exp(-(a*(L-b))**2)*(1+e*L+f*L*L)
    def ser(L):
        m = [L[0]-b]+L[1:]; g = sexp([-a*a*x for x in smul(m, m)]); L2 = smul(L, L)
        return smul(g, [(1 if i == 0 else 0)+e*L[i]+f*L2[i] for i in range(len(L))])
    return val, ser
K = 5
# Quadrature: trapezoidal rule in L = log r and in y, cos(theta) = tanh y; the integrands are analytic and decay exponentially,
# so the rule converges geometrically. Each case is computed with two step sizes; the size of c_k at the finer step is the test.
def trap(lim, h):
    N = int(mp.ceil(lim/h)); return [(j*h, h) for j in range(-N, N+1)]
def moments(d, s, n, s1, v2, hL, hY):
    Lu = trap(mp.mpf(4), hL); Y = trap(38/(s-1), hY)
    I0 = [mp.fsum(w*v2(L)*mp.exp((k+s)*L) for L, w in Lu) for k in range(K+1)]
    I1 = [mp.fsum(w*L*v2(L)*mp.exp((k+s)*L) for L, w in Lu) for k in range(K+1)]
    c = [mp.mpf(0)]*(K+1); e = [mp.mpf(0)]*(K+1); Aabs = [mp.mpf(0)]*(K+1)
    for y, wy in Y:
        co, si = mp.tanh(y), 1/mp.cosh(y); wt = wy*si**(s-1)      # sin^{s-2} d theta = sech^{s-1} dy
        for L, wl in Lu:
            r = mp.exp(L)                                          # |u+e v|^2 = r^2 + 2 e r co + e^2 with |v| = 1
            R2 = [r*r, 2*r*co, mp.mpf(1)]+[mp.mpf(0)]*(K-2); Ls = [x/2 for x in slog(R2)]
            num = [r*co, mp.mpf(1)]+[mp.mpf(0)]*(K-1); cs = smul(num, spow(R2, mp.mpf(-1)/2)); g = smul(s1(Ls), gegen(n, d, cs))
            W = wt*wl*mp.exp(s*L); lg = L+mp.log(si)
            for k in range(1, K+1):
                c[k] += W*g[k]; e[k] += W*lg*g[k]; Aabs[k] += abs(W*g[k])
    return [(c[k]*I0[k], e[k]*I0[k]+c[k]*I1[k], Aabs[k]*abs(I0[k])) for k in range(1, K+1)]
for d, s, n in ((3, mp.mpf(2), 3), (2, mp.mpf('1.7'), 1), (3, mp.mpf('2.5'), 3), (4, mp.mpf('2.7'), 5)):
    v1, s1 = profile(); v2, s2 = profile()
    a = moments(d, s, n, s1, v2, mp.mpf(1)/4, mp.mpf(1)/2); b = moments(d, s, n, s1, v2, mp.mpf(1)/8, mp.mpf(1)/4)
    print('d=%d s=%s n=%d   relative to the integral of the absolute value:' % (d, mp.nstr(s, 3), n), flush=True)
    for k in range(1, K+1):
        print('   k=%d  Phi_0: coarse %s, fine %s    Phi_1: coarse %s, fine %s' % ((k,)+tuple(mp.nstr(abs(x), 2) for x in
              (a[k-1][0]/a[k-1][2], b[k-1][0]/b[k-1][2], a[k-1][1]/a[k-1][2], b[k-1][1]/b[k-1][2]))), flush=True)
