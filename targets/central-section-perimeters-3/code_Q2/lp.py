# Curated by Paata Ivanisvili
# own linear program for certificates of (Q0),(Q1),(Q2) (floating point; the result is verified afterwards in interval arithmetic by qcheck)
import numpy as np, sys, time
from scipy.optimize import linprog
from closed import sigf_v
NP=96; psi=np.arange(NP)*np.pi/NP; c=np.cos(psi); s=np.sin(psi); NF=64; phi=(np.arange(NF)+.5)*np.pi/2/NF
m_=np.arange(1,NP//2)
HE=(np.cos(2*np.outer(phi,m_))*m_)@(2/NP*np.cos(2*np.outer(m_,psi))); HO=(np.sin(2*np.outer(phi,m_))*m_)@(2/NP*np.sin(2*np.outer(m_,psi)))
def betaf(nu):
    b=np.sqrt(np.pi**2/4-nu*nu); K=np.pi/2*(1-1/b); lo,hi=0.,np.pi/2
    for _ in range(60):
        a=.5*(lo+hi)
        if a-np.sin(a)<K: lo=a
        else: hi=a
    return b*np.cos(hi)
class Fam:
    """h: degree dh; g_1..g_J of degree dg; F: y-degree py, chi-degree pj; e: ey, ej.  parameter vector: mu, h_0.., then g (i,j) i=y-power, then P(i,k), e(i,k)"""
    def __init__(f,dh=3,J=4,dg=2,py=2,pj=3,ey=2,ej=3): f.s=(dh,J,dg,py,pj,ey,ej); f.n=1+dh+1+(dg+1)*J+(py+1)*(pj+1)+(ey+1)*(ej+1)
    def split(f,v):
        dh,J,dg,py,pj,ey,ej=f.s; i=0; mu=v[0]; i=1; h=v[i:i+dh+1]; i+=dh+1; g=v[i:i+(dg+1)*J].reshape(dg+1,J); i+=(dg+1)*J; P=v[i:i+(py+1)*(pj+1)].reshape(py+1,pj+1); i+=(py+1)*(pj+1); return mu,h,g,P,v[i:].reshape(ey+1,ej+1)
    def rows(f,y,X):
        """returns l (4 x (n+1)) and zhat (5 x (n+1) x NF): last column = constant part; order z0,z11,z22,z12,zd; l0,l11,l22,ld"""
        dh,J,dg,py,pj,ey,ej=f.s; n=f.n; r=np.exp(y); w=r-1; C=np.sqrt(1+X*c*c); q=X/(1+X); dq=1/(1+X)**2; W=X*c*c/C**2; m=np.mean; c2=c*c; s2=s*s
        Z=np.zeros((5,n+1,NP)); L=np.zeros((4,n+1)); k=n
        Z[0,k]=-r*s2/C; Z[2,k]=-2*r*s2/C**3; Z[3,k]=-2*r*s*c/C**3; Z[4,k]=-r*c2*(1+C+C*C)/(C**3*(1+C)); k1=m(c2*(C+2)/(C*(1+C)**2))
        L[0,k]=w*m(Z[0,k])+.5*r*(2*r-1)+.5*r*w; L[1,k]=-.5*r*w*k1; L[2,k]=-.5*r*w*k1+.5*r*(4*r-3)*m(2/(C*(1+C)))-(1+X)*r*w*m(c2*(2*C+1)/(C**3*(1+C)**2))-2*r*w*m(s2/C**3)
        Z[0,0]=r*c2/(1+C); L[0,0]=w*m(Z[0,0]); i=1
        for a in range(dh+1):
            h=y**a; hp=a*y**(a-1) if a else 0.
            Z[0,i]=(.5*hp*X+2*h*X)*s2*c2-.5*h*c2*(1+X*s2); Z[1,i]=-1.5*h*s2*c2; Z[2,i]=h*(2*s2*c2+.5*c2*c2); Z[3,i]=h*(2*s*c*(c2-s2)-c2*c*s)
            L[0,i]=w/16*(hp*X+h*(4+3*X)); L[1,i]=-3/16*w*h; L[2,i]=-w*h/16; i+=1
        gam=[c2*W**(j-1)*((2*j+1)-2*j*W) for j in range(1,J+1)]
        for a in range(dg+1):
            for j in range(J):
                g=y**a; gp=a*y**(a-1) if a else 0.; G=gam[j]; Gi=G/C**2
                Z[0,i]=gp*c2*W**(j+1)+g*G; Z[1,i]=-g*Gi*c2; Z[2,i]=-g*Gi*s2; Z[3,i]=-2*g*Gi*c*s
                L[0,i]=w*m(Z[0,i]); L[1,i]=w*m(Z[1,i]); L[2,i]=w*m(Z[2,i]); i+=1
        for a in range(py+1):
            for k_ in range(pj+1):
                F=y**a*q**k_; Fy=(a*y**(a-1) if a else 0.)*q**k_; FX=y**a*(k_*q**(k_-1) if k_ else 0.)*dq
                L[0,i]=X*Fy+(2+X)*F+2*(1+X)*(F+X*FX); L[1,i]=-3*F-2*X*FX; L[2,i]=-F; i+=1
        for a in range(ey+1):
            for k_ in range(ej+1):
                e=y**a*q**k_; e_y=(a*y**(a-1) if a else 0.)*q**k_; eX=y**a*(k_*q**(k_-1) if k_ else 0.)*dq
                L[1,i]=.5*e; L[2,i]=.5*e+.5*X*(2*e+e_y)+(1+X)*(e+X*eX); L[3,i]=-2*e-X*eX; i+=1
        assert i==n
        ZH=np.empty((5,n+1,NF))
        for z in range(5): ZH[z]=Z[z]@(HO if z==3 else HE).T
        return L,ZH
def solve(fam,mu_,Lf,eU=5e-4,Ny=24,Nx=12,Nb=16,box=60.,iters=60,scale=(1.,.6,1.),verbose=True,rmin=None,tol=2e-4,pts=(),x0=None):
    M=np.sqrt(np.pi**2/4-1); P=[]
    ys=np.sort(np.concatenate((np.linspace(np.log(rmin or mu_),np.log(M),Ny),[-.012,0.,.012])))
    for y in ys:
        r=np.exp(y); Xm=r*r/mu_**2-1
        if r>=1: Xm=min(Xm,r*r/betaf(min(r,M-1e-12))**2)
        for t in np.linspace(0,1,Nx): 
            X=max(Xm*(.35*t+.65*t*t),1e-6); P.append((y,X))
            if Xm<1e-6: break
    P+=list(pts); data=[]
    for (y,X) in P:
        r=np.exp(y); L,Z=fam.rows(y,X); W=sigf_v(r,np.sqrt(X)*np.cos(phi))+eU-Lf(r); assert W.min()>0,(r,X,W.min()); data.append((y,X,L,Z*(W/(2*NF)*2/2)[None,None,:]*1.0,W))   # weight: (1/pi) int_0^{pi/2} W zhat = mean/2
    n=fam.n; bet=np.arange(Nb+1)*np.pi/2/Nb; A=[]; B=[]; x=np.zeros(n) if x0 is None else x0.copy(); e1=np.zeros(n+1); hist=[]
    CB=np.cos(bet)**2; SB=np.sin(bet)**2; CS=np.sin(bet)*np.cos(bet)
    for it in range(iters):
        X1=np.append(x,1.); add=0; worst=9
        for (y,X,L,Z,W) in data:
            r=np.exp(y); ex=np.zeros(n+1); ex[0]=ex[n]=(r-1)**2/X; cuts=[]
            z=X1@Z[0]; row=L[0]+ex+2*(Z[0]*(z<0)).sum(1); cuts.append((row,scale[0])); z=X1@Z[4]; cuts.append((L[3]+2*(Z[4]*(z<0)).sum(1),scale[2]))
            z1,z2,z3=X1@Z[1],X1@Z[2],X1@Z[3]
            for b in range(Nb+1):
                e_=z1*CB[b]+z2*SB[b]; p=(e_+z3*CS[b])<0; q=(e_-z3*CS[b])<0
                cuts.append((L[1]*CB[b]+L[2]*SB[b]+((Z[1]*CB[b]+Z[2]*SB[b])*(1.*p+q)).sum(1)+(Z[3]*CS[b]*(1.*p-q)).sum(1),scale[1]))
            for row,sc in cuts:
                v=row@X1/sc; worst=min(worst,v)
                if it==0 or v<cur-tol: nr=np.abs(row[:n]).max()+1; A.append(np.append(-row[:n],sc)/nr); B.append(row[n]/nr); add+=1
        hist.append(worst)
        if it and verbose and it%5==0: print(it,'cuts',len(B),'LP bound %.5f'%cur,'actual %.5f'%worst,flush=True)
        if it and add==0: break
        R=linprog(np.append(np.zeros(n),-1.),A_ub=np.array(A),b_ub=np.array(B),bounds=[(-box,box)]*n+[(-5,5)],method='highs')
        if R.status!=0: print('LP',R.message); return None
        x=R.x[:n]; cur=R.x[n]
        # drop inactive cuts from time to time
        if it%8==7: sl=np.array(B)-np.array(A)@R.x; keep=np.where(sl<.5)[0]; A=[A[i] for i in keep]; B=[B[i] for i in keep]
    if verbose: print('end',it,'LP bound %.5f'%cur,'actual %.5f'%worst)
    return x,cur,worst
def fine(fam,x,mu_,Lf,eU=5e-4,Ny=90,Nx=40,Nb=24,scale=(1.,.6,1.)):
    'margins on a fine grid; list of (value,type,y,X)'
    M=np.sqrt(np.pi**2/4-1); out=[]; X1=np.append(x,1.); bet=np.arange(Nb+1)*np.pi/2/Nb; CB=np.cos(bet)**2; SB=np.sin(bet)**2; CS=np.sin(bet)*np.cos(bet)
    for y in np.sort(np.append(np.linspace(np.log(mu_)+1e-4,np.log(M),Ny),0.)):
        r=np.exp(y); Xm=r*r/mu_**2-1
        if r>=1: Xm=min(Xm,r*r/betaf(min(r,M-1e-12))**2)
        for t in np.linspace(0,1,Nx):
            X=max(Xm*(.35*t+.65*t*t),1e-6); L,Z=fam.rows(y,X); W=(sigf_v(r,np.sqrt(X)*np.cos(phi))+eU-Lf(r))/NF; l=L@X1; z=np.einsum('i,kij->kj',X1,Z); neg=lambda a:(W*np.minimum(a,0)).sum()/2*2
            v0=(l[0]+(1+x[0])*(r-1)**2/X+neg(z[0]))/scale[0]; v2=(l[3]+neg(z[4]))/scale[2]
            q=np.array([l[1]*CB[b]+l[2]*SB[b]+.5*(neg(z[1]*CB[b]+z[2]*SB[b]+z[3]*CS[b])+neg(z[1]*CB[b]+z[2]*SB[b]-z[3]*CS[b])) for b in range(Nb+1)]); out+=[(v0,0,y,X),(q.min()/scale[1],1,y,X),(v2,2,y,X)]
    return out
def solve2(fam,mu_,Lf,rounds=4,verbose=True,**kw):
    pts=[]; x=None
    for k in range(rounds):
        R=solve(fam,mu_,Lf,pts=pts,verbose=False,x0=x,**kw)
        if R is None: return None
        x=R[0]; F=fine(fam,x,mu_,Lf); m=min(F)[0]
        if verbose: print('  round',k,'points',len(pts),'LP %.5f'%R[1],'fine grid %.5f'%m,'at rho %.4f X %.4f type %d'%(np.exp(min(F)[2]),min(F)[3],min(F)[1]),flush=True)
        if m>R[1]-6e-4: break
        F=sorted(F)[:400]; new=[]
        for v,t,y,X in F:
            if v<R[1]-3e-4 and all(abs(y-a)+.5*abs(np.log((X+.01)/(b+.01)))>.02 for a,b in new): new.append((y,X))
        pts+=new[:40]
    return x,R[1],m
def tables(fn='/agent/repos/nazarov-problems/targets/central-section-perimeters-3/code_A4/planar_tables.txt'):
    T=[l.split() for l in open(fn) if not l.startswith('#') and l.strip()]; r=np.array([float(t[0]) for t in T[1:]]); L=np.array([float(t[1]) for t in T[1:]]); return r,L
if __name__=='__main__':
    r,L=tables(); mu=float(sys.argv[1]); e=float(sys.argv[2]); fam=Fam(*[int(z) for z in sys.argv[3].split(',')]) if len(sys.argv)>3 else Fam()
    t=time.time(); R=solve(fam,mu,lambda q:np.interp(q,r,L)-e,rmin=max(mu,.63)); print('time %.0f'%(time.time()-t),'n',fam.n)
    if R: np.save('lp_%s_%s.npy'%(sys.argv[1],sys.argv[2]),R[0]); print(np.round(R[0],3))
