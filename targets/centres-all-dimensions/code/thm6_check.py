# Curated by Paata Ivanisvili
"""Theorem 6 (b,o relative to the mean width, d=10,11): cover of 0<=t<=0.945, 1-g<=zeta<=1+(1-t)/(d-2) by rectangles; for each rectangle a
piecewise linear function phi (found by linear programming) is checked:
 (V1) b*phi(a)+a*phi(-b) <= (a+b)*[max(a,c+b/n)+(1-1/n)b] for a,b>=0, phi(0)<=c, c=(d-2)/n*zeta_min;
 (V2) min over tau in [-t_max,1] of J_phi(tau)-C*tau, plus t_min/(2n), is larger than the target:
      zeta_max/(1-g) if t_max<=0.9,  zeta_max+(1-t_min)/(1.3(d-2)) if t_min>=0.9.
The checks are done in double precision with the safety margin 1e-9 (rounding errors are below 1e-12)."""
import numpy as np, sys
from math import gamma,sqrt,pi
from multiprocessing import Pool
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,vstack,csr_matrix
pos=np.concatenate([[0,.006,.013,.022,.034,.05,.07,.095],np.linspace(.12,1.5,56),1.5*(16/1.5)**(np.arange(1,31)/30.)]); NODES=np.concatenate([-pos[:0:-1],pos]); Z0=len(pos)-1; MARG=1e-9
def Jrows(taus,m):
    # J of the hat functions: from slope jumps; J(|m-mi|)=sqrt(1-2 mi tau+mi^2)/2, J(1)=1/2, J(m)=tau/2
    K=len(m); D=np.zeros((K,K))         # slope jumps as linear function of nodal values
    h=np.diff(m); 
    for i in range(K):
        if i>0: D[i,i]-=1/h[i-1]; D[i,i-1]+=1/h[i-1]
        else: D[i,i]-=1/m[0]            # slope phi(m0)/m0 to the left of m0
        if i<K-1: D[i,i]-=1/h[i]; D[i,i+1]+=1/h[i]
        else: D[i,i]+=1/m[-1]
    R=np.sqrt(np.maximum(0,1-2*np.outer(taus,m)+m[None,:]**2))      # tau x node
    sl=np.zeros(K); sl[0]=1/m[0]; sr=np.zeros(K); sr[-1]=1/m[-1]; B=(sl+sr)/2
    # phi(m)=A+B m+1/2 sum d_i |m-m_i|; A from phi(0)
    A=np.zeros(K); A[Z0]=1; A-=.5*(np.abs(m)[:,None]*D).sum(0)
    return .25*R @ D+.5*A[None,:]+.5*np.outer(taus,B),D,A,B
KAP=lambda n:2-1/n+2*sqrt(1-1/n)
SUB=6
def cells(n,c):
    """list of vertices (a,b) with interpolation data for phi(a), phi(-b): cells of the node grid; cells that meet the line a=c+b/n are divided into SUB x SUB parts"""
    a=pos; h=np.diff(a); k=len(h); i,j=np.meshgrid(np.arange(k),np.arange(k),indexing='ij'); i=i.ravel(); j=j.ravel(); keep=(i+j)>0; i=i[keep]; j=j[keep]
    cross=(a[i]<c+a[j+1]/n)&(a[i+1]>c+a[j]/n); I=[i[~cross]]; J=[j[~cross]]; X0=[np.zeros((~cross).sum())]; Y0=[X0[0]]; W=[np.ones((~cross).sum())]
    for p in range(SUB):
        for q in range(SUB): I.append(i[cross]); J.append(j[cross]); X0.append(np.full(cross.sum(),p/SUB)); Y0.append(np.full(cross.sum(),q/SUB)); W.append(np.full(cross.sum(),1/SUB))
    I=np.concatenate(I);J=np.concatenate(J);X0=np.concatenate(X0);Y0=np.concatenate(Y0);W=np.concatenate(W)
    ac=a[I]+(X0+W/2)*h[I]; bc=a[J]+(Y0+W/2)*h[J]; br=np.where(ac>=c+bc/n,1,2); ha=W*h[I]; hb=W*h[J]; corr=np.where(br==1,ha**2+(1-1/n)*hb**2,hb**2)/4
    out=[]
    for u in (0,1):
        for v in (0,1): out.append((I,J,X0+u*W,Y0+v*W,br,corr))
    return [np.concatenate(z) for z in zip(*out)]
def lp(n,c,t):
    m=NODES; K=len(m); taus=-t+(1+t)*(1-np.cos(np.linspace(0,np.pi,33)))/2; R,_,_,_=Jrows(taus,m)
    I,J,x,y,br,corr=cells(n,c); al=pos[I]*(1-x)+pos[I+1]*x; be=pos[J]*(1-y)+pos[J+1]*y; s=al+be; W=np.where(br==1,al+(1-1/n)*be,c+be)-corr/s-1e-7; r=np.arange(len(I))
    M=coo_matrix((np.r_[be/s*(1-x),be/s*x,al/s*(1-y),al/s*y],(np.r_[r,r,r,r],np.r_[Z0+I,Z0+I+1,Z0-J,Z0-J-1])),shape=(len(I),K+2)).tocsr(); e=np.zeros((1,K+2)); e[0,Z0]=1
    L=pos[-1]; T=np.zeros((2,K+2)); T[0,K-1]=1/L; T[0,0]=1/L; T[1,Z0+1]=.5; T[1,Z0-1]=.5       # tail slopes, cell at 0
    res=linprog(np.r_[np.zeros(K+1),-1],A_ub=vstack([csr_matrix(np.c_[-R,taus,np.ones(len(taus))]),M,csr_matrix(e),csr_matrix(T)]),b_ub=np.r_[np.zeros(len(taus)),W,c-1e-6,KAP(n)-1e-4,c+pos[1]/2-1e-6],bounds=[(None,None)]*(K+2),method='highs')
    return res.x[:K],res.x[K]
