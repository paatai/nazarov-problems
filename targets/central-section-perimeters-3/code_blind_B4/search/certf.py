# multipliers in the final parametrization; LP with exact structure at X=0.   (search only: floating point)
import numpy as np, sys, time, json
from scipy.optimize import linprog
from lp6 import UPf,low6,xmax,H0,M0,m_of
N=48; ps=np.arange(N)*np.pi/N; C,S=np.cos(ps),np.sin(ps); frq=np.abs(np.fft.fftfreq(N,1/N))*2.
absD=lambda G: np.real(np.fft.ifft(np.fft.fft(G,axis=-1)*frq,axis=-1))
OM=np.linspace(0,np.pi/2,9); NO=len(OM); COM=np.cos(ps[None]-OM[:,None]); SOM=np.sin(OM[:,None]-ps[None]); tt=COM**2; nt=COM*SOM; nn=SOM**2; q11=np.cos(OM)**2; q22=np.sin(OM)**2
KH,KF,KD,KP=3,6,3,5
names=['c2']+[f'h1_{k}' for k in range(KH+1)]+[f'h3_{k}' for k in range(KH+1)]+[f'h{m}{j}_{k}' for m in (0,1,3) for j in (1,2) for k in range(KH+1)]+[f'F_{k}' for k in range(KF+1)]+[f'dd_{k}' for k in range(KD+1)]+[f'dq_{k}' for k in range(KD+1)]+[f'P{j}_{k}' for j in (1,2,3) for k in range(KP+1)]+[f'T{j}_{k}' for j in (1,2,3) for k in range(KP+1)]
n=len(names); IX={s:i+1 for i,s in enumerate(names)}
def P123(X):
    r=np.sqrt(1+X); 
    P=[X/(1+X),(X/(1+X))**2,1-1/r]; PX=[1/(1+X)**2,2*X/(1+X)**3,.5/r**3]; PoX=[1/(1+X),X/(1+X)**2,1/(r*(1+r))]
    return P,PX,PoX
