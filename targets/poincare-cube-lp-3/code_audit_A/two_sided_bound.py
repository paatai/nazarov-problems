# Curated by Paata Ivanisvili
# Proposed Proposition B:  (2-p)^{p-1} <= Lam(p)/M(p) <= 1/(1-2e^2-e^3),  M(p)=(2/pi)^{p/2}(p-1)^{-(p-1)}, e=p-1  (lower bound for 1<p<2, upper for 1<p<=3/2)
# Lam(p) by inverse iteration (Gauss-Legendre panels, independent of the shooting program); test function 1-e^{-x/w}, w=(p-1)sqrt(pi/2)
import numpy as np, mpmath as mp
from mpmath import iv
m=16; t,wt=np.polynomial.legendre.leggauss(m); C=np.linalg.inv(np.polynomial.legendre.legvander(t,m-1)); IM=np.zeros((m,m))
for k in range(m):
    c=np.zeros(m); c[k]=1; IM[:,k]=np.polynomial.legendre.legval(t,np.polynomial.legendre.legint(c,lbnd=-1))
IM=IM @ C
def lam(p,it=600,tol=1e-14):
    q=p/(p-1); e=[0]+[2.0**-k for k in range(46,3,-1)]
    while e[-1]<9.5: e.append(e[-1]+.0625)
    e=np.array(e); h=np.diff(e)/2; X=(e[1:]+e[:-1])[:,None]/2+h[:,None]*t; ph=np.minimum(X/(p-1),1.); w=wt*h[:,None]; g=np.exp(-X**2/2); old=0
    for k in range(it):
        f=ph**(p-1); tot=(w*f*g).sum(1); right=np.append(np.cumsum(tot[::-1])[::-1][1:],0.); tail=f[-1,-1]*np.exp(-e[-1]**2/2)/e[-1]
        u=np.exp(X**2/2)*(right[:,None]+tail+tot[:,None]-(IM @ (f*g).T).T*h[:,None]); v=u**(q-1); W=np.append(0.,np.cumsum((w*v).sum(1))[:-1])[:,None]+(IM @ v.T).T*h[:,None]
        L=(w*u**q*g).sum()/(w*W**p*g).sum()
        if abs(L-old)<tol*L: break
        old=L; ph=W/W[-1,-1]
    return L
if __name__=="__main__":
    mp.mp.dps=20
    for p in (1.005,1.01,1.02,1.05,1.09,1.1,1.1155772248810771,1.15,1.2,1.3,1.5):
        e=p-1; M=(2/np.pi)**(p/2)*e**-e; w=e*np.sqrt(np.pi/2); L=lam(p) if p>1.012 else float('nan'); R=lambda x: mp.sqrt(mp.pi/2)*mp.erfc(x/mp.sqrt(2))*mp.exp(x*x/2) if x<20 else (1-1/x**2+3/x**4)/x
        N=mp.quad(lambda x: mp.exp(-p*x/w-x*x/2)/w**p,[0,w,5*w,20*w,60*w]); D=mp.quad(lambda x:(1-mp.exp(-x/w))**p*mp.exp(-x*x/2),[0,w,5*w,1,3,12]); K=mp.quad(lambda x:R(x)**(1/(p-1)),[0,e/4,e,3*e,10*e,2,5,20,mp.inf]) if p<1.6 else 0
        print(f"p={p:.6f}: lower {M*(2-p)**e:.6f} <= integral bound {float(K**-(p-1)):.6f} <= Lam {L:.6f} <= exp. test function {float(N/D):.6f} <= upper {M/(1-2*e*e-e**3):.6f};  (Lam/M-1)/e^2 = {(L/M-1)/e**2:.4f}")
    iv.dps=30; two=iv.mpf(2)/iv.pi
    f=lambda p: p/2*iv.log(two)+(p-1)*iv.log((2-p)/(p-1)); print("log of lower bound at p=1.15:",f(iv.mpf(115)/100)," at 1.2:",f(iv.mpf(12)/10))
    e=iv.mpf(9)/100; print("upper bound at p=1.09:",iv.exp((1+e)/2*iv.log(two)-e*iv.log(e))/(1-2*e**2-e**3))
