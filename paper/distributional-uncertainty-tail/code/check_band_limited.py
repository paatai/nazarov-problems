# Curated by Paata Ivanisvili
# test of Lemma 5.2: largest value at x0 of a real band-limited function (type pi*a, a=1) with |phi|<=1 on R and |phi|<=exp(-M) on R_- minus Sigma
import numpy as np
from scipy.optimize import linprog
def sup_value(Sigma,M,x0,J=60,L=60,h=0.05):
    j=np.arange(-J,J+1)
    # sinc^1 basis multiplied by nothing; grid of constraints
    g=np.arange(-L,L+h/2,h)
    A=np.sinc(g[:,None]-j[None,:])
    inS=np.zeros_like(g,bool)
    for p,q in Sigma: inS|=(g>p)&(g<q)
    small=(g<=0)&(~inS)
    ub=np.where(small,np.exp(-M),1.0)
    c=-np.sinc(x0-j)
    r=linprog(c,A_ub=np.vstack([A,-A]),b_ub=np.concatenate([ub,ub]),bounds=[(-5,5)]*len(j),method='highs')
    return -r.fun
def bound(b,M,x0):
    d=np.linspace(1e-3,40,40000); rho=x0+d
    v=np.pi*np.sqrt(d*(b+x0))-2*M/np.pi*np.sqrt(d/(b+rho))
    v2=np.pi*np.sqrt(d*(b+x0))-2*M/np.pi*np.arcsin(np.sqrt(d/(b+rho)))
    return min(0,v.min()),min(0,v2.min())
for M in (5,10,15,20):
    for S in ([(-3,0)],[(-4,-2),(-1,0)],[(-6,-4.5),(-1.5,0)],[(-2,0),(-3.5,-2.5)]):
        b=sum(q-p for p,q in S)
        for x0 in (0.5,1.5):
            s=sup_value(S,M,x0)
            print('M',M,'Sigma',S,'x0',x0,'log sup (LP) %.3f'%np.log(max(s,1e-300)),' bound (5.1) %.3f, with arcsin %.3f'%bound(b,M,x0))
