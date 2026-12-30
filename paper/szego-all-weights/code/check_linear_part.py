# Curated by Paata Ivanisvili
# Evidence only. Theorem 1.3 for A = (4-x^2)^2 (k = 2, zeros at both ends): solve the system of Proposition 6.1(b)
# and compare the next pair with the recursion b(S)x = 0, b(z) = (z^2-1)^2.
import mpmath as mp
mp.mp.dps = 40
A = [mp.mpf(16), 0, mp.mpf(-8), 0, mp.mpf(1)]                        # coefficients of A, increasing powers
cat = lambda n: mp.mpf(0) if n % 2 else mp.binomial(n, n//2)/(n//2+1)  # moments of sigma_0
nu = [sum(A[i]*cat(i+j) for i in range(5)) for j in range(8)]
def pmul(a, b):
    r = [mp.mpc(0)]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b): r[i+j] += u*v
    return r
def moments(q, p, n):
    """c_0..c_n of the matrix with q_0,q_1,... and p_1,p_2,... (enough entries given)"""
    N = len(q); v = [mp.mpf(0)]*N; v[0] = mp.mpf(1); c = [mp.mpf(1)]
    for _ in range(n):
        w = [q[i]*v[i]+(p[i-1]*v[i-1] if i else 0)+(p[i]*v[i+1] if i+1 < N else 0) for i in range(N)]
        v = w; c.append(v[0])
    return c
def zeta(l): return (l-mp.sqrt(l-2)*mp.sqrt(l+2))/2
# K_A(l) = sum a_j zeta^(j+1), A = sum a_j P_j;  x^4 = P4+3P2+2, x^2 = P2+1
def K(l): z = zeta(l); return (16-8+2)*z+(-8+3)*z**3+z**5
def psi(q0, p1, q1, p2, g):
    c = moments([q0, q1, mp.mpf(0)], [p1, p2], 4)
    L = lambda h: sum(h[i]*c[i] for i in range(len(h)))
    def rho(ls):
        r = [mp.mpc(1)]
        for l in ls: r = pmul(r, [abs(l)**2, -2*mp.re(l), mp.mpf(1)])
        return r
    def F(*v):
        ls = [mp.mpc(v[0], v[1]), mp.mpc(v[2], v[3])]; R = rho(ls); r = nu[0]/mp.re(L(R)); out = []
        for i in (0, 1):
            h = pmul([mp.mpc(1)], [mp.conj(ls[i]), mp.mpc(-1)])     # (x-l)(x-lbar)/(l-x) = lbar-x
            o = ls[1-i]; h = pmul(h, [abs(o)**2, -2*mp.re(o), mp.mpf(1)])
            e = r*L(h)-K(ls[i]); out += [mp.re(e), mp.im(e)]
        return out
    s = mp.findroot(F, g, tol=1e-28, maxsteps=60); ls = [mp.mpc(s[0], s[1]), mp.mpc(s[2], s[3])]
    R = [mp.re(t) for t in rho(ls)]; r = nu[0]/mp.re(L(R)); R = [r*t for t in R]
    for j in (1, 2): c.append((nu[j]-sum(R[i]*c[i+j] for i in range(4)))/R[4])
    c0 = moments([q0, q1, mp.mpf(0)], [p1, p2], 5)[5]; q2 = (c[5]-c0)/(p1*p2)**2
    c1 = moments([q0, q1, q2, mp.mpf(0)], [p1, p2, mp.mpf(0)], 6)[6]
    return ls, q2, mp.sqrt((c[6]-c1)/(p1*p2)**2)
if __name__ == '__main__':
    print('A = (4-x^2)^2: |next pair - linear part|/|s-s0| for |s-s0| = 1e-2,...,1e-5')
    # x_j = u_j + (-1)^j v_j with u, v decreasing in j: small gaps at both ends, no point masses
    for (u, du, v, dv) in ((0.2, -1, 0.2, -1), (0.0, -1, 0.3, -0.6), (0.4, -0.7, 0.0, -1.0)):
        e = mp.mpf('1e-2'); k = e**(mp.mpf(1)/3); g = (2+k/9, k/3, -2-k/9, k/3); out = []; n = 0
        while e > mp.mpf('0.9e-5'):
            x = [e*(u+du*(j-1)/3+(-1)**j*(v+dv*(j-1)/3)) for j in range(1, 5)]; nx = mp.sqrt(sum(t*t for t in x))
            ls, q2, p3 = psi(x[0], 1+x[1]/2, x[2], 1+x[3]/2, g)
            if n % 10 == 0: out.append(mp.nstr(mp.sqrt((q2-2*x[2]+x[0])**2+(2*(p3-1)-2*x[3]+x[1])**2)/nx, 3)+('' if min(abs(l.imag) for l in ls) > e else '*'))
            h = mp.mpf(10)**(-mp.mpf(1)/10); m = h**(mp.mpf(1)/3); e *= h; n += 1
            g = (2+(ls[0].real-2)*m, abs(ls[0].imag)*m, -2+(ls[1].real+2)*m, abs(ls[1].imag)*m)
        print('  ', (u, du, v, dv), out)
