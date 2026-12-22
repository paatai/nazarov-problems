# Curated by Paata Ivanisvili
# exact linear relaxation for solutions of h|K cap u^perp|=pi with the full symmetry of the icosahedron / the cube, in the variables g=1/rho at mesh points
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack
cls=sys.argv[1]; n=int(sys.argv[2]); Mr=int(sys.argv[3])
if cls=='I': import icobasis as B
else: import octbasis as B
Gp=np.array(B.group());A5,A3,A2=B.p5,B.p3,B.p2
FULL=np.vstack([Gp,-Gp])
T=np.array([A5,A3,A2]);Tinv=np.linalg.inv(T)
def bary(X):
    """barycentric coordinates (c5,c3,c2)>=0 of the image of X in the fundamental triangle"""
    Y=np.einsum('gij,kj->gki',FULL,X)          # images
    c=Y@Tinv
    m=c.min(2);i=m.argmax(0)
    out=c[i,np.arange(len(X))]
    assert m.max(0).min()>-1e-9
    return np.maximum(out,0)
# rays from A2 to the points e_m on the edge A5-A3; include the rays on which the circles perpendicular to the axes run
def circle(v,M,off=.5):
    v=v/np.linalg.norm(v);a=np.cross(v,[.3,.5,.81]);a/=np.linalg.norm(a);b=np.cross(v,a)
    t=(np.arange(M)+off)*np.pi/M
    return np.outer(np.cos(t),a)+np.outer(np.sin(t),b)
par=set()
for p in (A5,A3,A2):
    c=bary(circle(p,4000));s=c[:,0]+c[:,1]
    q=c[s>1e-3,1]/s[s>1e-3]
    h,e=np.histogram(q,bins=2000,range=(0,1))
    for i in np.where(h>200)[0]: par.add(round(float(np.median(q[(q>=e[i])&(q<=e[i+1])])),9))
par=sorted(par|{0.,1.})
# merge near duplicates
pp=[par[0]]
for x in par[1:]:
    if x-pp[-1]>1e-3: pp.append(x)
em=[]
for a,b in zip(pp[:-1],pp[1:]):
    k=max(1,round((b-a)*Mr));em+=[a+(b-a)*i/k for i in range(k)]
em=np.array(em+[1.]);M_=len(em)-1
print('class',cls,'special rays at',np.round(pp,5),'rays',M_+1,'n',n)
# nodes: index 0 = A2 ; (m,l), l=1..n
def idx(m,l): return np.where(l==0,0,1+m*n+(l-1))
N=1+(M_+1)*n
V=np.zeros((N,3));V[0]=A2
for m in range(M_+1):
    e=(1-em[m])*A5+em[m]*A3
    for l in range(1,n+1): V[1+m*n+l-1]=(1-l/n)*A2+(l/n)*e
