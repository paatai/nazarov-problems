# Curated by Paata Ivanisvili
"""Section 5.5: the numbers for m=1001 (d=1002); all terms are monotone in m (see text). Also the exact values for comparison."""
from math import *
m=1001; L=log(m); L1=L+.36; N=m+2; c0=.02; p2=1-c0*c0; sq=sqrt(2*pi)
K2=2*sqrt(L1); M2=4*L1; M3=8*L1**1.5; M4=16*L1**2; kap=sqrt(2*log(N+1)); eO=(m+3)*sqrt(N)*exp(-.107*m)
assert log(sqrt(2)*N+3)<L1
beta=sqrt((m-1.5)/(2*pi*m))*exp(-2*L*L/m)*(m**-.25-1/m)/(2*sqrt(L/2)); C=exp(-(m-1)*L/(4*m))
for kind in 'RD':
    if kind=='R': eps=4.05*L/m; r=16.3*L/m**2; E=2-eps; gm=2*beta-eps; gp=4.05*L/m; w=16.2*L/m; lhs=1
    else: eps=1.03*L/m; r=4.2*L/m**2; E=1-eps; gm=beta-eps; gp=1.03*L/m; w=4.12*L/m; lhs=E
    dl=r/E; ca=1-w; ta=sqrt(2*w)/ca
    U=(m+1)/(m-1)/sq*((kap+1.6/E)/p2+2.3/E); V=(kap/sq+c0/2+dl*(1.5+M2))/sqrt(p2)
    W=ta*(1/(2*sqrt(m)*sq)+sqrt(3/m)/p2*(K2/2+.8*c0+2*c0*(.8*c0**2+c0*K2+.4*M2)+4*c0**2*(1.6*c0**3+M3))+eO)+1/ca**2*(.8/(m*sq)+3/m/p2**1.5*(1.5*c0+.8*K2+3*c0*(3*c0**2+M2)+3*c0**2*(6*c0**3+1.6*M3)+8*c0**3*(3*c0**4+M4))+eO)
    left=lhs*(1-dl/c0-(U+V+.51*(dl+c0))*r/min(gm,gp)); right=U*C+W+.51*(dl+c0)
    print('%s: eps<=%.5f r<=%.3e gap-=%.4f gap+=%.4f C-=%.4f U=%.3f V=%.3f W=%.4f left=%.4f right=%.4f'%(kind,eps,r,gm,gp,C,U,V,W,left,right))
