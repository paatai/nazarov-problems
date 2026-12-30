# Curated by Paata Ivanisvili
# Test 2: constant of the sum of squares for a flat measure (formula (14)):
# m(n,d) = sum_l int beta_l(xi) sum_j mu_{l,j} pi^n dim_j/|S^{n-1}| |Gamma((j-i xi)/2)/Gamma((n+j+i xi)/2)|^2 dxi, expected b^2.
import numpy as np
from scipy.special import loggamma, gammaln
from math import pi
def lnS(m): return np.log(2)+0.5*m*np.log(pi)-gammaln(0.5*m)
def dimh(j,n):
    if n==2: return 1.0 if j==0 else 2.0
    if j==0: return 1.0
    return np.exp(np.log(2*j+n-2)+gammaln(j+n-2)-gammaln(j+1)-gammaln(n-1))
def beta(l,xi,s,d):   # kappa = 0
    k=np.exp(loggamma((l+s+1j*xi)/2)+loggamma((l-1-1j*xi)/2)-loggamma((l+d-s-1j*xi)/2)-loggamma((l+d+1+1j*xi)/2))
    return pi**(d/2-1)*np.exp(gammaln((d+1-s)/2)-gammaln((s-1)/2))/(2*(s-1))*xi*k.imag
def mu(l,j,n,d):
    m=(l-j)//2; al=(d-n)/2-1; be=n/2-1+j
    return 2*np.exp(-lnS(d-n)+gammaln(m+al+1)+gammaln(m+al+be+1)-2*gammaln(al+1)-gammaln(m+1)-gammaln(m+be+1))*(l+d/2-1)
def const(n,d,L):
    # substitution xi = sinh(u)
    u,h=np.linspace(-14,14,28001,retstep=True); u=u+h/2; xi=np.sinh(u); w=np.cosh(u)*h
    tot=np.zeros(L+1)
    G={}
    for l in range(L+1):
        acc=np.zeros_like(xi)
        for j in range(l%2,l+1,2):
            if j not in G:
                G[j]=np.exp(2*(loggamma((j-1j*xi)/2).real-loggamma((n+j+1j*xi)/2).real))*dimh(j,n)
            acc+=mu(l,j,n,d)*G[j]
        tot[l]=np.sum(beta(l,xi,n,d)*acc*w)*pi**n/np.exp(lnS(n))
    return tot
for (n,d) in [(2,4),(2,5),(3,5),(4,6),(3,6)]:
    b2=(pi**((n+1)/2)/np.exp(gammaln((n+1)/2)))**2
    t=const(n,d,128); c=np.cumsum(t)/b2
    # Richardson for a tail ~ A/L (+B/L^2)
    L=[32,64,128]; r1=[2*c[64]-c[32],2*c[128]-c[64]]; r2=(4*r1[1]-r1[0])/3
    print(n,d,'partial sums/b^2:',[round(c[x],5) for x in L],'extrapolated:',round(r1[1],5),round(r2,5),' l=0,1,2 parts:',np.round(t[:3]/b2,4),flush=True)
