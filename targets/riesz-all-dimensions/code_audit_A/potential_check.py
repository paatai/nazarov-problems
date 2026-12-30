# Curated by Paata Ivanisvili
# Hostile audit: joint check of the key step of Theorem 3 (U(x)=int_0^oo (Theta-F(x,r))dr = b.x on supp nu for a
# homogeneous reflectionless measure) and of Theorem 4.  For the cones of Theorem 4 (k=1, N lines in R^N) symmetry
# gives b=0, so U must vanish on the support exactly at s=s(1,N), although F is unbounded there.
# Second test: the matrix M=int y(x)y dgamma of the cone x4^2=x1^2+x2^2+x3^2 (s=3, d=4), a uniform measure that is
# not flat: M must violate M<=I (otherwise Theorem 3 would be contradicted by a uniform reflectionless cone).
import mpmath as mp
mp.mp.dps = 20
def F(s, N, r):               # x=(1,0,..,0) on the first line, nu=|x|^{s-1} sum H^1|L_i
    r = mp.mpf(r); a = 1/r    # F(x,r)=F(x/r,1): point at distance a from the vertex
    # own line: int exp(-(y-a)^2/2)|y|^{s-1}dy = 2^{s/2}Gamma(s/2) exp(-a^2/2) 1F1(s/2,1/2,a^2/2)
    c = 2**(s/2)*mp.gamma(s/2)
    if a < 30:
        own = c*mp.exp(-a*a/2)*mp.hyp1f1(s/2, mp.mpf(1)/2, a*a/2)
    else:
        z = a*a/2             # asymptotic series of 1F1 for large argument
        t = mp.mpf(1); S = mp.mpf(0)
        for n in range(12):
            S += t; t *= (mp.mpf(1)/2-s/2+n)*(1-s/2+n)/((n+1)*z)
        own = c*mp.gamma(mp.mpf(1)/2)/mp.gamma(s/2)*z**(s/2-mp.mpf(1)/2)*S
    return own+(N-1)*mp.exp(-a*a/2)*c
def U(s, N):
    c = 2**(s/2)*mp.gamma(s/2); Th = N*c
    m = 1/(2-s)               # F ~ r^{1-s} at 0
    f = lambda r: Th-F(s, N, r)
    a = mp.quad(lambda v: f(v**m)*m*v**(m-1), mp.linspace(0, 1, 9)[1:] if False else [mp.mpf('1e-30')]+mp.linspace(0, 1, 9)[1:])
    b = mp.quad(lambda w: f(1/w)/w**2, [mp.mpf('1e-9'), 0.25, 0.5, 1])
    return a+b
for N, s0 in [(2, mp.mpf('1.4250516009192')), (3, mp.mpf('1.616510451257'))]:
    for s in [s0, s0-mp.mpf('0.1'), s0+mp.mpf('0.1')]:
        print('N=%d s=%s U(x)/|x|=%s' % (N, mp.nstr(s, 12), mp.nstr(U(s, N), 8)))
# cone x4=+-|x'|: |x|^2=2 rho^2, area element ~ rho^2 drho dsigma (constant density); s=3
I = lambda n: mp.quad(lambda q: q**n*mp.exp(-q*q), [0, 1, 3, mp.inf])   # exp(-|y|^2/2)=exp(-rho^2)
m44 = I(4)/I(2); m11 = m44/3
print('light cone: M11=%s, M44=%s, trace=%s' % (mp.nstr(m11, 10), mp.nstr(m44, 10), mp.nstr(3*m11+m44, 10)))
