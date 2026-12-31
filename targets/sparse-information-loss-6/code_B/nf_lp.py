# Curated by Paata Ivanisvili
# n = 2: linear programme for a certificate with null forms of first and second order (Phi, Psi, a, b, g), without the relation for S = -d_t Q.
# Relaxed data (t = P = 1): B = [[1-T,p],[p^T,dm Id-D]] >= 0, kap = -T-tr D in [0,kmax], optionally kap(1-T) >= ck|p|^2.  Functions |F|^d chi(P/|F|), chi polynomial.
import numpy as np, sys
from scipy.optimize import linprog
def polyops(K,d):          # matrices acting on coefficient vectors (columns = basis c^k): value at c via Vandermonde
    return None
def Pop(co,d):             # chi -> d c chi + (1-c^2) chi'
    n=len(co); out=np.zeros(n+1); k=np.arange(n)
    out[1:]+=d*co; der=k[1:]*co[1:]
    if n>1: out[:n-1]+=der; out[2:n+1]-=der
    return out
def Rop(co,d):             # chi -> d chi - c chi'
    return (d-np.arange(len(co)))*co
class Fam:                 # family of functions r^d c^k, k = 0..K; returns arrays (npts,K+1) of the function and derivatives at r = 1
    def __init__(s,K,d): s.K=K; s.d=d; s.B=[np.eye(K+1)[k] for k in range(K+1)]
    def ev(s,L,c): return np.stack([np.polynomial.polynomial.polyval(c,co) for co in L],1)
    def all(s,c,st):
        d=s.d; X=s.ev(s.B,c); P=[Pop(b,d) for b in s.B]; R=[Rop(b,d) for b in s.B]; XP=s.ev(P,c); Rv=s.ev(R,c); e=lambda v:v[:,None]
        XPP=s.ev([Pop(b,d-1) for b in P],c); XPR=e(st)*s.ev([Rop(b,d-1) for b in P],c); XRR=Rv+e(st**2)*s.ev([Rop(b,d-2) for b in R],c)
        return dict(X=X,P=XP,R=e(st)*Rv,Ro=Rv,PP=XPP,PR=XPR,RR=XRR)
