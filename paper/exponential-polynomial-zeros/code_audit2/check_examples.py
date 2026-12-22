# Examples used in finding 1 and in Section 1.3 of the paper (Delta = 1 throughout).
import mpmath as mp
mp.mp.dps = 30

print('A. n=2m, p(z)=z^(m-1/2) J_(m-1/2)(z), frequencies +-i of multiplicity m: zero of order n-1 at 0, next zero j.')
print('   The closed disc with diameter [0,j] contains n zeros. The paper: "we do not know" for r < pi(n-1)/2.')
for n in (4, 6, 10, 20, 50, 100, 400):
    j = mp.besseljzero(mp.mpf(n-1)/2, 1)
    print('   n=%4d  radius j/2 = %-10s (j/2)/n = %-9s pi(n-1)/2 = %s' % (n, mp.nstr(j/2, 7), mp.nstr(j/2/n, 5), mp.nstr(mp.pi*(n-1)/2, 7)))

def count(f, df, c, r, K=400):
    s = mp.mpc(0)
    for k in range(K):
        e = mp.expjpi(2*mp.mpf(k)/K); z = c+r*e
        s += df(z)/f(z)*r*e
    return s/K
m = 5; n = 2*m; nu = mp.mpf(n-1)/2
g = lambda z: mp.hyp0f1(nu+1, -z*z/4)
f = lambda z: z**(n-1)*g(z)
df = lambda z: (n-1)*z**(n-2)*g(z)+z**(n-1)*(-z/2/(nu+1))*mp.hyp0f1(nu+2, -z*z/4)
j = mp.besseljzero(nu, 1)
for fac in ('1.02', '0.98'):
    r = j/2*mp.mpf(fac)
    print('   n=10, argument principle, centre j/2, radius %s*(j/2): %s zeros' % (fac, mp.nstr(count(f, df, j/2, r).real, 8)))

print('B. sum_{k<n} exp(w^k z), w=exp(2 pi i/n): n zeros of modulus x^(1/n), x = first zero of sum_m (-x)^m/(nm)!')
def G(n, x):
    s = mp.mpf(0); t = mp.mpf(1); k = 0
    while abs(t) > mp.mpf(10)**-28 or k < 4:
        s += t; 
        for i in range(n*k+1, n*k+n+1): t /= i
        t *= -x; k += 1
    return s
for n in (3, 4, 5, 10, 100):
    F = mp.factorial(n)
    x = mp.findroot(lambda y: G(n, y*F), (mp.mpf(1), mp.mpf('1.5')), solver='anderson', tol=1e-20)*F
    print('   n=%3d  radius %-9s  pi(n-1)/2 = %s' % (n, mp.nstr(x**(mp.mpf(1)/n), 7), mp.nstr(mp.pi*(n-1)/2, 7)))

print('C. The same function, zeros of modulus < r (n times the sign changes on the ray arg z = pi/n) against (n/pi) sin(pi/n) r')
for n in (3, 5, 8):
    h = lambda r: sum(mp.exp(r*mp.expjpi(mp.mpf(2*k+1)/n)) for k in range(n)).real
    for R in (50, 200):
        N = 0; a = h(mp.mpf(0)); st = mp.mpf('0.1'); r = st
        while r <= R:
            b = h(r)
            if a*b < 0: N += n
            a = b; r += st
        print('   n=%d r=%3d  count %4d   main term %s' % (n, R, N, mp.nstr(n/mp.pi*mp.sin(mp.pi/n)*R, 6)))
