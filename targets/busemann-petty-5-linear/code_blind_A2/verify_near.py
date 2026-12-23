# Curated by Paata Ivanisvili
# Rigorous verification of the certificate near the ball (one set of multipliers for 1<=c<=c0, 1<=w0<=wm); Section 3.5 of the report.
# U = g'Ag + (b-1)d'g + be (b-1)^2 + l1(rho^(n-1)-1) + l2(b-1) + l3(rho^(n+2)-1) + l4(rho^n-1) + sum (n-1)k_j (t_j-rho)_+/rho - S D + Ym (Y)_+ ,  sigma=S, ga=0
import sys, json, time
import numpy as np
from fractions import Fraction as Fr
from ival import I, A, H, iv, dn, up
import verify as V
def build(x):       # exact data: B=N^T C N, l2 from the condition of first order
    n,pw=x['n'],x['pw']; m=len(pw); N=x['N']; C=[[Fr(z) for z in r] for r in x['C']]; C=[[(C[i][j]+C[j][i])/2 for j in range(m-1)] for i in range(m-1)]; x['C']=C
    x['Bint']=[[sum(N[a][i]*C[a][b]*N[b][j] for a in range(m-1) for b in range(m-1)) for j in range(m)] for i in range(m)]; assert all(sum(N[a][i]*pw[i] for i in range(m))==0 for a in range(m-1))
    l=[Fr(z) for z in x['l']]; l[1]=(n-1)*l[0]+(n+2)*l[2]+n*l[3]; x['l']=l; assert l[2]>=0 and l[3]>=0 and all(k>=0 for k in x['k']) and max(x['ts'])<1; x['ga']=0; return x
def Un(x,rho,D,c,on,r):
    n,pw=x['n'],x['pw']; m=len(pw); ir=rho.inv(); b=c*(1.-D)*ir; b1=b-1.; P={}
    def p_(q):
        if q not in P: P[q]=rho.powi(q)
        return P[q]
    g=[p_(q)-1. for q in pw]; U=b1.sq()*iv(x['be'])
    for i in range(m):
        row=b1*iv(x['d'][i])
        for j in range(i,m): row=row+g[j]*iv((Fr(x['A'][i][j])/2+Fr(x['A'][j][i])/2)*(1 if i==j else 2))
        U=U+row*g[i]
    l=x['l']; U=U+(p_(n-1)-1.)*iv(l[0])+b1*iv(l[1])+(p_(n+2)-1.)*iv(l[2])+(p_(n)-1.)*iv(l[3]); Y=None
    for i in range(m):
        for j in range(i,m):
            q=pw[i]+pw[j]; co=iv(x['Bint'][i][j]*pw[i]*pw[j]*(1 if i==j else 2)); t=p_(q)*co if q else type(rho)(co); Y=t if Y is None else Y+t
    for tj,kj,o in zip(x['ts'],x['k'],on):
        if o is None: continue
        k_=I(o)*iv(kj); Y=Y-A(k_); U=U+((-rho)+iv(tj))*ir*(k_*float(n-1))
    S=None
    for i in range(m): t=p_(pw[i])*(iv(x['e'][i])*float(pw[i])); S=t if S is None else S+t
    return U-b*S*D+(rho.sq()*iv(1/(r*r))-1.)*Y.pos()
def laurent(x,r):   # u(rho)=U(rho,0,1) for rho>max t_j, as an exact Laurent polynomial {power:coefficient}
    n,pw=x['n'],x['pw']; m=len(pw); mul=lambda a,b:(lambda d:[d.__setitem__(i+j,d.get(i+j,0)+u*v) for i,u in a.items() for j,v in b.items()] and d)({}); 
    def add(a,b,s=1):
        d=dict(a)
        for i,v in b.items(): d[i]=d.get(i,0)+s*v
        return d
    g=[{q:Fr(1),0:Fr(-1)} for q in pw]; b1={-1:Fr(1),0:Fr(-1)}; U=mul({0:Fr(x['be'])},mul(b1,b1))
    for i in range(m):
        U=add(U,mul(mul(b1,g[i]),{0:Fr(x['d'][i])}))
        for j in range(m): U=add(U,mul(mul(g[i],g[j]),{0:Fr(x['A'][i][j])/2+Fr(x['A'][j][i])/2}))
    l=x['l']
    for q,z in ((n-1,l[0]),(-1,l[1]),(n+2,l[2]),(n,l[3])): U=add(U,{q:z,0:-z})
    Y={}
    for i in range(m):
        for j in range(m): Y=add(Y,{pw[i]+pw[j]:x['Bint'][i][j]*pw[i]*pw[j]})
    return add(U,mul({2:1/(r*r),0:Fr(-1)},Y))
