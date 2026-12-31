# Curated by Paata Ivanisvili
# Largest solution of the system (2.1), (2.1') by monotone iteration, exponent t in (s/h)^t.  |S| = 1, |Sigma| = T. All in log2 on the dyadic grid.
# A(h) <= (1+10e)(1+q max_{s<=A(h)} g(s,h)B(p/s)/T),  B(y) <= (1+10e)T(1+q max_{u<=B(y)} g(u,y)A(p/u)/T);  g(s,h)=s^t min(s,h)^(1-t)
import numpy as np
def run(lT,lp,lq,R,t,e=0.001):
    L=R+lT+lp+5; x=np.arange(-L,L+1); c=np.log2(1+10*e)          # exponents
    A=np.logaddexp2(R,x.astype(float)); B=np.logaddexp2(R+lT,x.astype(float))
    A=np.where(x<-R,0.0,A); B=np.where(x<lT-R,float(lT),B)        # solid below the smallest scale
    idx=lambda k: np.clip(k+L,0,2*L)
    for it in range(4000):
        A0,B0=A.copy(),B.copy()
        for i,h in enumerate(x):
            s=x[x<=np.floor(A[i])]
            if s.size and h>=-R and h<=R:
                m=np.max(t*s+(1-t)*np.minimum(s,h)+B[idx(lp-s)])-lT
                A[i]=min(A[i],c+np.logaddexp2(0,lq+m))
        for i,y in enumerate(x):
            u=x[x<=np.floor(B[i])]
            if u.size and y>=lT-R and y<=lT+R:
                m=np.max(t*u+(1-t)*np.minimum(u,y)+A[idx(lp-u)])-lT
                B[i]=min(B[i],c+lT+np.logaddexp2(0,lq+m))
        if max(np.max(abs(A-A0)),np.max(abs(B-B0)))<1e-9: break
    solA=x[(A<=np.log2(1+21*e))]; solB=x[(B-lT<=np.log2(1+21*e))]
    return it, solA.max(), solB.max()-lT
for t in (0.5,0.55,0.6,0.75):
    for (lT,lp,lq,R) in ((120,4,8,200),(240,4,8,300)):
        it,a,b=run(lT,lp,lq,R,t)
        print("t",t,"log2 T",lT,"p 2^%d q 2^%d range 2^+-%d"%(lp,lq,R),"-> S solid up to 2^%d, Sigma up to T 2^%d"%(a,b),"(iterations %d)"%it," u=(1-t)/(2t-1):",("inf" if t==0.5 else round((1-t)/(2*t-1),2)))