nv=np.linalg.norm(V,axis=1);U=V/nv[:,None]
def interp(X):
    """rows of the upper bound g(X)<=sum w g(V_node) (piecewise linear interpolation, homogeneous of degree 1)"""
    c=bary(X);s=c.sum(1);lam=(c[:,0]+c[:,1])/s;q=np.where(c[:,0]+c[:,1]>1e-13,c[:,1]/np.maximum(c[:,0]+c[:,1],1e-300),0.)
    m=np.clip(np.searchsorted(em,q,side='right')-1,0,M_-1);L_=lam*n;l=np.clip(np.floor(L_).astype(int),0,n-1)
    tau=(q-em[m])/(em[m+1]-em[m])               # position between rays
    # planar coordinates: point = (1-lam)A2+lam*((1-tau)e_m+tau e_{m+1})
    a=lam*(1-tau)*n;b=lam*tau*n                  # x = A2 + a*(e_m-A2)/n + b*(e_{m+1}-A2)/n ; a+b in [l,l+1]
    f=L_-l
    # quadrilateral (m,l),(m+1,l),(m,l+1),(m+1,l+1), split along (m,l)-(m+1,l+1): b vs f
    R=[];C=[];D=[];k=np.arange(len(X))
    # coordinates in the trapezoid: use nodes P0=(m,l),P1=(m+1,l),P2=(m,l+1),P3=(m+1,l+1); solve barycentric in the triangle
    # in (a,b): P0=(l,0),P1=(0,l),P2=(l+1,0),P3=(0,l+1)
    # triangle A: P0,P1,P3 ; triangle B: P0,P2,P3
    # line P0-P3: from (l,0) to (0,l+1): b=(l+1)*(l-a)/l  (l>0)
    onB=(b*np.maximum(l,0)>=0)&(((l-a)*(l+1)-b*l)<=1e-12)
    w0=np.zeros(len(X));w1=np.zeros(len(X));w2=np.zeros(len(X));w3=np.zeros(len(X))
    # triangle B: a=l w0+(l+1)w2, b=(l+1)w3, w0+w2+w3=1
    w3B=b/(l+1);w2B=a+b-l+0*a;w0B=1-w2B-w3B   # since a+b = l(w0)+ (l+1)(w2+w3) = l+ w2+w3
    w2B=(a+b-l)-w3B;w0B=1-(a+b-l)
    # triangle A: a=l w0, b=l w1+(l+1)w3, sum=1
    lA=np.maximum(l,1)
    w0A=a/lA;w3A=(a+b-l);w1A=1-w0A-w3A
    w0=np.where(onB,w0B,w0A);w2=np.where(onB,w2B,0);w3=np.where(onB,w3B,w3A);w1=np.where(onB,0,w1A)
    for w,mm,ll in ((w0,m,l),(w1,m+1,l),(w2,m,l+1),(w3,m+1,l+1)):
        R.append(k);C.append(idx(mm,ll));D.append(w*s)
    D=np.concatenate(D);assert D.min()>-1e-7,D.min()
    return csr_matrix((D,(np.concatenate(R),np.concatenate(C))),shape=(len(X),N))
MC=720
def avg_row(v): return np.asarray(interp(circle(v,MC)).mean(0)).ravel()
t0=time.time()
AV=np.array([avg_row(u) for u in U])                       # upper bound of R g at the node directions
chk=np.abs(AV@nv-1).max();print('interpolation of the ball: max |Rgbar-1| %.5f'%chk,'nodes',N,'time %.1f'%(time.time()-t0))
np.savez('/tmp/work/bp5i/mesh_%s.npz'%cls,V=V,AV=AV,em=em)

# ---------- constraints  A x <= b  in x = g(V_node)
N0=N;EXT=[];EXTSEQ={}
NEX=int(sys.argv[5]) if len(sys.argv)>5 else 4
for q in pp[1:-1]:
    m=int(np.argmin(abs(em-q)));w=U[1+m*n+n-1];L_=np.arccos(w@A2);tauv=w-(w@A2)*A2;tauv/=np.linalg.norm(tauv)
    for half in (np.pi/10,np.pi/6):
        if abs(L_-half)<1e-6: break
    else:
        half=np.pi/6;ids=[]
        for j in range(1,NEX+1):
            th=L_+(half-L_)*j/NEX;EXT.append(np.cos(th)*A2+np.sin(th)*tauv);ids.append((th,N+len(EXT)-1))
        EXTSEQ[m]=ids
if EXT:
    EX=np.array(EXT);IX=np.asarray(interp(EX).todense())
    V=np.vstack([V,EX]);U=np.vstack([U,EX]);nv=np.concatenate([nv,np.ones(len(EX))])
    AV=np.array([avg_row(u) for u in U]);N=len(V)
    AV=np.hstack([AV,np.zeros((N,N-N0))])
else: IX=None
S0=np.einsum('gij,kj->gki',FULL,U)
Cmax=np.max(np.einsum('gki,li->gkl',S0,U),axis=0)          # max over the group of <gU_k,U_l>
LAM=(0.97,1.0,1.03)
def pair_rows(pairs):
    A=[];b=[]
    for i,j in pairs:                                       # g(U_i) >= c (3/lam^2 - 2 Rg(U_j)/lam^3)
        for lam in LAM:
            r=-2*Cmax[i,j]*AV[j]/lam**3; r=r.copy(); r[i]-=1/nv[i]
            A.append(r);b.append(-3*Cmax[i,j]/lam**2)
    return A,b
