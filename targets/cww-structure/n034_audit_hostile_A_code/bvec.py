# Curated by Paata Ivanisvili
"""Vectorised evaluation of the candidate (own construction): B on (0,infinity).
[1,1.7247]: arcs/gaps of level n in the zones 0,1,2(,3); beyond the last zone up to sqrt3: arc I_{i+1} right part + bound; [sqrt3,inf): c Phi; [0,1]: dyadic suspension bridge (level 14) or 1/(1+x^2)."""
import numpy as np
from cand2 import *
def bridge(level=15):
    A=np.array([0.0,1.0])
    for _ in range(level):
        m=(A[:-1]+A[1:])/np.sqrt(4+(A[1:]-A[:-1])**2); N=np.empty(2*len(A)-1); N[0::2]=A; N[1::2]=m; A=N
    return A,1-0.5*np.linspace(0,1,len(A))
class BV:
    def __init__(s,imax=3,n=6):
        s.C=Cand(imax,n); s.seg=[]          # list of (x_lo,x_hi,kind,data)
        C=s.C
        for i in sorted(C.zones):
            z=C.zones[i]; T=z['T']; N=z['N']; th=z['th']; br=z['br']
            for k in range(N):
                tr,tq,vr,vq=th[k]; s.seg.append((S3-T*tr,S3-T*tq,'gap',(T,tr,tq,vr,vq)))
                if k+1<N:
                    lo,hi=br[k+1],br[k]; f=z['f'][k+1]; t1,t2=float(f(lo)[0]),float(f(hi)[0])
                    def inv(t,f=f,lo=lo,hi=hi):      # theta -> V by bisection+secant on lam
                        t=np.asarray(t,float); a=np.full_like(t,lo-1e-3*(hi-lo)); b=np.full_like(t,hi+1e-3*(hi-lo))
                        for _ in range(52):
                            m=(a+b)/2; u=f(m)[0]<t; a=np.where(u,m,a); b=np.where(u,b,m)
                        return (f((a+b)/2)[1],)
                    ch=Cheb(t1,t2,inv,14); s.seg.append((S3-T*t2,S3-T*t1,'arc',(T,ch)))
            # integer arc I_{i+1}: from q_{i+1} to r_{i+1}
            q=S3-T*th[-1][1]
            if i+1 in C.zones: r=S3-Tch[i+1]*C.zones[i+1]['th'][0][0]
            else: r=S3-Tch[i+1]*1.0
            t1,t2=(S3-r)/T,(S3-q)/T; L=C.leftf(i)
            def intarc(t,T=T,L=L,i=i):
                t=np.asarray(t,float); zl=np.full_like(t,[1.05,0.78,0.70,0.68][min(i,3)]); zh=np.full_like(t,zch[i]+0.01)
                def ab(b):
                    a=np.ones_like(b)
                    for _ in range(60):
                        R,P=RPh(T,a,b); a=L(R-P)[0]
                    return a
                for _ in range(50):
                    m=(zl+zh)/2; b=1-2*m; u=TMh(T,ab(b),b)>t; zl=np.where(u,m,zl); zh=np.where(u,zh,m)
                b=1-(zl+zh); a=ab(b); R,P=RPh(T,a,b); return (L(R-P)[1]/2-psih(T,a,b),)
            ch=Cheb(t1,t2,intarc,40); s.seg.append((q,r,'arc',(T,ch)))
        s.seg.sort(key=lambda q:q[0]); s.lo=np.array([q[0] for q in s.seg]); s.top=s.seg[-1][1]
        s.br=bridge()
    def __call__(s,x,left='bridge'):
        x=np.asarray(x,float); out=np.full(x.shape,np.nan); g=x>=S3; out[g]=c*Phi(x[g]); l=x<=1
        out[l]=np.interp(x[l],*s.br) if left=='bridge' else 1/(1+x[l]**2); out[x<=0]=1.0
        m=(x>1)&(x<=s.top); k=np.clip(np.searchsorted(s.lo,x,side='right')-1,0,len(s.seg)-1)
        for j in np.unique(k[m]):
            w=m&(k==j); a,b,kind,d=s.seg[j]; T=d[0]; t=(S3-x[w])/T
            if kind=='gap': _,tr,tq,vr,vq=d; v=vq+(vr-vq)*dFh(T,t,tq)/dFh(T,tr,tq)
            else: v=d[1](t)
            out[w]=c*(Phi(x[w])-ph3*T**5*v)
        r=(x>s.top)&(x<S3)
        # between a_3 (or a_4) and sqrt3: V <= V(a) : use the majorised value c*Phi*(1-tiny): V_i^* (theta)^5 scaling
        T=Tch[len(s.C.zones)]; out[r]=c*(Phi(x[r])-ph3*T**5*Vst[len(s.C.zones)]*((S3-x[r])/T)**5)
        return out
if __name__=="__main__":
    import time; t0=time.time(); B=BV(3,6); print('built %.1f'%(time.time()-t0),'segments',len(B.seg))
    d=np.load('cmp.npz'); print('max |vec - scalar|',np.nanmax(np.abs(B(d['X'])-d['B'])))
    print(B(np.array([1.0,1.05,1.4075065,1.5,1.7,1.7320508,2.0])))
