# Curated by Paata Ivanisvili
# Hostile audit, Section 5 of the target ("soft edge"): nu=(y_1)_+^beta H^j on R^j, beta=(s+1-j)/2, j=ceil(s) or floor(s).
# R nu(x)-R nu(0) = c*C*x_1^{j-s+beta} e_1 on the support, with
#   C = p.v. int_0^oo [ sgn(1-y)|1-y|^{j-1-s} + y^{j-1-s} ] y^beta dy .
# C=0 means: R nu is constant on supp nu, i.e. nu is reflectionless in the sense of the definition used in the target
# (test functions with int phi dnu=0), although the growth bound fails at large scales (j=ceil(s)).
import mpmath as mp
mp.mp.dps = 20
def C(s, j, beta):
    a = mp.mpf(j)-1-s; q = mp.quad
    # (0,1/2): beta+a > -1 is used for the second term
    I1 = q(lambda y: ((1-y)**a)*y**beta, [0, 0.5]) + mp.mpf(0.5)**(a+beta+1)/(a+beta+1)
    # (1/2,3/2): principal value, symmetric in u=|1-y|
    f = lambda u: u**a*((1-u)**beta-(1+u)**beta)
    m = 1/(a+2)
    I2 = q(lambda v: f(v**m)*m*v**(m-1), [mp.mpf('1e-12'), mp.mpf(0.5)**(1/m)])
    I2 += (mp.mpf(1.5)**(a+beta+1)-mp.mpf(0.5)**(a+beta+1))/(a+beta+1)
    # (3/2,oo): cancellation y^a-(y-1)^a ~ -a y^{a-1}
    g = lambda w: w**(-a-beta-2)*(1-(1-w)**a)
    I3 = q(lambda v: g(v)*1, [mp.mpf('1e-15'), 0.05, 0.2, mp.mpf(2)/3])
    e = -a-beta-1               # g ~ a w^{e}: add the piece (0,1e-15)
    I3 += a*mp.mpf('1e-15')**(e+1)/(e+1)
    return I1+I2+I3
for s in [mp.mpf('0.5'), mp.mpf('0.8'), mp.mpf('1.5'), mp.mpf('1.2'), mp.mpf('2.7'), mp.mpf('14.3')]:
    fl = int(mp.floor(s))
    for j in ([fl+1, fl] if fl > 0 else [1]):
        b = (s+1-j)/2
        print('s=%s j=%d beta=%s  C=%s   (beta+0.037: C=%s)' % (mp.nstr(s, 4), j, mp.nstr(b, 4), mp.nstr(C(s, j, b), 5), mp.nstr(C(s, j, b+mp.mpf('0.037')), 5)))