def conv_rows():
    A=[];b=[]
    def tri(a,bb,c,tau):                                    # V_b=(1-tau)V_a+tau V_c -> g_b<=(1-tau)g_a+tau g_c
        assert np.abs((1-tau)*V[a]+tau*V[c]-V[bb]).max()<1e-9
        r=np.zeros(N);r[bb]+=1;r[a]-=1-tau;r[c]-=tau;A.append(r);b.append(0.)
    for m in range(M_+1):
        for l in range(1,n): tri(int(idx(m,l-1)),int(idx(m,l)),int(idx(m,l+1)),.5)
        for l in range(1,n+1):                              # rotation by pi about A2: midpoint of v and Rv is on the axis A2
            v=V[idx(m,l)];s=v@A2;r=np.zeros(N);r[0]+=s;r[idx(m,l)]-=1;A.append(r);b.append(0.)
    for l in range(1,n+1):
        for m in range(1,M_):
            tau=(em[m]-em[m-1])/(em[m+1]-em[m-1]);tri(int(idx(m-1,l)),int(idx(m,l)),int(idx(m+1,l)),tau)
    # projections to the other two axes and to the mirror planes
    for P,ip in ((A5,int(idx(0,n))),(A3,int(idx(M_,n)))):
        for k in range(N):
            r=np.zeros(N);r[ip]+=abs(V[k]@P);r[k]-=1;A.append(r);b.append(0.)
    return A,b
# node sequences on the circles perpendicular to the axes: list of (angle, node) over a period, cyclic
def ang(a,b): return np.arccos(np.clip(a@b,-1,1))
def seq_ray(m):
    th=[0.]+[ang(A2,U[idx(m,l)]) for l in range(1,n+1)];nd=[0]+[int(idx(m,l)) for l in range(1,n+1)]
    L_=th[-1]
    return th,nd,L_
def cyc_from_half(th,nd):
    """half period [0,L], reflection at both ends -> list over a full period 2L"""
    L_=th[-1];t2=th+[2*L_-x for x in th[-2:0:-1]];n2=nd+nd[-2:0:-1]
    return t2,n2,2*L_
seqs={}
if cls=='I':
    e0=[];n0=[]
    th,nd,L0=seq_ray(0);e0+=th;n0+=nd
    for m in range(1,M_+1): e0.append(L0+ang(A5,U[idx(m,n)]));n0.append(int(idx(m,n)))
    L1=e0[-1]
    for l in range(n-1,-1,-1): e0.append(L1+ang(A3,U[idx(M_,l)]));n0.append(int(idx(M_,l)))
    seqs['2']=cyc_from_half(e0,n0)
    for q in pp[1:-1]:
        m=int(np.argmin(abs(em-q)));th,nd,L_=seq_ray(m)
        if m in EXTSEQ:
            th=th+[a for a,_ in EXTSEQ[m]];nd=nd+[b for _,b in EXTSEQ[m]];L_=th[-1]
        nm='5' if abs(L_-np.pi/10)<1e-6 else ('3' if abs(L_-np.pi/6)<1e-6 else '?')
        seqs[nm]=cyc_from_half(th,nd)
else:
    # O: circle perp A4: A2 -> A4 -> A2 (ray 0); perp A3: special ray; perp A2: A2 -> A3 -> A4 (ray M, edge)
    th,nd,L_=seq_ray(0);seqs['5']=cyc_from_half(th,nd)
    m=int(np.argmin(abs(em-pp[1])));th,nd,L_=seq_ray(m)
    if m in EXTSEQ:
        th=th+[a for a,_ in EXTSEQ[m]];nd=nd+[b for _,b in EXTSEQ[m]];L_=th[-1]
    seqs['3']=cyc_from_half(th,nd)
    th,nd,L0=seq_ray(M_);e0=list(th);n0=list(nd)
    for m in range(M_-1,-1,-1): e0.append(L0+ang(A3,U[idx(m,n)]));n0.append(int(idx(m,n)))
    seqs['2']=cyc_from_half(e0,n0)
