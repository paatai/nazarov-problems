# Curated by Paata Ivanisvili
# All exponent inequalities of Part II (Theorem 9), exact rational arithmetic. mu = exponent of M_0 (<= eps4/10). A line is OK if value < 0 (strict: absorbs constants for T >= C(eps)).
from fractions import Fraction as F
def ineq(c,eta):
    t4=c/16; t3=c/4*t4; t2=c/4*t3; t1=c/4*t2; th=[None,t1,t2,t3,t4]; e1=t1/4; e4=eta*e1/8; e5=e4; cs=min(eta,e4)/100; mu=e4/10; L=cs; I={}
    I['a<=T/D, n_V>=T^e\'  : 6L+4eta-6eta']=6*L+4*eta-6*eta
    I['a<=T/D, n_V<T^e\'   : 6L+e\'-6eta']=6*L+e1-6*eta
    I['additive, n_V>=T^e\' : 4L+4eta-6eta']=4*L+4*eta-6*eta
    I['additive, n_V<T^e\'  : 4L+e\'-6eta']=4*L+e1-6*eta
    I['2h/phi <= h T^{eta e\'}']=e4-eta*e1
    I['exceptional <= n_S/4 : e4-eta e\'/2']=e4-eta*e1/2
    I['R phi_* -> 0']=cs-e4
    I['n T^{6eta} = o(T)']=2*cs+e4+6*eta-1
    I['L12: |Sigma_gb|>=16T : mu-theta1']=mu-t1
    I['L12: rho, main term vs T^-e5']=2*mu+t4+e4-F(1,2)+(1-c)/2+e5
    I['L12: rho, e\' term']=2*mu+t4+e4-F(1,2)+e1+e5
    I['L12: g_b <= T e^{2R} : theta1-c/4']=t1-c/4
    for k in (1,2,3):
        I[f'L13(i) k={k}: N^-c term']=mu+th[k]+e4-c*th[k+1]+e5
        I[f'L13(i) k={k}: e\' term']=mu+th[k]+e4+e1-th[k+1]+e5
    I['L13(i): 2hT^{1/2}<=hT^{1-6eta}']=F(1,2)-1+6*eta
    I['L13(ii): 8T^{1/2} <= T^{3/4-6eta}/4']=F(1,2)-F(3,4)+6*eta
    I['L13(ii): rho main']=mu+e4-c/2+e5
    I['L13(ii): rho e\'']=mu+e4+e1-F(1,2)+e5
    I['5.5: added measure 2theta4-c']=2*t4-c
    I['5.5: T^-c >= T^{-2/5}']=c-F(2,5)
    I['5.5: T^{theta4} <= T^{2/5}']=t4-F(2,5)
    I['range: e^{C_1R}>=T^{theta4}, D<=e^{C_1R} (C_1=400/c, R>=(c/8)log T)']=F(2)*c/8+1-F(400)/8
    return I
def bad(c,eta): return [k for k,v in ineq(c,eta).items() if v>=0]
for c,eta in ((F(1,10),F(1,100)),(F(1,1000),F(1,100)),(F(1,10),F(1,10**9)),(F(1,10),F(1,2**138)),(F(1,2**138),F(1,2**138)),(F(1,10**6),F(1,10**6))):
    print('c=%.2e eta=%.2e violated:'%(c,eta),bad(c,eta) or 'none')
import itertools
cs=[F(1,10**a)*m for a in range(1,40,3) for m in (1,F(1,3))]; es=[F(1,100)*F(1,10**b)*m for b in range(0,40,3) for m in (1,F(1,3))]
s=set(); s2=set()
for c,eta in itertools.product(cs,es):
    b=bad(c,eta); s|=set(b); 
    if c<=eta: s2|=set(b)
print('violated somewhere on the grid c<=1/10, eta<=1/100:',s); print('violated for c<=eta:',s2 or 'none')
