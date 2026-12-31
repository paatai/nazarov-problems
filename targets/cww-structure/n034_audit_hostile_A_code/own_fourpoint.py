# Curated by Paata Ivanisvili
"""Independent certificates for (B') and (FI) (audit). Interval arithmetic of ivec.py, own formulas.
(B'):  A(T) = inf_{0<=k<=1/2} omega_b(p,p+2Tk)/(phi(p) T^2 k)  >  B(T)/6,  B(T) = sup_{p<=y<=N'<=sqrt3} omega(y,N')/(phi(N') h^2 T), T = sqrt3-p.
   (LHS of (B') >= A T l^3 because e^{P(p,q)} = 1-(2/phi(p)) int_p^q omega(p,y)dy, RHS = (2/phi(N')) int_{y3}^{N'} omega(y,N')dy <= B T l^3/6, l=(y4-y3)/2.)
(FI):  average over p in [y1,y2] of  -R_a(p,q) - R_b(M(y1,y3),M(p,q)) M_a(p,q) + P_b(M(y1,q),M(p,y3)) M_a(p,y3) > 0."""
import numpy as np, sys, time
from ivec import IV,S3,TMAX,dn,up
half=IV(0.5)
def certB(nT=240,nk=240,ny=60):
    worst=np.inf; g=np.linspace(0,1,nT+1)
    for i in range(nT):
        T=IV(dn(TMAX.l*g[i]) if i else 0.0,up(TMAX.h*g[i+1]))
        kk=np.linspace(0,0.5,nk+1); k=IV(kk[:-1],kk[1:])
        h=T*k; tb=1-k; mu=S3-T*tb; d=1+h.sq(); m=mu/d.sqrt()
        c=tb*(S3+mu)+3*T*k.sq(); V=d-mu*h; Mb=V/(2*d*d.sqrt())
        p=S3-T
        ph=((p.sq()-m.sq())*half).exp()            # phi(m)/phi(p)
        br=T*k*c*(1/(2*mu)-m*Mb-IV(3.5)*h/d)+c+k*(3*h-mu)
        A=(ph*mu*br/(4*d.cube()*d.sqrt())).l.min()
        # B(T): y = sqrt3 - T u, N' = sqrt3 - T v, 0<=v<=u<=1
        uu=np.linspace(0,1,ny+1); U,Vv=np.meshgrid(np.arange(ny),np.arange(ny),indexing='ij'); s=(Vv<=U)
        u=IV(uu[:-1][U[s]],uu[1:][U[s]]); v=IV(uu[:-1][Vv[s]],uu[1:][Vv[s]])
        k2=((u-v)*half); k2=IV(np.maximum(k2.l,0),k2.h); h2=T*k2; tb2=(u+v)*half; mu2=S3-T*tb2; d2=1+h2.sq(); m2=mu2/d2.sqrt(); N=S3-T*v
        B=(((N.sq()-m2.sq())*half).exp()*mu2*(tb2*(S3+mu2)+3*T*k2.sq())/(4*d2.cube()*d2.sqrt())).h.max()
        q=A/(B/6)
        worst=min(worst,q)
        if not q>1: return False,i,q
    return True,worst
def fi_low(T,H,r2,r3,n):
    """lower bound of the average (scaled by T^3 H^2)"""
    def mean(ra,rb):              # rho-coordinate of M(a,b) for a=sqrt3-T(1-H ra), b=sqrt3-T(1-H rb), and kappa, mu, d, h, thetabar
        kp=(rb-ra)*half; tb=1-H*(ra+rb)*half; mu=S3-T*tb; h=T*H*kp; d=1+h.sq(); rd=d.sqrt()
        return (ra+rb)*half-T*H*mu*kp.sq()/(rd*(1+rd)),kp,mu,d,h,tb,rd
    z=IV(np.zeros_like(T.l)); one=IV(np.ones_like(T.l))
    r13=mean(z,r3)[0]; r1q=mean(z,one)[0]
    tot=np.zeros_like(T.l)
    for j in range(n):
        s=IV(dn(j/n) if j else 0.0,up((j+1)/n)); rp=r2*s
        rpq,kp,mu,d,h,tb,rd=mean(rp,one)
        t1=kp.sq()*mu*(tb*(S3+mu)+3*T*H.sq()*kp.sq())/(2*d.sq()*(d-mu*h))
        Ma=(d+mu*h)/(2*d*rd)
        # R_b(A,B) with A=M(y1,y3), B=M(p,q)
        k2=(rpq-r13)*half; h2=T*H*k2; th=1-H*r13; a=S3-T*th; e=H*k2; d2=1+h2.sq()
        Nn=a*(S3+a)*th-5*(a.sq()-1)*e-4*a*T*e.sq()-(2*a.sq()-4)*T.sq()*e.cube()-4*a*T.cube()*(e.sq()).sq()   # -N/T
        t2=k2.sq()*Nn/(2*d2.sq()*(1-a*h2))*Ma
        # -P_b(C,D), C=M(y1,q), D=M(p,y3)
        rp3,kp3,mu3,d3,h3,tb3,rd3=mean(rp,r3); Ma3=(d3+mu3*h3)/(2*d3*rd3)
        k4=(rp3-r1q)*half; h4=T*H*k4; tb4=1-H*(rp3+r1q)*half; mu4=S3-T*tb4; d4=1+h4.sq()
        t3=k4.sq()*mu4*(tb4*(S3+mu4)+3*T*H.sq()*k4.sq())/(2*d4.sq()*(d4+mu4*h4))*Ma3
        tot=dn(tot+(t1-t2-t3).l)
    return tot/n
def certFI(n=10,maxdepth=40):
    g=[np.linspace(0,1,k+1) for k in (3,3,4,4)]
    I=np.array([(a,b,c,d) for a in range(3) for b in range(3) for c in range(4) for d in range(4)])
    lo=np.stack([g[i][I[:,i]] for i in range(4)],1); hi=np.stack([g[i][I[:,i]+1] for i in range(4)],1)
    total=0; worst=np.inf
    for depth in range(maxdepth):
        keep=lo[:,2]<=hi[:,3]; lo=lo[keep]; hi=hi[keep]
        if len(lo)==0: return True,total,worst,depth
        total+=len(lo)
        T=IV(np.maximum(dn(lo[:,0]*TMAX.l),0),up(hi[:,0]*TMAX.h)); H=IV(lo[:,1],hi[:,1]); r2=IV(lo[:,2],hi[:,2]); r3=IV(lo[:,3],hi[:,3])
        v=fi_low(T,H,r2,r3,n); ok=v>0
        if ok.any(): worst=min(worst,v[ok].min())
        lo=lo[~ok]; hi=hi[~ok]
        w=(hi-lo)*np.array([1,1,2,2]); i=np.argmax(w,1); r=np.arange(len(lo)); mid=(lo[r,i]+hi[r,i])/2
        l2=lo.copy(); h1=hi.copy(); h1[r,i]=mid; l2[r,i]=mid
        lo=np.concatenate([lo,l2]); hi=np.concatenate([h1,hi])
    return False,total,worst,len(lo)
if __name__=="__main__":
    t=time.time(); print("(B') own certificate:",certB(),"%.1fs"%(time.time()-t)); t=time.time()
    print("(FI) own certificate (ok, boxes, smallest lower bound, depth):",certFI(),"%.1fs"%(time.time()-t))