def feats(X,q,K,parts='PsabG'):
    T,d1,d2,ang,px,py,th=X.T; c=np.cos(th); st=np.sin(th); ca,sa=np.cos(ang),np.sin(ang); e=lambda v:v[:,None]
    D11=d1*ca*ca+d2*sa*sa; D22=d1*sa*sa+d2*ca*ca; D12=(d1-d2)*ca*sa; tr=d1+d2; det=d1*d2; kap=-T-tr
    # true derivatives divided by P = c:  P_t = cT, pi = c p, D = cD, Q = c kap ; I/c = kap Phi_P + c*(quadratic) + c^2*(cubic)
    F=Fam(K,q).all(c,st); A=F['PP']+F['RR']; B=F['PP']+F['Ro']; q11=px*px-D11*T; q22=py*py-D22*T; e1=py*D12-px*D22
    out=[F['P']*e(kap)+e(c)*(A*e(q11)+B*e(q22)+F['PR']*e(e1))]
    G=Fam(K,q-2).all(c,st); out.append(e(c)*(e(st)*G['P']*e(e1)-(2*G['X']+e(st)*G['R'])*e(det)))
    L1=D11*px+D12*py-tr*px; L2=D12*px+D22*py-tr*py; pp=px*px+py*py; Dp1=D11*px+D12*py; Dp2=D12*px+D22*py
    # scalar a: alpha = a Id
    def scal(H): # returns d_t, d_1, d_2 of a scalar function H(P,rho) (divided by c)
        return H['P']*e(T)+H['R']*e(px), H['P']*e(px)+H['R']*e(D11), H['P']*e(py)+H['R']*e(D12)
    a=Fam(K,q-2).all(c,st); at,a1,a2=scal(a)
    # sum_k d_k a (pi_k trD - (D pi)_k) + sum_i d_i a (trD pi_i-(D pi)_i) = -2 grad a . L
    out.append(e(c)*2*a['X']*e(2*det)+e(c*c)*(at*e(2*det)+2*(a1*e(L1)+a2*e(L2))))
    b=Fam(K,q-4).all(c,st); bt,b1,b2=scal(b); rh=st
    # alpha_ij = b V_i V_j, V = rho e1.  d_t alpha_ij N_ij = det * d_t(b rho^2) ; d_t(rho^2) = 2 rho pi_1
    Nt=bt*e(rh**2*det)+b['X']*e(2*rh*px*det)
    # d_k alpha_ij = (d_k b) rho^2 delta_i1 delta_j1 + b rho (D_ik delta_j1 + delta_i1 D_jk)
    # term1 = sum_ijk d_k alpha_ij (pi_k D_ij - D_ik pi_j)
    DD=[[D11,D12],[D12,D22]]; pi=[px,py]; db=[b1,b2]
    t1=0; t2=0
    for k in range(2):
        for i in range(2):
            for j in range(2):
                co=pi[k]*DD[i][j]-DD[i][k]*pi[j]; w=0.
                if i==0 and j==0: t1=t1+db[k]*e(rh**2*co)
                w=rh*((DD[i][k] if j==0 else 0.)+(DD[j][k] if i==0 else 0.)); t1=t1+b['X']*e(w*co)
    Dp=[Dp1,Dp2]
    for i in range(2):
        for j in range(2):
            co=tr*pi[j]-Dp[j]
            if i==0 and j==0: t2=t2+db[i]*e(rh**2*co)
            w=rh*((DD[i][i] if j==0 else 0.)+(DD[j][i] if i==0 else 0.)); t2=t2+b['X']*e(w*co)
    out.append(e(c)*2*b['X']*e(rh**2*det)+e(c*c)*(Nt-t1-t2))
    g=Fam(K,q-3).all(c,st); gt,g1,g2=scal(g); dg=[g1,g2]; LL=[L1,L2]
    s1=gt*e(rh*L1)+g['X']*e(px*L1+py*L2); s2=0; s3=0
    for i in range(2):
        for k in range(2):
            co=-pi[k]*pi[i]+DD[i][k]*T
            if i==0: s2=s2+dg[k]*e(rh*co)
            s2=s2+g['X']*e(DD[i][k]*co)
    s3=(dg[0]*e(rh)+g['X']*e(tr))*e(pp-tr*T)
    out.append(e(c)*2*g['X']*e(rh*L1)+e(c*c)*(s1-s2-s3))
    size=kap+c*(T*T+pp+d1*d1+d2*d2)+1e-300
    if q==0:      # extra column: log|F|
        lP=c; lPP=1-2*c*c; lPR=-2*c*st; lRR=1-2*st*st; out.append((lP*kap+c*((lPP+lRR)*q11+(lPP+1.)*q22+lPR*e1))[:,None])
    return np.concatenate(out,1)/size[:,None]
