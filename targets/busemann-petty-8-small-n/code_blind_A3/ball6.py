# Curated by Paata Ivanisvili
"""Search for the cells of the first kind: l1<=lambda<=l2, all N.  F(x)>=t (x-1)^2, see Section 7 of the report."""
from search6 import *
def parball(s):
    th2=min(1.,s.N2/np.sqrt(s.l1)); a=th2*BCU; xh=np.sqrt(s.l1/8)*HCU*s.N2**(-1/6); Ga=Gam(a,xh); far=abs(a-1)>2e-2; C=f9(max((Ga[far]/(a[far]-1)**2).max(),49/6)*1.002); al_=np.linspace(s.N1/np.sqrt(s.l2)*BCU[0],th2*BCU[0],6); a=np.r_[al_,a]; xh=np.r_[0*al_,xh]; ph=C*(a-1)**2
    z=np.unique(np.round(np.r_[np.linspace(1.02,1.3,15),np.linspace(1.34,s.R,12)],4)); g=(ph[None,:]-Gam(np.broadcast_to(a,(len(z),len(a))).copy(),np.maximum(xh[None,:],z[:,None]))).min(1)*(1-1e-3)-1e-5; g=np.maximum.accumulate(np.maximum(0,g)); s.c[('p',0.)]=(0.,0.,z,np.array([f9(v) for v in g])); s.C=C; return C
def ball(l1,l2,x1=1.4,ep=.2,x2=1.3,dd=.45,ey=.2,nl=30):
    s=Cell(l1,l2,1.,1.0,M=160,nl=nl); s.N2=np.sqrt(l2); q=s.sup('N',lambda x:x**6); Nm=q[0]; cN=q; q0=s.sup('N-',lambda x:-x**6); ki0=s.ki; Nl=max(1.,-q0[0]); s=Cell(l1,l2,Nl,Nm,M=160,nl=nl); C=parball(s); s.c[('b',0.)]=None; del s.c[('b',0.)]; lev,B=broad(s,0.); F=lambda x:x*x; X=lambda x:x**8-1
    qd=s.sup('F-',lambda x:-x*x); B1=f9(-qd[0]); cX=s.sup(('X',x1),lambda x:np.maximum(X(x)-X(x1),0)); BX=max(cX[0],0.); GG=lambda x:x**5-1-dd*X(x); G2=GG(x2); gn=lambda x:np.where(x>x2,G2,GG(x)); cY=s.sup(('Y',x2,dd),lambda x:np.abs(GG(x)-gn(x))); Bf=max(cY[0],0.); v2=Nm**(2/3); v1=Nl**(2/3); cy=v2*C*(nu2**2-nu4**2); mu=16*(1-B1)/5
    x=s.xf[abs(s.xf-1)>4e-3]; x=np.r_[x[::3],s.lev,s.lev+1e-10]; y=x**5-1
    base=lambda x,y: x**4+8*(x**4-(1+B1)*x*x+B1)-1-(2/3)*(x**6-1)-v2*C*nu4**2*y*y-cy*((1+ey)*gn(x)**2+(1+1/ey)*D2*Bf*np.abs(GG(x)-gn(x)))-mu*y
    Xh=lambda x:np.minimum(X(x),X(x1)); Xf=lambda x:np.maximum(X(x)-X(x1),0); st=lambda x:np.array([(x>xj)*b for xj,b in zip(lev,B)]).T*v1
    k=cp.Variable();om=cp.Variable(len(lev),nonneg=True);t=cp.Variable(); w=1/(x-1)**2; LL=cp.multiply(w,base(x,y)+st(x)@om)-t
    pr=cp.Problem(cp.Maximize(t),[cp.SOC(LL+1,cp.vstack([cp.multiply(2*np.sqrt(5*(1+ep)*w),F(x)-k*Xh(x)-1),2*np.sqrt(5*(1+1/ep)*D2*BX*Xf(x)*w)*k,LL-1]),axis=0),cp.sum(om)<=1]); pr.solve(solver=cp.CLARABEL); o=np.maximum(om.value,0)
    return float(t.value),dict(C=C,Nl=Nl,q0=q0,ki0=ki0,Nm=Nm,B1=B1,BX=BX,Bf=Bf,k=float(k.value),om=[(float(a),round(float(b),3)) for a,b in zip(lev,o) if b>1e-3],s=s,cN=cN,x1=x1,ep=ep,x2=x2,dd=dd,ey=ey,lev=lev,o=o,qd=qd,cX=cX,cY=cY)
