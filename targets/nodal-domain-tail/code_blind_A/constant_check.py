"""Cross-check with the literature (made after the proofs).  In the variables (x,y) = (previous sigma, present sigma) the chain of the
report is the chain Theta_n of Dalang-Mountford, arXiv:1702.08183, (2.16), started there from (0,x0); they prove
P(reach 1 | x0) = sum_{i=1}^4 alpha_i x0^{lambda_i}, alpha_1 = 0.938911, lambda_1 = eta.  With the martingale U of the report the constant
lim T^eta P(chain reaches T) is therefore  alpha_1 * E[U(0,0;P0,Q0)] / U(0,1).  Compare with the Monte Carlo value 0.683."""
from mpmath import mp, mpf, sqrt, gamma, quad, inf
mp.dps=20
eta=(5-sqrt(13+4*sqrt(mpf(5))))/2; a=[1,2,2]; alpha1=mpf('0.938911')
def U(xi,ze,P,Q):
    A=P+ze;B=Q+xi;s=P+Q
    return -sum(a[i]*a[j]*gamma(4-eta-i-j)*A**(2-i)*B**(2-j)*s**(eta-4+i+j) for i in range(3) for j in range(3))
u01=-2*sum(a[i]*gamma(2-eta-i) for i in range(3))              # state (x,y)=(0,1)
# (0,0) open: alpha0>gamma0, P0=1/gamma0, Q0=1/(1-alpha0); density of (g,b)=(gamma0,1-alpha0) is 1 on g+b<1
I=quad(lambda g: quad(lambda b: U(mpf(0),mpf(0),1/g,1/b),[0,1-g]),[0,1])
print("U(0,1) =",u01)
print("E[U;open] =",I,"  constant for P(open, chain reaches T) T^eta =",alpha1*I/u01,"  conditional on open:",2*alpha1*I/u01)
