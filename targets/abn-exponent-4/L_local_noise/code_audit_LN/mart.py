# Curated by Paata Ivanisvili
# Martin function u_G of a finite union of many intervals: collocation with Chebyshev expansions, |D|u = 1 on G
import numpy as np
def solve(a,b,K=None,tol=16):
    """a,b: sorted end points (arrays). returns heights (max of u on each interval) and argmax"""
    a=np.asarray(a,float); b=np.asarray(b,float); n=len(a); hl=(b-a)/2
    if K is None:
        gapl=np.r_[np.inf,a[1:]-b[:-1]]; gapr=np.r_[a[1:]-b[:-1],np.inf]; gp=np.minimum(gapl,gapr)
        q=np.sqrt(2*gp/hl); K=np.clip((tol*np.log(10)*0.5/np.log1p(q)).astype(int)+4,6,260)   # decay rate of the coefficients
    K=np.asarray(K); off=np.r_[0,np.cumsum(K)]; N=off[-1]; A=np.zeros((N,N))
    th=[np.pi*(np.arange(k)+.5)/k for k in K]
    for i in range(n):
        s2=np.sin(th[i]/2)**2; c2=np.cos(th[i]/2)**2     # x=a+2hl*c2 = b-2hl*s2
        xl=2*hl[i]*c2; xr=2*hl[i]*s2
        for j in range(n):
            k=np.arange(1,K[j]+1)
            if i==j:
                A[off[i]:off[i+1],off[j]:off[j+1]]=k[None,:]*np.sin(k[None,:]*th[i][:,None])/np.sin(th[i])[:,None]
            else:
                if j<i: e=((a[i]-b[j])+xl)/hl[j]; sg=1.0
                else: e=((a[j]-b[i])+xr)/hl[j]; sg=-1.0
                rt=np.sqrt(e*(e+2)); w=1/(1+e+rt)      # |w| for |xi|=1+e
                A[off[i]:off[i+1],off[j]:off[j+1]]=-(k[None,:]*w[:,None]**k[None,:])/rt[:,None]*(1.0 if sg>0 else (-1.0)**(k[None,:]+1))
    c=np.linalg.solve(A,np.ones(N)); H=np.zeros(n); X=np.zeros(n); t=np.linspace(0,np.pi,2001)[1:-1]
    for i in range(n):
        k=np.arange(1,K[i]+1); u=hl[i]*(np.sin(np.outer(t,k)) @ c[off[i]:off[i+1]]); m=u.argmax(); H[i]=u[m]; X[i]=a[i]+hl[i]*(1+np.cos(t[m]))
    return H,X
if __name__=="__main__":
    print(solve([-1],[1])[0]); 
    # periodic check: middle interval of a long array of period 2, length 1: (p/pi) log cot(pi g/(4p))
    n=161; a=2*np.arange(n)-n; H,_=solve(a,a+1.0); print(H[n//2],2/np.pi*np.log(1/np.tan(np.pi/8)), 'end',H[0])
    # two intervals: compare with the polynomial formula
    import sys; import os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','E_two_intervals','code_blind_E1'))
    try:
        from fin import heights; h1,h2,_,_=heights(.3,.01); print(solve([-.7,.01],[0,.31])[0],h1,h2)
    except Exception as ex: print(ex)