def bestball(l1,l2,z=None,rounds=2):
    z=z or dict(x1=1.45,x2=1.35,dd=.35,ep=.2,ey=.2); best=ball(l1,l2,**z)
    for _ in range(rounds):
        imp=False
        for k,fs in (('dd',(.05,-.05)),('x1',(.08,-.08)),('x2',(.08,-.08)),('ep',(1.5,1/1.5)),('ey',(1.5,1/1.5))):
            for f in fs:
                q=dict(z); q[k]=z[k]*f if k[0]=='e' else z[k]+f; b=ball(l1,l2,**q)
                if b[0]>best[0]+1e-3: best=b; z=q; imp=True; break
        if not imp: break
    return best,z
def rec(b,z,t0=.5):
    """record of kind 'ball' for the certificate; the function is checked on a fine grid"""
    s=b['s']; de,al,zt,g=s.c[('p',0.)]; o=b['o']; keep=[j for j in range(len(o)) if o[j]>1e-6]; k=f9(b['k']); om=[f9(o[j]*(1-1e-6)) for j in keep]; lev=[float(b['lev'][j]) for j in keep]
    r=dict(kind='ball',l1=s.l1,l2=s.l2,N1=s.N1,N2=s.N2,ki=s.ki,C=b['C'],z=[float(v) for v in zt],gl=[float(v) for v in g],cd=b['qd'],cX=b['cX'],cY=b['cY'],k=k,lev=lev,om=om,cM=[s.c[('t',b['lev'][j])] for j in keep],t0=t0,**z)
    F=lambda x:x*x; X=lambda x:x**8-1; x1,x2,dd,ep,ey=[z[q] for q in ('x1','x2','dd','ep','ey')]; B1=b['B1']; v2=s.N2**(2/3); v1=s.N1**(2/3); GG=lambda x:x**5-1-dd*X(x); u=np.r_[s.xf,np.array(lev)+1e-9]; u=u[abs(u-1)>2e-3]; y=u**5-1; gn=np.where(u>x2,GG(x2),GG(u)); C=b['C']; cy=v2*C*(nu2**2-nu4**2); Bd=dict(zip(s.lev,broad(s,0.)[1]))
    P=u**4+8*(u**4-(1+B1)*u*u+B1)-1-(2/3)*(u**6-1)-v2*C*nu4**2*y*y-cy*((1+ey)*gn**2+(1+1/ey)*D2*max(0,b['cY'][0])*abs(GG(u)-gn))-16*(1-B1)/5*y-5*(1+ep)*(F(u)-k*np.minimum(X(u),X(x1))-1)**2-5*(1+1/ep)*D2*k*k*max(0,b['cX'][0])*np.maximum(X(u)-X(x1),0)+v1*sum(o_*Bd[l_]*(u>l_) for o_,l_ in zip(om,lev))
    r['t']=float((P/(u-1)**2).min()); return r,dict(l1=s.l1,l2=s.l2,lo=b['q0'],hi=b['cN'],ki=b['ki0'])
if __name__=='__main__':
    t0=time.time(); z=None; S=[]; R=[]
    for l1,l2 in ((1.,1.015),(1.015,1.03)):
        b,z=bestball(l1,l2,z,3); r,st=rec(b[1],z); S.append(st); R.append(r); print(l1,l2,'t %.4f fine %.4f'%(b[0],r['t']),z,'%.0fs'%(time.time()-t0),flush=True)
    json.dump(dict(note='Curated by Paata Ivanisvili',K={str(p):KT[p] for p in PS},strips=S,cells=R),open(sys.argv[1],'w'))
