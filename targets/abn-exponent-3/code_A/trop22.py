# Curated by Paata Ivanisvili
# tropical bounds for (2,2), units of pi, |S| = |Sigma| = 1, wanted value 1/2
import numpy as np, sys
def cells(ends,n0,far=200.,ratio=1.25):
    """cells refined at every point of ends (interval ends), graded; geometric outside"""
    E=sorted(ends); ed=[]
    for a,b in zip(E[:-1],E[1:]):
        m=max(6,int(n0*min(1,((b-a)/(E[-1]-E[0]))**.5))); th=np.linspace(0,np.pi,m+1); ed+=list(a+(b-a)*(1-np.cos(th))/2)[:-1]
    ed.append(E[-1]); R=[];L=[];w=(E[-1]-E[0])/n0**1.5; p=0
    while p<far: p+=w; w*=ratio; R.append(E[-1]+p); L.append(E[0]-p)
    return np.array(L[::-1]+ed+R)
def gen(ed):
    x=(ed[1:]+ed[:-1])/2; a=ed[:-1][None,:]; b=ed[1:][None,:]; X=x[:,None]
    with np.errstate(divide='ignore'): K=np.abs(1/(X-b)-1/(X-a))/np.pi
    np.fill_diagonal(K,0); q=4/(np.pi*(ed[1:]-ed[:-1])); return K,q
def setup(a1,h,a2,n0=60):
    H=a1+h+a2; ends=[0,a1,a1+h,H] if a2>0 else [0,a1]
    ed=cells(ends,n0); x=(ed[1:]+ed[:-1])/2; S=((x>0)&(x<a1))|((x>a1+h)&(x<H)); gap=(x>a1)&(x<a1+h); return ed,x,S,gap
def uP(K,q,S,rhs):
    """solve Lambda u = rhs on S, u given (0) outside"""
    I=np.where(S)[0]; A=np.diag(q[I])-K[np.ix_(I,I)]; return I,np.linalg.solve(A,rhs)
def stop(K,q,phi,h,act):
    """t = sup E[phi(X_T)-hT]: policy iteration, act = continuation set"""
    n=len(phi)
    for _ in range(200):
        t=phi.copy(); J=np.where(act)[0]
        if len(J):
            R=np.where(~act)[0]; t[J]=np.linalg.solve(np.diag(q[J])-K[np.ix_(J,J)],-h+K[np.ix_(J,R)] @ phi[R])
        bad=act&(t<phi-1e-12)
        if bad.any(): act=act&~bad; continue
        gain=-h+K @ t-q*t; add=(~act)&(gain>1e-9)
        if not add.any(): return t,act
        act=act|add
    return t,act
def ghost(Sg,x,K,q,h,ls,tol=1e-6):
    n=len(x); t=np.zeros(n); I=np.where(Sg)[0]; O=np.where(~Sg)[0]; Ai=np.linalg.inv(np.diag(q[I])-K[np.ix_(I,I)]); G1=Ai @ np.full(len(I),ls); H=Ai @ K[np.ix_(I,O)]
    act=np.zeros(n,bool)
    for it in range(300):
        om=np.zeros(n); om[I]=G1+H @ t[O]; t2,act=stop(K,q,om/2,h,np.zeros(n,bool) if it<2 else act)
        e=np.max(np.abs(t2-t)); t=t2
        if e<tol: break
    return t,om
def small(Sg,K,q,t,a):
    """largest th <= t on complement of Sg with Lambda th <= a  (inf_T E[t(X_T)+aT], stopping only outside Sg)"""
    n=len(t); act=Sg.copy()
    for _ in range(300):
        th=t.copy(); J=np.where(act)[0]; R=np.where(~act)[0]; th[J]=np.linalg.solve(np.diag(q[J])-K[np.ix_(J,J)],a+K[np.ix_(J,R)] @ t[R])
        bad=act&(~Sg)&(th>t+1e-12)
        if bad.any(): act=act&~bad; continue
        g=a+K @ th-q*th; add=(~act)&(g<-1e-9)&(t>0)
        if not add.any(): return th
        act=act|add
    return th
def pole(a1,g,a2):
    l1,r1,l2,r2=0,a1,a1+g,a1+g+a2; return (r1*r2-l1*l2)/(r1+r2-l1-l2)
def bounds(S,G,n0=50):
    T={}
    for nm,Q in (('S',S),('G',G)):
        ed,x,s,gap=setup(*Q,n0); K,q=gen(ed); I,u=uP(K,q,s,np.ones(s.sum())); _,P=uP(K,q,s,K[np.ix_(np.where(s)[0],np.where(gap)[0])].sum(1)); T[nm]=(x,s,gap,K,q,u,P)
    tG,_=ghost(T['G'][1],T['G'][0],T['G'][3],T['G'][4],S[1],1.0); tS,_=ghost(T['S'][1],T['S'][0],T['S'][3],T['S'][4],G[1],1.0)
    rG=small(T['G'][1],T['G'][3],T['G'][4],np.maximum(tG,0),min(S[0],S[2])); rS=small(T['S'][1],T['S'][3],T['S'][4],np.maximum(tS,0),min(G[0],G[2]))
    thG=np.interp(pole(*G),T['G'][0],rG); thS=np.interp(pole(*S),T['S'][0],rS)
    return dict(B1=(T['S'][5]+thG*T['S'][6]).max(),B2=(T['G'][5]+thS*T['G'][6]).max(),B3=(1+G[1])*T['S'][5].max(),B4=(1+S[1])*T['G'][5].max(),thG=thG,thS=thS,symG=tG.max(),symS=tS.max())
if __name__=='__main__':
    ed,x,s,g=setup(1,0,0,60); K,q=gen(ed); print('check u_J max (1/2):',uP(K,q,s,np.ones(s.sum()))[1].max())
    rng=np.random.default_rng(int(sys.argv[1])); W=[]
    for k in range(int(sys.argv[2])):
        a=10**rng.uniform(-3,-.3); b=10**rng.uniform(-3,-.3); h=10**rng.uniform(-2,0.3); g=10**rng.uniform(-2,0.3); S=(a,h,1-a); G=(b,g,1-b) if rng.random()<.5 else (1-b,g,b)
        r=bounds(S,G); m=min(r['B1'],r['B2'],r['B3'],r['B4']); W.append((m,S,G,r))
    W.sort(key=lambda z:-z[0])
    for m,S,G,r in W[:8]: print(round(m,4),[round(v,3) for v in S],[round(v,3) for v in G],{k:round(float(v),3) for k,v in r.items()})
    print('fraction above 1/2:',np.mean([w[0]>0.5057 for w in W]))
