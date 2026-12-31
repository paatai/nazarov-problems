# Curated by Paata Ivanisvili
# LP in the diagonal class, n = 2, A-field.  P kernel = c0 P_M + PSD part (y_p(v) >= 0) + pointwise nonnegative part.
import numpy as np, sys, time, pickle
from scipy.optimize import linprog
import scipy.sparse as sp
from fock_socp import kap0
cst=(1+2**-.5)/2
def series(ze,q,L,D,pw=2.5,c32=1.5):
    # coefficients [r1^i r2^j], i+j<=D, of L (1-r1r2)^{c32} (A0 - (1-q)(r1 ze + r2 zebar) - qL r1r2)^{-pw}, A0=(1-q)+qL ; arrays over points
    n=len(ze); A0=(1-q)+q*L; al=(1-q)/A0; be=q*L/A0; G=np.zeros((D+1,D+1,n),complex); G[0,0]=1.
    # (1-u)^{-pw}, u = al(r1 z+r2 zb)+be r1r2. Euler: use N = r1 d1 + r2 d2 on G: (1-u) N G = pw (N u) G, N u = al(r1 z+r2 zb)+2 be r1 r2
    for d in range(1,D+1):
        for i in range(d+1):
            j=d-i; s=np.zeros(n,complex)
            if i>0: s+=al*ze*((d-1)+pw)*G[i-1,j]
            if j>0: s+=al*np.conj(ze)*((d-1)+pw)*G[i,j-1]
            if i>0 and j>0: s+=be*((d-2)+2*pw)*G[i-1,j-1]
            G[i,j]=s/d
    # multiply by (1-r1r2)^{c32}
    cb=[1.]
    for k in range(1,D//2+1): cb.append(cb[-1]*(k-1-c32)/k)
    H=np.zeros((D+1,D+1,n))
    for i in range(D+1):
        for j in range(D+1-i): H[i,j]=sum(cb[k]*G[i-k,j-k].real for k in range(min(i,j)+1))*L*A0**-pw
    return H
def setup(D,th,lams,pts,vg):
    K=kap0(D); P=[(p+l,p) for l in range(D+1) for p in range((D-l)//2+1)]; P=sorted(P,key=lambda z:(sum(z),-z[0])); ix={p:i for i,p in enumerate(P)}; nJ=len(lams); ze,q=pts
    Ls=[1.+4*l for l in lams]; S0=series(ze,q,1.,D); Sj=[series(ze,q,L,D) for L in Ls]
    sym=lambda H,p:(H[p[0],p[1]]+H[p[1],p[0]])/(1. if p[0]!=p[1] else 2.)   # sum over (p1,p2),(p2,p1)
    w0=np.array([sym(S0,p) for p in P]); wj=np.array([[sym(s,p) for p in P] for s in Sj]); return dict(K=K,P=P,ix=ix,w0=w0,wj=wj,Ls=Ls,lams=lams,vg=vg,D=D,th=th)
def k0(S,p): return S['K'][p[0]-p[1],p[1]]
def build(S,m,c0,useS=True,useY=True,yl=None):
    P,ix,lams,vg,D,th=S['P'],S['ix'],S['lams'],S['vg'],S['D'],S['th']; nJ=len(lams); nP=len(P); sc=np.array([th**sum(p) for p in P]); yL=[0.]+list(lams); nY=len(yL)
    # variables: c_{pj} (scaled by th^d), p != 0 ; y_{p,j} (scaled) ; eps
    nc=nP*nJ; ny=nP*nY if useY else 0; N=nc+ny+1; rows=[]; rhs=[]
    f=np.array([1-np.exp(-l*vg) for l in lams]); f1=np.array([l*np.exp(-l*vg) for l in lams]); f2=-np.array([l*l*np.exp(-l*vg) for l in lams]); f3=np.array([l**3*np.exp(-l*vg) for l in lams])
    # R_p(v) >= eps*sc ; R-4R'
    for p in P:
        d=sum(p); 
        if d==0: continue
        i=ix[p]; low=[((p[0]-1,p[1]),p[0]),((p[0],p[1]-1),p[1])]; const=-d*k0(S,p); A=np.zeros((len(vg),N)); A2=np.zeros((len(vg),N))
        for j in range(nJ):
            A[:,i*nJ+j]+=(4*vg*f2[j]+(2-vg)*f1[j]-d*f[j])*sc[i]; A2[:,i*nJ+j]+=(4*f2[j]+4*vg*f3[j]-f1[j]+(2-vg)*f2[j]-d*f1[j])*sc[i]
        for pp,wt in low:
            if wt==0: continue
            pp=(max(pp),min(pp)); ii=ix[pp]; const+=wt*k0(S,pp)
            if sum(pp)>0:
                for j in range(nJ): A[:,ii*nJ+j]+=wt*f[j]*sc[ii]; A2[:,ii*nJ+j]+=wt*f1[j]*sc[ii]
        low_=m if p==(1,0) else 0.
        B=A.copy(); B[:,-1]=-sc[i]*(p!=(1,0)); rows.append(-B); rhs.append(np.full(len(vg),const-low_))
        if useS: B=A-4*A2; B[:,-1]=-sc[i]*(p!=(1,0)); rows.append(-B); rhs.append(np.full(len(vg),const-low_))
    # physical: sum kap0 w0 + sum c (w0-wj) - c0 w0[0] - sum y wj/L >= eps*w0[0]
    npt=S['w0'].shape[1]; A=np.zeros((npt,N)); const=np.array([k0(S,p) for p in P])@S['w0']-c0*S['w0'][ix[(0,0)]]
    for p in P:
        i=ix[p]
        if sum(p)>0:
            for j in range(nJ): A[:,i*nJ+j]=(S['w0'][i]-S['wj'][j][i])*sc[i]
        if useY:
            for j in range(nY): A[:,nc+i*nY+j]=-(S['w0'][i] if j==0 else S['wj'][j-1][i]/S['Ls'][j-1])*sc[i]
    nr=np.maximum(S['w0'][ix[(0,0)]],0); A[:,-1]=-.1*nr; rows.append(-A); rhs.append(const)
    if useY:
        E=np.array([np.exp(-l*vg) for l in yL])
        for p in P: i=ix[p]; B=np.zeros((len(vg),N)); B[:,nc+i*nY:nc+(i+1)*nY]=-E.T; rows.append(B); rhs.append(np.zeros(len(vg)))
    return np.vstack(rows),np.concatenate(rhs),nc,ny
def solve(S,m,c0,cb=30.,**kw):
    A,b,nc,ny=build(S,m,c0,**kw); N=A.shape[1]; nJ=len(S['lams']); bd=[(-cb,cb)]*(nc+ny)+[(-50,1)]
    for j in range(nJ): bd[j]=(0,0)
    r=linprog(np.concatenate([np.zeros(N-1),[-1.]]),A_ub=A,b_ub=b,bounds=bd,method='highs'); return r
def points(nr=9,na=13,nq=12):
    R=.5*np.sin(np.linspace(.05,np.pi/2,nr)); an=np.linspace(0,np.pi,na); qq=np.concatenate([[0.,.003,.02],np.linspace(.06,1,nq)]); Z=[(r*np.exp(1j*t),x) for r in R for t in an for x in qq]+[(0j,x) for x in qq]; return np.array([z[0] for z in Z]),np.array([z[1] for z in Z])
if __name__=='__main__':
    D=int(sys.argv[1]); th=float(sys.argv[2]); lams=(.25,1.,3.,9.); vg=np.concatenate([np.linspace(0,4,17),np.linspace(4.5,14,14),np.geomspace(16,150,9)]); t=time.time(); S=setup(D,th,lams,points(),vg); print('setup %.0fs'%(time.time()-t),'nP',len(S['P']),flush=True)
    for m,c0,us,uy in ((0.,.05,False,False),(0.,.05,False,True),(0.,.05,True,True),(.1*2*cst,.05,True,True)):
        t=time.time(); r=solve(S,m,c0,useS=us,useY=uy); print('D',D,'th',th,'m %.3f'%m,'c0',c0,'S' if us else '-','Y' if uy else '-',r.status,'eps',None if r.x is None else round(r.x[-1],5),'%.0fs'%(time.time()-t),flush=True)
