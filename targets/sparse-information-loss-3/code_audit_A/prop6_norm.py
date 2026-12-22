# Curated by Paata Ivanisvili
# Hostile audit A, own test of Proposition 6 (n=2, q=2): the weight of Section 3.1 on polar cells, neighbours included.
# Cells: log-polar cells around 0 (annuli 2^{-l-1}<|x|<2^{-l}, l=-2..m-1, core as cells of a disc) and, inside every B_i, log-polar cells around p_i.
# Matrix a(x,y)=K(x-y) sqrt(w(x)sigma(y)|c(x)||c(y)|); entries of close cells by averaging K over sub-points; self term = average over sub-points of the p.v. (0 for symmetric cells).
import numpy as np, sys, time
def polar(c,r0,r1,nr,na,sub=3):
    """cells of the annulus r0<|x-c|<r1; returns centres, areas, subpoints"""
    P=[];A=[];S=[]
    e=np.exp(np.linspace(np.log(r0),np.log(r1),nr+1)); t=np.linspace(0,2*np.pi,na+1)
    for i in range(nr):
        for j in range(na):
            rr=np.sqrt(e[i]**2+(np.arange(sub)+.5)/sub*(e[i+1]**2-e[i]**2)); tt=t[j]+(np.arange(sub)+.5)/sub*(t[j+1]-t[j])
            sp=np.array([[c[0]+a*np.cos(b),c[1]+a*np.sin(b)] for a in rr for b in tt]); P.append(sp.mean(0)); A.append((e[i+1]**2-e[i]**2)*(t[j+1]-t[j])/2); S.append(sp)
    return P,A,S
def build(N,om,na=16,nr=2,sub=3):
    # N peaks at the levels 2,...,N+1; the core lies L0 levels below them (in the audited file: m=N levels, N-L0-1 peaks; same up to constants)
    rho=.1; n=2; q=2.; al=n+q/2; de=1./N**2; L0=5+int(np.ceil(np.log2(N))); m=N+1+L0; I=range(2,N+2)
    P=[];A=[];S=[];W=[]
    s0=lambda r: np.where(r<=2.**-m,4.**m,np.where(r<=1,1/(N*np.maximum(r,1e-300)**2),1./N))
    peaks={i:np.array([0,2.**-i]) for i in I}
    def add(Pc,Ac,Sc,wf):
        for p,a,s in zip(Pc,Ac,Sc): P.append(p);A.append(a);S.append(s);W.append(np.mean([wf(x) for x in s]))
    w0=lambda x: 1/s0(np.hypot(*x))
    inB=lambda x: any(np.hypot(*(x-c))<rho*2.**-i for i,c in peaks.items())
    for l in range(-2,m):
        Pc,Ac,Sc=polar((0,0),2.**(-l-1),2.**-l,nr,na,sub); keep=[k for k in range(len(Pc)) if not inB(Pc[k])]
        add([Pc[k] for k in keep],[Ac[k] for k in keep],[Sc[k] for k in keep],w0)
    Pc,Ac,Sc=polar((0,0),2.**-m/8,2.**-m,3,12,sub); add(Pc,Ac,Sc,w0)
    for i,c in peaks.items():
        R=rho*2.**-i; g=lambda x: (max(np.hypot(*(x-c))/2.**-i,de)/rho)**(-al)
        k=int(np.ceil(np.log2(rho/(de/4)))); Pc,Ac,Sc=polar(c,R*2.**-k,R,k,12,sub); add(Pc,Ac,Sc,lambda x: w0(x)*g(x))
    return np.array(P),np.array(A),np.array(S),np.array(W),len(list(I)),peaks
def norm(N,om,**kw):
    P,A,S,W,nI,peaks=build(N,om,**kw); d=P[:,None,:]-P[None,:,:]; r2=(d**2).sum(-1); np.fill_diagonal(r2,1.); K=om(d[...,0],d[...,1],r2); np.fill_diagonal(K,0)
    size=np.sqrt(A); close=np.argwhere((r2<(1.5*(size[:,None]+size[None,:]))**2)&~np.eye(len(A),dtype=bool))
    for a,b in close:
        dd=S[a][:,None,:]-S[b][None,:,:]; rr=(dd**2).sum(-1); K[a,b]=np.mean(om(dd[...,0],dd[...,1],np.maximum(rr,1e-300)))
    M=K*np.sqrt(W[:,None]/W[None,:]*A[:,None]*A[None,:]); 
    v=np.random.default_rng(0).normal(size=len(A))+0j
    for _ in range(200): u=M@v; v=M.conj().T@u; s=np.sqrt(np.linalg.norm(v)); v/=np.linalg.norm(v)
    # sparse operator: concentric squares of side 2^{3-i} around 0 as averages over |x|_inf<=4*2^{-i}
    B=[]; 
    for i in peaks:
        ins=(np.abs(P).max(1)<=4*2.**-i); B.append(ins)
    f=np.where(np.hypot(P[:,0],P[:,1])<1,1/W,0); g=sum((f*A*b).sum()/(64*4.**-i)*b for i,b in zip(peaks,B)); AS=np.sqrt((g**2*W*A).sum()/(f**2*W*A).sum())
    b=[np.array([np.hypot(*(p-c))<.1*2.**-i for p in P]) for i,c in peaks.items()]
    ch=max(((W*A)[np.abs(P).max(1)<=2*2.**-i].sum()/(16*4.**-i))*((A/W)[np.abs(P).max(1)<=2*2.**-i].sum()/(16*4.**-i)) for i in peaks)
    return s,AS,ch,len(A),nI
R1=lambda x,y,r2: x/r2**1.5+0j                      # kernel of R_1: common zeros +-e_2
CA=lambda x,y,r2: x**2*(x+1j*y)/r2**2.5             # cos^2(phi) e^{i phi}: common zeros +-e_2
EI=lambda x,y,r2: (x+1j*y)/r2**1.5                  # e^{i phi}: no zero
EV=lambda x,y,r2: x*y/r2**2+0j                      # even kernel, zeros +-e_1,+-e_2
if __name__=="__main__":
    print("   N  cells  peaks | ||T||/N for R_1, cos^2 e^{i phi}, x1x2/|x|^4 | e^{i phi} (no zero)/N | ||A_S||/N^2 >= | [w]/N^3 >=")
    for N in [int(a) for a in sys.argv[1:]] or [10,12,16,20,24]:
        t=time.time(); out=[norm(N,om) for om in (R1,CA,EV,EI)]; s=[o[0]/N for o in out]
        print("%4d %6d %5d | %7.2f %7.2f %7.2f | %8.2f | %6.3f | %7.3f  (%.0f s)"%(N,out[0][3],out[0][4],s[0],s[1],s[2],s[3],out[0][1]/N**2,out[0][2]/N**3,time.time()-t),flush=True)