def comp(rho,x):
    """returns v0[k,3] (coefficients of T^2-part: const, Q, det), l[k,nc], g[k,nc,N]; index 0 = fixed part; val_c = v0*T^2 + X*(l - ...)"""
    X=x*x; T=rho-1; nc=NO+2; l=np.zeros((n+1,nc)); g=np.zeros((n+1,nc,N)); v0=np.zeros((n+1,3))
    s=np.sqrt(1+X*C*C); a2=X*C*C; k1=C*C/(s*(1+s)); k3=C*C*(1+s+s*s)/(s**3*(1+s)); Q=slice(1,1+NO); (P,PX,PoX)=P123(X)
    tk=lambda k: T**k; dtk=lambda k: rho*(k*T**(k-1) if k>0 else 0.)      # h and h_y = rho dh/drho
    # fixed part: -E2 - TD[rho a]
    g[0,0]=-rho*(S*S*(2+3*a2)/s+2*C*C); g[0,Q]=rho*(k3-S*S/s**3)*tt-2*rho*S*C*(1/s+1/s**3)*nt; g[0,-1]=-rho*k3
    def addu(k,u,uy): l[k,0]+=uy+u                      # Phi = u(T) (constant in X)
    def addw(k,w,wy): l[k,Q]+=(2*w+wy)*q22
    addw(0,.5*rho*T,rho*(.5*T+.5*rho)); addu(0,.5*rho*T,rho*(.5*T+.5*rho))
    i=IX['c2']; g[i,0]=rho*C*C/(1+s); v0[i,0]+=1
    for m,nm in ((1,'h1'),(3,'h3')):
        km=k1 if m==1 else k3
        for k in range(KH+1):
            i=IX[f'{nm}_{k}']; h,hy=tk(k),dtk(k)
            g[i,0]=hy*(-X*C*C*C*C*km/ (C*C) if False else -a2*km)+h*(-s*s*km-m*C*C*s**-m)
            g[i,Q]=h*(km+m*C*C*s**(-m-2))*tt
    for m in (0,1,3):
        for j in (1,2):
            for k in range(KH+1):
                i=IX[f'h{m}{j}_{k}']; h,hy=tk(k),dtk(k); B=X**(j-1)*S**(2*j)       # b^(2j)/X
                g[i,0]=B*(hy*a2*s**-m+h*(s**(2-m)-m*a2*s**-m+2*j*a2*s**-m))
                g[i,Q]=-h*B*(s**-m-m*a2*s**(-m-2))*tt+h*2*j*S*C*X**(j-1)*S**(2*j-2)*s**-m*nt
    for k in range(KF+1):
        i=IX[f'F_{k}']; f=tk(k); f1=dtk(k); f2=rho*((k*T**(k-1) if k>0 else 0.)+rho*(k*(k-1)*T**(k-2) if k>1 else 0.))   # F, F'=dF/dy, F''
        g[i,0]=(f2+3*f1)*X*S*S*C*C-f1*C*C; g[i,Q]=4*f1*S*C*nt+f1*C*C*nn
        l[i,0]+=-f*(2*rho-1); l[i,Q]+=(2*T*f+rho*f)*q22
        # u contains 2FT + w, w contains -FT  -> u: +FT ; w: -FT
        ft=f*T; fty=f1*T+f*rho; addu(i,ft,fty); addw(i,-ft,-fty)
    for k in range(KD+1):
        i=IX[f'dd_{k}']; q=tk(k)*T*T; qy=dtk(k)*T*T+tk(k)*2*T*rho; v0[i,2]+=tk(k); v0[i,0]-=tk(k); addw(i,-.5*q,-.5*qy); addu(i,-.5*q,-.5*qy)
        i=IX[f'dq_{k}']; v0[i,1]+=.5*tk(k); v0[i,0]-=tk(k); addu(i,-.5*q,-.5*qy)
    for j in (1,2,3):
        for k in range(KP+1):
            i=IX[f'P{j}_{k}']; h,hy=tk(k),dtk(k); l[i,0]+=hy*P[j-1]+2*(1+X)*h*PX[j-1]+h*P[j-1]+2*h*PoX[j-1]; l[i,Q]+=-2*h*PX[j-1]*q11-h*PoX[j-1]
            i=IX[f'T{j}_{k}']; l[i,Q]+=(2*h*P[j-1]+hy*P[j-1]+2*(1+X)*h*PX[j-1])*q22+h*PoX[j-1]; l[i,-1]+=-2*(h*PoX[j-1]+h*PX[j-1])
    l+=T*np.mean(g,-1); return v0,l,g
def delta(rho,x):      # upper bound for A^+ - A^-  as a function of phi
    return UPf(np.c_[np.full(N,min(rho,1.2114)),np.abs(x*C)])-low6(rho)
