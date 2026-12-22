# Curated by Paata Ivanisvili
# numerical test of (5.3) and of the limit in Step 3 of Lemma 5.2: random walk with step density k_c = S_c * P_c, exit from D = D_- u (0,rho); comparison with the interval (-b,rho) and with the limit c->0
import numpy as np
from numpy.linalg import solve
def kernel(c,h,n):
    # values of k_c at multiples of h, by numerical convolution on a fine grid (cell averages)
    s=np.arange(-n,n+1)*h
    m=40; t=(np.arange(-4000,4001))*(c/200)
    S=1/(2*c)/np.cosh(np.pi*t/(2*c)); S/=S.sum()
    # cell averages of P_c shifted by t
    K=np.zeros_like(s)
    for tj,wj in zip(t[::4],S[::4]*4):
        K+=wj*(np.arctan((s-tj+h/2)/c)-np.arctan((s-tj-h/2)/c))/np.pi/h
    return K/1.0
def run(intervals,rho,c,h,x0):
    # D union of intervals in R_- and (0,rho)
    cells=[]
    for p,q in intervals+[(0,rho)]:
        cells+=list(np.arange(p+h/2,q,h))
    cells=np.array(sorted(cells)); n=len(cells)
    lo=cells.min(); idx=np.rint((cells-lo)/h).astype(int)
    N=idx.max()+1; K=kernel(c,h,N)
    P=K[(idx[:,None]-idx[None,:])+N]*h
    qp=0.5-0  # prob to [rho,inf): tail of k_c
    # tail function by cumulative: use P(Y>r)= sum over cells; approximate by integrating kernel far with cauchy tail
    far=np.arange(1,200000)*1.0
    def tail(r): # P(Y>r), by averaging the arctan tail over S_c
        t=(np.arange(-4000,4001))*(c/200); S=1/np.cosh(np.pi*t/(2*c)); S/=S.sum()
        return np.array([(S*(0.5-np.arctan((ri-t)/c)/np.pi)).sum() for ri in np.atleast_1d(r)])
    q=tail(rho-cells)
    A=np.eye(n)-P
    EN=solve(A,np.ones(n)); PR=solve(A,q)
    i=np.argmin(abs(cells-x0))
    return EN[i]*c,PR[i],cells[i]
b=4.0;rho=2.0;x0=1.0;h=0.02
for c in (0.4,0.2,0.1,0.05):
    a1=run([(-4,0)],rho,c,h,x0); a2=run([(-6,-3),(-1,0)],rho,c,h,x0); a3=run([(-9,-8),(-7,-6),(-3,-2),(-1.5,-0.5)],rho,c,h,x0)
    x=a1[2]; G=np.sqrt((x+b)*(rho-x)); hh=2/np.pi*np.arcsin(np.sqrt((rho-x)/(b+rho)))
    print('c',c,'cE N: interval %.4f  gaps %.4f %.4f  limit %.4f | P(exit right): %.4f %.4f %.4f limit %.4f'%(a1[0],a2[0],a3[0],G,a1[1],a2[1],a3[1],1-hh))