class Data:
    def __init__(s,dm=1.,kmax=2.,ck=0.,seed=0,z0=1.): s.dm=dm; s.kmax=kmax; s.ck=ck; s.z0=z0; s.rng=np.random.default_rng(seed)
    def make(s,Y):  # Y = (d1,d2,ang,kap,om,phi,th) -> data;  p = om (1-T)^{1/2}(dm-D)^{1/2}(cos phi, sin phi) in the eigenframe of D
        d1,d2,ang,kap,om,ph,th=Y.T; d1=np.minimum(d1,s.dm); d2=np.minimum(d2,s.dm); kap=np.clip(kap,0,s.kmax); T=-kap-d1-d2; ok=T<=s.z0; z=np.maximum(s.z0-T,0); om=np.clip(om,0,1); th=np.clip(th,1e-6,np.pi/2-1e-6)
        u=om*np.sqrt(z*(s.dm-d1))*np.cos(ph); v=om*np.sqrt(z*(s.dm-d2))*np.sin(ph)
        if s.ck>0: n2=u*u+v*v; f=np.minimum(1,np.sqrt(kap*z/s.ck/np.maximum(n2,1e-300))); u=u*f; v=v*f
        ca,sa=np.cos(ang),np.sin(ang); return np.stack([T,d1,d2,ang,ca*u-sa*v,sa*u+ca*v,th],1),ok
    def sample(s,N):
        r=s.rng; sc=10**r.uniform(-2.5,0,N); small=r.random(N)<.35
        d1=np.where(small,r.normal(size=N)*sc,s.dm-10**r.uniform(-3,.8,N)); d2=np.where(small,r.normal(size=N)*sc,s.dm-10**r.uniform(-3,.8,N))
        kap=np.where(small,np.abs(r.normal(size=N))*sc**r.choice([1,2,3],N),s.kmax*r.random(N)**r.choice([1,3,6],N)); kap=np.where(r.random(N)<.25,0,kap); kap=np.where(r.random(N)<.1,s.kmax,kap)
        om=np.where(small,np.abs(r.normal(size=N))*sc,r.random(N)**.5); om=np.where(r.random(N)<.2,1.,om)
        th=np.where(r.random(N)<.5,r.uniform(0,np.pi/2,N),np.where(r.random(N)<.5,np.pi/2-10**r.uniform(-4,0,N),10**r.uniform(-3,0,N)))
        return np.stack([d1,d2,r.uniform(0,np.pi,N),kap,om,r.uniform(0,2*np.pi,N),th],1)
    def search(s,x,q,K,N,moves,keep=500):
        r=s.rng; Y=s.sample(N); X,ok=s.make(Y); Y=Y[ok]; v=feats(X[ok],q,K)@x; o=np.argsort(v)[:keep]; Y=Y[o]; v=v[o]; st=np.ones(len(Y))
        for _ in range(moves):
            Z=Y.copy(); m=r.random(Y.shape)<.4; n=lambda:r.normal(size=len(Y))
            for j in (0,1): Z[:,j]+=n()*(.12*np.abs(Y[:,j])+.02*(s.dm-Y[:,j])+.003)*st*m[:,j]
            Z[:,2]+=n()*.3*st*m[:,2]; Z[:,3]+=n()*(.15*Y[:,3]+.003)*st*m[:,3]; Z[:,4]+=n()*(.15*Y[:,4]+.003)*st*m[:,4]; Z[:,5]+=n()*.3*st*m[:,5]; Z[:,6]+=n()*.1*st*(np.pi/2-np.minimum(Y[:,6],np.pi/2)+.01)*m[:,6]
            Z[:,3]=np.where(r.random(len(Y))<.03,0,Z[:,3]); X2,ok=s.make(Z); v2=np.where(ok,feats(X2,q,K)@x,9e9); b=v2<v; Y[b]=Z[b]; v[b]=v2[b]; st=np.where(b,np.minimum(2,st*1.2),np.maximum(.01,st*.9))
        o=np.argsort(v); X,ok=s.make(Y[o]); return X,v[o]
def run(q,K,dm,kmax,ck,rounds,cb,seed=0,verbose=True,N=20000,moves=50,mask=None,z0=1.):
    D=Data(dm,kmax,ck,seed,z0); nv=5*(K+1)+(q==0); x=np.zeros(nv); x[0]=1.; x[-1]=1.*(q==0); rows=[]
    ub=np.full(nv,cb)
    if mask is not None:
        for j in range(5):
            if not mask[j]: ub[j*(K+1):(j+1)*(K+1)]=0
    for it in range(rounds):
        X,v=D.search(x,q,K,N,moves); R=feats(X[:150],q,K); rows.append(R); Rr=np.vstack(rows)
        A=np.hstack([-Rr,np.ones((len(Rr),1))]); res=linprog(np.concatenate([np.zeros(nv),[-1.]]),A_ub=A,b_ub=np.zeros(len(A)),bounds=[(-u,u) for u in ub]+[(-50,50)],method='highs')
        if res.x is None: print(res.message); break
        x=res.x[:nv]
        if verbose and (it%10==0 or it==rounds-1): print('it',it,'eps %.4f'%res.x[-1],'worst before %.4f'%v[0],flush=True)
        if res.x[-1]<1e-7: break
    X,v=D.search(x,q,K,60000,150); print('z0 %.2f'%z0,'q %.2f K %d dm %.2f kmax %.2f ck %.2f: LP eps %.4f, final check worst %.4f at'%(q,K,dm,kmax,ck,res.x[-1],v[0]),np.round(X[0],4),flush=True)
    return x,res.x[-1],v[0]
if __name__=='__main__':
    q=float(sys.argv[1]); K=int(sys.argv[2]); dm=float(sys.argv[3]); kmax=float(sys.argv[4]); ck=float(sys.argv[5]); rounds=int(sys.argv[6]); cb=float(sys.argv[7]); z0=float(sys.argv[8]) if len(sys.argv)>8 else 1.
    x,e,w=run(q,K,dm,kmax,ck,rounds,cb,z0=z0,verbose=len(sys.argv)<=9); np.set_printoptions(precision=4,suppress=True,linewidth=170); print(x[:5*(K+1)].reshape(5,-1),x[5*(K+1):]); np.save('/tmp/nf_%g_%d_%g_%g_%g.npy'%(q,K,dm,kmax,ck),x)