def V1(n,c,f):
    """min over all cells of a rigorous lower bound of G/(a+b), G=(a+b)W-b phi(a)-a phi(-b); separately the cell at 0 and the tails"""
    a=pos; fp=f[Z0:]; fm=f[Z0::-1]; I,J,x,y,br,corr=cells(n,c); al=a[I]*(1-x)+a[I+1]*x; be=a[J]*(1-y)+a[J+1]*y
    m1=(((al+be)*np.where(br==1,al+(1-1/n)*be,c+be)-be*(fp[I]*(1-x)+fp[I+1]*x)-al*(fm[J]*(1-y)+fm[J+1]*y)-corr)/(al+be)).min()
    sA=(fp[1]-fp[0])/a[1]; sB=(fm[1]-fm[0])/a[1]; m0=(c-fp[0])-max(0,sA+sB-1)*a[1]/2
    L=a[-1]; sp=fp[-1]/L; sm=fm[-1]/L; both=KAP(n)-sp-sm; h=np.diff(a); x=a; tail=np.inf
    # one variable y>=L, the other x in a cell: G_1 is a quadratic in y; either its discriminant is <=0, or value and y-derivative at L are >=0
    for fx,ss,A2,X2 in ((fm,sp,1.0,1-1/n),(fp,sm,1-1/n,1.0)):      # G_1=A2 y^2+((2-1/n)x-ss x-fx)y+X2 x^2
        d1=KAP(n)*x-ss*x-fx; val=A2*L*L+((2-1/n)*x-ss*x-fx)*L+X2*x*x; der=2*A2*L+(2-1/n)*x-ss*x-fx
        A=np.minimum(d1[:-1],d1[1:]); B=np.minimum(np.minimum(val[:-1],val[1:])-X2*h*h/4,np.minimum(der[:-1],der[1:])); tail=min(tail,np.maximum(A,B).min())
    return min(m1,m0,tail),both
def V2(f,C,t):
    m=NODES; _,D,A,B=Jrows(np.array([0.]),m); d=D @ f; a0=A @ f; b0=B @ f
    x=np.linspace(0,np.pi,1601); tau=-t+(1+t)*(1-np.cos(x))/2; ta,tb=tau[:-1],tau[1:]; tm=(ta+tb)/2
    S=lambda y:np.sqrt(np.maximum(0,1-2*np.outer(y,m)+m[None,:]**2)); Sa,Sb,Sm=S(ta),S(tb),S(tm); p=d>0
    dSm=-m[None,:]/np.maximum(Sm,1e-300); lin=lambda y:.5*a0+.5*b0*y-C*y
    va=.25*(Sa[:,p] @ d[p]+(Sm[:,~p]+dSm[:,~p]*(ta-tm)[:,None]) @ d[~p])+lin(ta); vb=.25*(Sb[:,p] @ d[p]+(Sm[:,~p]+dSm[:,~p]*(tb-tm)[:,None]) @ d[~p])+lin(tb)
    return min(va.min(),vb.min())
def cell(arg):
    d,t0,t1,z0,z1=arg; n=d-1; g=gamma(d/2)/(sqrt(pi)*gamma((d+1)/2))/(d-2); c=(d-2)/n*z0
    f,C=lp(n,c,t1); lo,disc=V1(n,c,f)
    if not(lo>MARG and disc>MARG and f[Z0]<c): return arg,None
    val=V2(f,C,t1)+t0/(2*n); tar=z1/(1-g) if t1<=.9 else z1+(1-t0)/(1.3*(d-2)); return arg,val-tar
def run(d,pool):
    g=gamma(d/2)/(sqrt(pi)*gamma((d+1)/2))/(d-2); todo=[]
    ts=np.r_[np.arange(0,.9-1e-9,.02 if d==11 else .01),.9,.91,.92,.93,.945]
    for t0,t1 in zip(ts[:-1],ts[1:]):
        ztop=1+(1-t0)/(d-2); zb=1-g; zz=[ztop]; w=.004 if d==11 else .001
        while zz[-1]>zb: zz.append(max(zb,zz[-1]-w)); w*=1.6
        todo+=[(d,t0,t1,b,a) for a,b in zip(zz[:-1],zz[1:])]
    ok=0; worst=9
    while todo:
        nxt=[]
        for arg,v in pool.imap_unordered(cell,todo,chunksize=1):
            if v is not None and v>MARG: ok+=1; worst=min(worst,v)
            else:
                _,t0,t1,z0,z1=arg
                if z1-z0<2e-4: print('OPEN',arg,v,flush=True); continue
                if (t1-t0)/(d-2)>1.3*(z1-z0): tm=(t0+t1)/2; nxt+=[(d,t0,tm,z0,z1),(d,tm,t1,z0,z1)]
                else: zm=(z0+z1)/2; nxt+=[(d,t0,t1,z0,zm),(d,t0,t1,zm,z1)]
        # drop parts above the upper bound of zeta
        todo=[(d,a,b,z0,min(z1,1+(1-a)/(d-2))) for _,a,b,z0,z1 in nxt if z0<1+(1-a)/(d-2)]; print('d=%d: %d rectangles verified, %d to be divided further'%(d,ok,len(todo)),flush=True)
    print('d=%d: all rectangles verified: %d, smallest excess over the target %.2e'%(d,ok,worst),flush=True)
if __name__=="__main__":
    with Pool(8) as p:
        for d in map(int,sys.argv[1:]): run(d,p)
