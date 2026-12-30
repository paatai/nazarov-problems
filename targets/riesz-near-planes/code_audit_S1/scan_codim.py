# Curated by Paata Ivanisvili
# families: N-fold product of theta*1_{I^j} on all coordinate j-planes of R^k with theta=1 (largest a); trace and the criterion (**)
from overlap_float import *
from scipy.stats import chi2
from math import lgamma
def lc(n,r): return lgamma(n+1)-lgamma(r+1)-lgamma(n-r+1)
def trs(j,k,Ns,q):                                   # stable version for large j (logs), several N at once
    a,b,g0=par(q); lth=-(lc(k,j)+j*log(g0)); tot=np.zeros(len(Ns)); seg=[0,.003,.01,.03,.06,.1,.2,.4,.7,1,1.5,2,3,5,8,14,30,100]
    for lo,hi in zip(seg,seg[1:]):
        for v,w in zip((hi-lo)/2*gx+(hi+lo)/2,(hi-lo)/2*gw):
            pts=sorted({a,b,*[a+c*v for c in (1,2,4,8) if a+c*v<b],*[b-c*v for c in (1,2,4,8) if b-c*v>a]}); X=np.concatenate([(y-x)/2*gx+(x+y)/2 for x,y in zip(pts,pts[1:])]); W=np.concatenate([(y-x)/2*gw for x,y in zip(pts,pts[1:])])*ph(X)*2/g0
            P=Pd((a-X)/v,(b-X)/v)+Pd((a+X)/v,(b+X)/v); D=(ph((X-a)/v)-ph((X-b)/v)+ph((X+b)/v)-ph((X+a)/v))/v
            Ah=W @ P; al=W @ (X*D); wh=W @ np.exp(-X*X/2/v/v); G=2*Pd(a/v,b/v); be=-G*(W @ (X*X/v/v*np.exp(-X*X/2/v/v))); B=wh*G; E=A=0
            for l in range(max(0,2*j-k),j+1):
                if B<1e-250 and l<j: continue
                t=exp(lth+lc(j,l)+lc(k-j,j-l)+l*log(Ah)+((j-l)*log(B) if l<j else 0)); E+=t; A+=t*(l*al/Ah+((j-l)*be/B if l<j else 0))
            tot+=np.array([w*N*A*E**(N-1) for N in Ns])
    return -2*tot
def crit(j,k,q):                                     # max over t of theta C(k-m,j-m) R^m G^{j-m}, 1<=m<=j-1
    a,b,g0=par(q); lth=-(lc(k,j)+j*log(g0)); M=(-9,)
    for t in np.exp(np.linspace(log(1e-3),0,400)):
        G=2*Pd(a/sqrt(t),b/sqrt(t)); R=max([G]+[chi2.cdf(b*b/t,2*i+1)-chi2.cdf(a*a/t,2*i+1) for i in (1,2,3,4,6,10)])
        if G<1e-200: continue
        for m in range(1,j):
            if k-m>=j-m: M=max(M,(lth+lc(k-m,j-m)+m*log(R)+(j-m)*log(G),t,m,G,R))
    return exp(M[0]),M[1:]
if __name__=="__main__":
    import sys
    for co in (1,2,3):
        for j in (4,8,16,30,60,120,250,500):
            k=j+co; q=brentq(lambda q:lc(k,j)+j*log(par(q)[2]),1.2,3000); a,b,g0=par(q); Ns=[1,2,3,4,6,8,10,12,15,20]; T=trs(j,k,Ns,q); neg=[N for N,x in zip(Ns,T) if x<0]
            print('(j,k)=(%d,%d) a=%.4f b=%.3f g0=%.4f crit %.4f'%(j,k,a,b,g0,crit(j,k,q)[0]),'first N with trace<0:',(neg[0],'s=%d codim=%d'%(j*neg[0],co*neg[0])) if neg else None,np.round(T,4),flush=True)