def spos(x,r,R):      # S/b = sum e_i q_i rho^{q_i} > 0 on [r,R]  (sigma=S has to be >=0)
    e=np.linspace(float(dn(float(r))),float(up(float(R))),4001); s=None; rh=I(e[:-1],e[1:])
    for q,z in zip(x['pw'],x['e']): t=V.powi(rh,q)*iv(z)*float(q); s=t if s is None else s+t
    return bool(np.all(s.lo>0))
def verify_near(x,x0=0.03,D0=0.01,verbose=True):
    x=build(x); n=x['n']; ok,msg=V.matrices(x)
    if not ok: return False,msg
    E=Fr(1,10**9); c0,wm=Fr(x['c0']),Fr(x['wm']); v2=min(c0**n,Fr(float(up(float(wm)**(1/3))))+E); assert v2**3>=wm or v2==c0**n
    r=V.rlo(n,Fr(1),v2,Fr(1)); R=V.Rhi(n,c0,Fr(1),wm); ts=np.array(x['ts']); 
    if not spos(x,r,R): return False,'S'
    assert ts.max()<1-x0
    u=laurent(x,r); assert sum(u.values())==0 and sum(p*c for p,c in u.items())==0        # U(1,0,1)=0 and U_rho(1,0,1)=0, exactly
    # Taylor formula at (1,0,1): U = -a D + l2 eta + (1/2) z'H(xi)z, z=(rho-1, D, eta=c-1); hull of the Hessian over the neighbourhood
    n0=(1200,6,3); er,eD,ec=np.linspace(1-x0,1+x0,n0[0]+1),np.linspace(0,D0,n0[1]+1),np.linspace(1.,float(up(float(c0))),n0[2]+1); ia,ib,ic=[z.ravel() for z in np.meshgrid(*[np.arange(k) for k in n0],indexing='ij')]
    G=Un(x,H(I(er[ia],er[ia+1]),{0:iv(1.)}),H(I(eD[ib],eD[ib+1]),{1:iv(1.)}),H(I(ec[ic],ec[ic+1]),{2:iv(1.)}),[None]*len(ts),r); g0=Un(x,H(I(1.),{0:iv(1.)}),H(I(0.),{1:iv(1.)}),H(I(1.),{2:iv(1.)}),[None]*len(ts),r)
    ab=lambda k:float(np.max(np.maximum(np.abs(G.h[k].lo),np.abs(G.h[k].hi)))); Hxx=float(np.max(G.h[(0,0)].hi)); a=-float(g0.g[1].hi); l2=float(g0.g[2].hi); eta=float(up(float(c0-1)))
    S1,S2,S3,S4,S5=ab((0,2)),ab((0,1)),ab((1,1)),ab((1,2)),max(0.,float(np.max(G.h[(2,2)].hi)))
    if not(Hxx<0 and a>0 and l2<0): return False,'signs Hxx %.3f a %.4f l2 %.4f'%(Hxx,a,l2)
    # |H_xe x e|<=th1 x^2/2+S1^2 e^2/(2 th1), |H_xD x D|<=th2 x^2/2+S2^2 D^2/(2 th2), th1+th2<-Hxx
    good=False
    for f in np.linspace(.05,.94,60):
        th1,th2=-Hxx*f,-Hxx*(.99-f); q1=l2+(S1*S1*eta/th1+S5*eta+S4*D0)/2; q2=-a+(S2*S2*D0/th2+S3*D0+S4*eta)/2
        if q1<-1e-6 and q2<-1e-6: good=True; break
    if not good: return False,'Taylor: Hxx %.3f a %.4f l2 %.4f S %s'%(Hxx,a,l2,np.round([S1,S2,S3,S4,S5],2))
    ok,msg=rest(x,r,R,1.,float(up(float(c0))),x0,D0); return ok,msg+', r %.4f R %.4f'%(float(r),float(R))
