# Curated by Paata Ivanisvili
"""Search for the cell of the ball: 1<=lambda<=l2.  F_ball(x)>=t (x-1)^2, see Section 7 of the report."""
from search6 import *
def parball(s):
    th2=1.; a=BCU; xh=np.sqrt(1/8)*HCU*s.N2**(-1/6); Ga=Gam(a,xh); far=abs(a-1)>2e-2; C=f9(max((Ga[far]/(a[far]-1)**2).max(),49/6)*1.002); al_=np.linspace(s.N1/np.sqrt(s.l2)*BCU[0],BCU[0],6); a=np.r_[al_,a]; xh=np.r_[0*al_,xh]; ph=C*(a-1)**2
    z=np.unique(np.round(np.r_[np.linspace(1.02,1.3,15),np.linspace(1.34,s.R,12)],4)); g=(ph[None,:]-Gam(np.broadcast_to(a,(len(z),len(a))).copy(),np.maximum(xh[None,:],z[:,None]))).min(1)*(1-1e-3)-1e-5; g=np.maximum.accumulate(np.maximum(0,g)); s.c[('p',0.)]=(0.,0.,z,np.array([f9(v) for v in g])); s.C=C; return C
def ball(l2,x1=1.4,ep=.2,x2=1.3,dd=.45,ey=.2,nl=30):
    s=Cell(1.,l2,1.,1.0,M=160,nl=nl); s.N2=np.sqrt(l2); q=s.sup('N',lambda x:x**6); Nm=q[0]; cN=q; s=Cell(1.,l2,1.,Nm,M=160,nl=nl); C=parball(s); s.c[('b',0.)]=None; del s.c[('b',0.)]; lev,B=broad(s,0.); F=lambda x:x*x; X=lambda x:x**8-1
    qd=s.sup('F-',lambda x:-x*x); B1=f9(-qd[0]); cX=s.sup(('X',x1),lambda x:np.maximum(X(x)-X(x1),0)); BX=max(cX[0],0.); GG=lambda x:x**5-1-dd*X(x); G2=GG(x2); gn=lambda x:np.where(x>x2,G2,GG(x)); cY=s.sup(('Y',x2,dd),lambda x:np.abs(GG(x)-gn(x))); Bf=max(cY[0],0.); v2=Nm**(2/3); cy=v2*C*(nu2**2-nu4**2); mu=16*(1-B1)/5
    x=s.xf[abs(s.xf-1)>4e-3]; x=np.r_[x[::3],s.lev,s.lev+1e-7]; y=x**5-1
    base=lambda x,y: x**4+8*(x**4-(1+B1)*x*x+B1)-1-(2/3)*(x**6-1)-v2*C*nu4**2*y*y-cy*((1+ey)*gn(x)**2+(1+1/ey)*D2*Bf*np.abs(GG(x)-gn(x)))-mu*y
    Xh=lambda x:np.minimum(X(x),X(x1)); Xf=lambda x:np.maximum(X(x)-X(x1),0); st=lambda x:np.array([(x>xj)*b for xj,b in zip(lev,B)]).T
    k=cp.Variable();om=cp.Variable(len(lev),nonneg=True);t=cp.Variable(); w=1/(x-1)**2; LL=cp.multiply(w,base(x,y)+st(x)@om)-t
    pr=cp.Problem(cp.Maximize(t),[cp.SOC(LL+1,cp.vstack([2*np.sqrt(5*(1+ep)*w)*(F(x)-k*Xh(x)-1),2*np.sqrt(5*(1+1/ep)*D2*BX*Xf(x)*w)*k,LL-1]),axis=0),cp.sum(om)<=1]); pr.solve(solver=cp.CLARABEL); o=np.maximum(om.value,0)
    return float(t.value),dict(C=C,Nm=Nm,B1=B1,BX=BX,Bf=Bf,k=float(k.value),om=[(float(a),round(float(b),3)) for a,b in zip(lev,o) if b>1e-3],s=s,cN=cN,x1=x1,ep=ep,x2=x2,dd=dd,ey=ey,lev=lev,o=o,qd=qd,cX=cX,cY=cY)
if __name__=='__main__':
    for l2 in (1.003,1.006,1.01,1.015,1.02):
        best=None
        for x1 in (1.25,1.4,1.55):
            for x2 in (1.25,1.4):
                for dd in (.3,.4,.5):
                    b=ball(l2,x1=x1,x2=x2,dd=dd)
                    if best is None or b[0]>best[0]: best=b
        print('l2',l2,'t %.4f'%best[0],{k:v for k,v in best[1].items() if k in ('C','Nm','B1','BX','Bf','k','x1','x2','dd','om')},flush=True)
