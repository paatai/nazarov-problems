# Curated by Paata Ivanisvili
# Recomputes every number in Steps 2-5 of Appendix A (Proposition A2) with 40 digits.
from mpmath import mp, mpf, log, gamma, digamma, quad, pi, cos, sqrt, exp, findroot, e
mp.dps = 40
L2 = log(2)
def I(s): return gamma(s+1)/gamma(s/2+1)**2           # int |1+z|^s dmu
def Inum(s): return quad(lambda t: (2+2*cos(t))**(s/2), [0, pi])/pi
for s in (mpf(3), mpf('3.66'), mpf(4), mpf(5)):
    print('I(%s)' % s, I(s), 'quadrature diff', mp.nstr(I(s)-Inum(s), 5))
def lognorm(s): return log(I(s))/s                     # log ||1+z||_s
c = lambda s: exp(lognorm(s))/sqrt(2)
print('c(4)^4 =', c(mpf(4))**4)
D = mp.diff(lognorm, mpf(4)); D_exact = mpf(7)/48-log(6)/16
print('D numeric', D, ' closed form 7/48-log6/16 =', D_exact)
up = 12*D_exact/L2; low = mpf(3)/4*(1-log(mpf(3)/2)/(2*L2))
print('upper end 12D/log2 =', up, '= (7/4-(3/4)log 6)/log 2 =', (mpf(7)/4-mpf(3)/4*log(6))/L2)
print('lower end (3/4)(1-(1/2)log2(3/2)) =', low)
print('window nonempty <=> 96 < exp(14/3):', exp(mpf(14)/3))
beta = mpf('0.55')
def br(s, b=beta): return (lognorm(s)-lognorm(mpf(4)))/L2 + b*(4-s)/(3*s)   # log2 of the bracket
print('log2 bracket at s=3.66:', br(mpf('3.66')))
s0 = findroot(lambda s: mp.diff(br, s), mpf('3.7')); print('best s', s0, 'value', br(s0))
print('exponent of second term in Step 3: -2b/3+0.35376 =', -2*beta/3 + mpf(1)/2*(1-log(mpf(3)/2)/(2*L2)))
H = lambda x: -(x*log(x)+(1-x)*log(1-x))/L2
print('H(1/25) =', H(mpf(1)/25), ' log2 delta per r =', -log(mpf(3)/2)/(2*L2), ' sum', H(mpf(1)/25)-log(mpf(3)/2)/(2*L2))
for q in (mpf('4.01'), mpf('4.5'), mpf(6), mpf(8)):
    nq = exp(lognorm(q)); rho = nq/exp(lognorm(mpf(4)))
    # Fourier coefficients of phi at 0,1 and its q' norm
    f = lambda t: abs(1+mp.expj(t))
    a0 = quad(lambda t: f(t)**(q-2)*(1+cos(t)), [0, pi])/pi*2/nq**q
    a1 = quad(lambda t: f(t)**(q-2)*(cos(t)+1), [0, pi])/pi*2/nq**q
    qp = q/(q-1); nphi = (quad(lambda t: (2*f(t)**(q-1)/nq**q)**qp, [0, pi])/pi)**(1/qp)
    print('q=%s rho_q=%s  phi^(0)=%s ||phi||_q'"'"'-2/||1+z||_q=%s' % (q, mp.nstr(rho, 10), mp.nstr(a0, 12), mp.nstr(nphi-2/nq, 5)))