def rest(x,r,R,ca,cb,x0,D0,maxcells=600000):
    """U<0 on the part of the domain outside |rho-1|<=x0, D<=D0, for ca<=c<=cb"""
    n=x['n']; ts=np.array(x['ts']); cI=I(ca,cb)
    # the rest of the domain
    rf,Rf=float(dn(float(r))),float(up(float(R))); br=np.unique(np.concatenate([np.linspace(rf,Rf,60),rf+(Rf-rf)*2.**-np.arange(6,24),ts[(ts>rf)&(ts<Rf)],[1-x0,1+x0] if x0>0 else [1.]])); bD=np.unique(np.concatenate([np.linspace(0,float(up(1-rf/Rf)),30),[D0] if D0>0 else []]))
    a,b_=np.meshgrid(np.arange(len(br)-1),np.arange(len(bD)-1),indexing='ij'); a,b_=a.ravel(),b_.ravel(); X=np.stack([br[a],br[a+1],bD[b_],bD[b_+1]],1); r2=iv(r*r); RR=iv(R*R)-r2; tot=0; 
    for dep in range(26):
        p1,p2,D1=I(X[:,0]),I(X[:,1]),I(X[:,2]); h1=p1/(1.-D1); z=h1*p1-r2; q=(p2.sq()-r2)*RR; out=(h1.lo>Rf)|((z.lo>0)&(z.sq().lo>q.hi))|((X[:,0]>=1-x0)&(X[:,1]<=1+x0)&(X[:,3]<=D0)&(x0>0)); X=X[~out]
        if len(X)==0: break
        tot+=len(X); one=np.ones(len(X)); on=[(X[:,1]<=t)*1. for t in ts]
        G=Un(x,A(I(X[:,0],X[:,1]),{0:iv(1.)}),A(I(X[:,2],X[:,3]),{1:iv(1.)}),A(cI,{2:iv(1.)}),on,r); md=G.d[1].hi<0; mc=G.d[2].hi<0
        m0=(X[:,0]+X[:,1])/2; m1=np.where(md,X[:,2],(X[:,2]+X[:,3])/2); m2=np.where(mc,ca,(ca+cb)/2); rad=[up(np.maximum(m0-X[:,0],X[:,1]-m0)),np.where(md,0,up(np.maximum(m1-X[:,2],X[:,3]-m1))),np.where(mc,0,up(np.maximum(m2-cI.lo,cI.hi-m2)))]
        val=Un(x,A(I(m0)),A(I(m1)),A(I(m2)),on,r).v.hi; mg=lambda k:up(np.maximum(np.abs(G.d[k].lo),np.abs(G.d[k].hi))); c_=[up(mg(k)*rad[k]) for k in range(3)]; bound=np.minimum(up(up(up(val+c_[0])+c_[1])+c_[2]),G.v.hi); bad=~(bound<0); X=X[bad]
        if len(X)==0: break
        if len(X)>maxcells: return False,'too many cells, e.g. '+str(X[0])
        k0,k1=c_[0][bad]>.5*c_[1][bad],c_[1][bad]>.5*c_[0][bad]
        def split(Z,a):
            m_=(Z[:,2*a]+Z[:,2*a+1])/2; P_,Q_=Z.copy(),Z.copy(); P_[:,2*a+1]=m_; Q_[:,2*a]=m_; return np.concatenate([P_,Q_])
        X=np.concatenate([split(X[k0&~k1],0),split(X[k1&~k0],1),split(split(X[k0&k1],0),1),split(X[~k0&~k1],0)])
    return len(X)==0,('cells %d'%tot if len(X)==0 else 'open cells %d, e.g. %s'%(len(X),X[0]))
def verify_strip(x,c1,frac=.02,verbose=False):
    """the same type of certificate for c1<=c<=c0 (c1>1), 1<=w0<=wm: U<0 on the whole domain; the c-interval is divided adaptively"""
    x=build(x); n=x['n']; ok,msg=V.matrices(x)
    if not ok: return False,msg
    E=Fr(1,10**9); c0,wm=Fr(x['c0'])+E,Fr(x['wm'])+E; v2=min(c0**n,Fr(float(up(float(wm)**(1/3))))+E); assert v2**3>=wm or v2==c0**n
    r=V.rlo(n,Fr(1),v2,Fr(1)); R=V.Rhi(n,c0,Fr(1),wm)
    if not spos(x,r,R): return False,'S'
    a=float(Fr(c1)-E); end=float(up(float(c0))); k=0; tot=0
    while a<end:
        st=frac*(a-1)
        while True:
            b=min(end,a+st); ok,msg=rest(x,r,R,a,b,0,0,maxcells=60000)
            if ok: break
            st/=2
            if st<1e-4*(a-1): return False,'c near %.6f: %s'%(a,msg)
        a=b; k+=1; tot+=int(msg.split()[1])
    return True,'c-intervals %d, cells %d'%(k,tot)
if __name__=='__main__':
    # python3 verify_near.py corner.json strips.json
    t0=time.time(); x=json.loads(open(sys.argv[1]).read()); print('corner 1<=c<=%s, w0<=%s:'%(x['c0'],x['wm']),verify_near(x,x['x0'],x['D0']),'time %.0f s'%(time.time()-t0),flush=True)
    for z in open(sys.argv[2]):
        t0=time.time(); x=json.loads(z); print('strip %s<=c<=%s, w0<=%s:'%(x['c1'],x['c0'],x['wm']),verify_strip(x,x['c1']),'time %.0f s'%(time.time()-t0),flush=True)