AX={'5':int(idx(0,n)),'3':int(idx(M_,n)),'2':0}
for k,(t,nd,Pn) in seqs.items(): print('circle',k,'period',round(np.degrees(Pn),3),'points',len(nd),'number of periods',2*np.pi/Pn)
def axis_rows(lo,hi):
    """g(P) <= R(g^-2)(P) <= linear, with the secant of x^-2 and g >= extrapolated chords"""
    A=[];b=[]
    for k,(t,nd,Pn) in seqs.items():
        K_=len(nd);r=np.zeros(N);c0=0.
        T_=lambda i: t[i%K_]+Pn*(i//K_)
        for i in range(K_):
            h=T_(i+1)-T_(i);a_=nd[i%K_];c_=nd[(i+1)%K_];p_=nd[(i-1)%K_];q_=nd[(i+2)%K_]
            l_=min(lo[a_],lo[c_])-.15*h*h;u_=max(hi[a_],hi[c_])/np.cos(h/2)
            be=(l_**-2-u_**-2)/(u_-l_);al=l_**-2+be*l_
            c0+=al*h
            # first half: extrapolation through i-1,i ; second half: through i+1,i+2 ; values on unit vectors: g(theta)=[g_{i-1} sin(t_i-th)+g_i sin(th-t_{i-1})]/sin(t_i-t_{i-1})
            H=h/2;d=T_(i)-T_(i-1)
            I_i=(np.cos(d)-np.cos(d+H))/np.sin(d); I_p=-(1-np.cos(H))/np.sin(d)
            r[a_]-=be*I_i/nv[a_];r[p_]-=be*I_p/nv[p_]
            d=T_(i+2)-T_(i+1)
            I_i=(np.cos(d)-np.cos(d+H))/np.sin(d); I_p=-(1-np.cos(H))/np.sin(d)
            r[c_]-=be*I_i/nv[c_];r[q_]-=be*I_p/nv[q_]
        r/=Pn;c0/=Pn
        # g(P) - r.x <= c0
        row=-r;row[AX[k]]+=1;A.append(row);b.append(c0)
    return A,b
lo=np.full(N,.858);hi=np.full(N,1.166)
Ac,bc=conv_rows()
if IX is not None:
    for j in range(N-N0):
        r=np.zeros(N);r[N0+j]=1;r[:N0]-=IX[j];Ac.append(r);bc.append(0.)
for k,(t,nd,Pn) in seqs.items():                            # convexity along the circles
    K_=len(nd);T_=lambda i: t[i%K_]+Pn*(i//K_)
    for i in range(K_):
        a_,b_,c_=nd[(i-1)%K_],nd[i],nd[(i+1)%K_];x=T_(i)-T_(i-1);y=T_(i+1)-T_(i)
        r=np.zeros(N);r[b_]+=1/nv[b_];r[a_]-=np.sin(y)/np.sin(x+y)/nv[a_];r[c_]-=np.sin(x)/np.sin(x+y)/nv[c_];Ac.append(r);bc.append(0.)
pairs=[(i,i) for i in range(N)]
nb=np.argsort(-Cmax,axis=1)
for i in range(N):
    for j in nb[i][1:(7 if n<=8 else 1)]: pairs.append((i,int(j)));pairs.append((int(j),i))
pairs=list(dict.fromkeys(pairs))
Ap,bp=pair_rows(pairs)
def lp(c,Aall,ball,lo,hi):
    r=linprog(c,A_ub=Aall,b_ub=ball,bounds=np.c_[lo*nv,hi*nv],method='highs')
    return r
import scipy
rounds=int(sys.argv[4]) if len(sys.argv)>4 else 6
for rd in range(rounds):
    Aa,ba=axis_rows(lo,hi)
    Aall=csr_matrix(np.array(Ac+Ap+Aa));ball=np.array(bc+bp+ba)
    t0=time.time();nl=lo.copy();nh=hi.copy();bad=0
    for i in range(N):
        c=np.zeros(N);c[i]=1/nv[i]
        r=lp(c,Aall,ball,lo,hi)
        if r.status==2: bad=1;break
        nl[i]=max(lo[i],r.fun)
        r=lp(-c,Aall,ball,lo,hi);nh[i]=min(hi[i],-r.fun)
    if bad: print('round',rd,'INFEASIBLE');break
    lo,hi=nl,nh
    print('round %d g range [%.4f,%.4f] ; at 5/4:[%.4f,%.4f] 3:[%.4f,%.4f] 2:[%.4f,%.4f] mean width %.4f time %.1f'%((rd,lo.min(),hi.max())+tuple(x for k in ('5','3','2') for x in (lo[AX[k]],hi[AX[k]]))+((hi-lo).mean(),time.time()-t0)),flush=True)
np.savez('/tmp/work/bp5i/box_%s.npz'%cls,lo=lo,hi=hi)
