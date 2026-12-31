# Curated by Paata Ivanisvili
# u_S(x) at given points for a finite union (uses the collocation of mart.py)
import numpy as np, sys
def uvals(S,xs):
    """values of u_S at points xs (inside S) by polynomial formula with tanh-sinh quadrature"""
    from k4test_f import mart
    S=sorted(S); ln=[b-a for a,b in S]; gp=[S[i+1][0]-S[i][1] for i in range(len(S)-1)]; H,xi,L,R=mart(ln,gp); sh=S[0][0]; out=[]
    hh=1/16.; ss=np.arange(-64,65)*hh; TS=np.pi/2*np.sinh(ss); X1=1/(1+np.exp(-2*TS)); W1=hh*np.pi/2*np.cosh(ss)*2*X1*(1/(1+np.exp(2*TS)))
    for x in xs:
        x=x-sh; i=[j for j in range(len(S)) if L[j]<x<R[j]][0]; y=x-L[i]; v=np.sqrt(y)*X1; z=v*v   # integral from L_i to x, z=v^2
        f=np.ones_like(z)
        for j in range(len(S)):
            f=f*np.abs(L[i]+z-xi[j])/np.sqrt(np.abs(L[i]+z-R[j]))/(np.sqrt(np.abs(L[i]+z-L[j])) if j!=i else 1.0)
        out.append(abs(np.sum(np.sqrt(y)*W1*2*f*np.sign(1) * np.where(L[i]+z<xi[i],1,-1))))
    return np.array(out)
if __name__=="__main__": print('u_S exact:',np.round(uvals([(-.8,-.2),(.1,.7)],[-.47,.3,.65]),4))