def lp(pts,wq=.5,wd=.5,rounds=14,cap=60.,verbose=True,shift=0.,dmin=.02,z0=None,tol=2e-5,tfix=None,pre=None):
    data=[]
    for rho,x in pts:
        v0,l,g=comp(rho,x); data.append((v0,l,absD(g)/(2*np.pi)*(np.pi/N),delta(rho,x)+shift))
    nc=NO+2; sel=np.r_[0,np.full(NO,1),2]; wt=np.r_[1.,np.full(NO,wq),wd]; rows=[];rhs=[]
    def add(ip,ic,neg):        # neg: boolean array where K<0  -> A-A^- = delta there, 0 elsewhere
        rho,x=pts[ip]; v0,l,K,d=data[ip]; X=x*x; T2=(rho-1)**2; r=v0[:,sel[ic]]*T2+X*(l[:,ic]+K[:,ic]@(d*neg)); sc=X+.3*T2+1e-9
        if X==0 : return
        rows.append(np.r_[-r[1:],X*wt[ic]]/sc); rhs.append(r[0]/sc)
    for ip,(rho,x) in enumerate(pts):
        for ic in range(nc): add(ip,ic,np.zeros(N,bool)); add(ip,ic,np.ones(N,bool))
    # delta polynomials nonnegative
    for rho in np.linspace(H0,M0,14):
        v0=comp(rho,0.)[0]
        for c,f in ((0,1.),(1,.5),(2,1.)): rows.append(np.r_[-v0[1:,c],0]); rhs.append(v0[0,c]-dmin*f)
    cc=np.zeros(n+1); cc[-1]=-1; 
    if pre is not None: rows+=pre[0]; rhs+=pre[1]
    for it in range(rounds):
        if tfix is None: res=linprog(cc,A_ub=np.array(rows),b_ub=np.array(rhs),bounds=[(-cap,cap)]*n+[(None,10)],method='highs')
        else:
            A=np.array(rows); wz=np.ones(n)
            A2=np.block([[A[:,:n],-A[:,:n],A[:,n:]]]); res=linprog(np.r_[wz,wz,0],A_ub=A2,b_ub=np.array(rhs),bounds=[(0,cap)]*(2*n)+[(tfix,tfix)],method='highs')
            if res.status==0: res.x=np.r_[res.x[:n]-res.x[n:2*n],res.x[-1]]
        if res.status!=0: print('LP',res.status,res.message); return None
        z=np.r_[1.,res.x[:-1]]; t=res.x[-1]; new=0; w=0
        for ip,(rho,x) in enumerate(pts):
            if x==0: continue
            v0,l,K,d=data[ip]; X=x*x; T2=(rho-1)**2; L=z@l; Kz=np.tensordot(z,K,1); val=(z@v0)[sel]*T2/X+L-np.maximum(-Kz,0)@d-t*wt
            for ic in np.nonzero(val*X/(X+.3*T2)<-tol)[0]: add(ip,ic,Kz[ic]<0); new+=1; w=min(w,val[ic]*X/(X+.3*T2))
        if verbose: print(f'  round {it}: t={t:.4f} new={new} worst={w:.1e} rows={len(rows)}',flush=True)
        if new==0 or w>-1e-4: break
    lp.last=(rows,rhs); return t,z
def values(z,pts,shift=0.):
    out=[]; sel=np.r_[0,np.full(NO,1),2]
    for rho,x in pts:
        v0,l,g=comp(rho,x); K=absD(np.tensordot(z,g,1))/(2*np.pi)*(np.pi/N); d=delta(rho,x)+shift; X=x*x
        val=(z@v0)[sel]*(rho-1)**2/max(X,1e-12)+z@l-np.maximum(-K,0)@d; out.append((rho,x,val[0],val[1:-1].min(),OM[val[1:-1].argmin()],val[-1]))
    return np.array(out)
def grid(nr,nx,x0=.02):
    pts=[]
    for rho in np.unique(np.r_[np.linspace(H0+.001,M0-1e-6,nr),.97,.99,1.,1.01,1.03]):
        xm=xmax(rho)
        for x in np.unique(np.r_[x0,.06,.12,np.linspace(.2,1.7,nx),xm]):
            if x<=xm+1e-9: pts.append((rho,x))
    return pts
if __name__=='__main__':
    pts=grid(15,10); print(len(pts),'points',n,'unknowns',flush=True); t0=time.time()
    r=lp(pts,shift=.012,wq=1.7,wd=1.2,verbose=False); print('t',r[0],'time',time.time()-t0,flush=True)
    r2=lp(pts,shift=.012,wq=1.7,wd=1.2,tfix=.93*r[0],pre=lp.last,verbose=False); z=r2[1]; print('sum |coef|',np.abs(r[1][1:]).sum(),'->',np.abs(z[1:]).sum(),'max',np.abs(z[1:]).max(),'time',time.time()-t0,flush=True)
    v=values(z,grid(41,31),shift=.012); print('fine grid minima: C0',v[v[:,2].argmin()],' Q',v[v[:,3].argmin()],' det',v[v[:,5].argmin()])
    np.save('zf2.npy',z)
