# Curated by Paata Ivanisvili
# N=2, arbitrary S: which of the proved bounds give A<=1/2 (|S|=|Sigma|=1)?  tools: A hull, E dual Thm 3, B (Q)+ghost, N transplantation, T1/(1.2)/(Q)+T1.  random S with M comps
import numpy as np, math, sys, warnings
warnings.filterwarnings('ignore')
from one import one
from hS import heights as heightsS
def _old(S,n=24):
    ed=cells(S,(S[-1][1]-S[0][0])*1.05,n); xx,h,L=Lam(ed); I=np.zeros(len(xx),bool)
    for l,r in S: I|=(xx>l)&(xx<r)
    J=np.where(I)[0]; u=np.linalg.solve(L[np.ix_(J,J)],np.ones(len(J))); return np.array([u[(xx[J]>l)&(xx[J]<r)].max() for l,r in S])
def sigma(q,k):
    m,n,c1,x,U,_,_=one(1-q,q,k,n=24,profile=True); i=np.linspace(0,len(x)-1,120).astype(int); return dict(q=q,k=k,m=m,n=n,x=np.append(x[i],c1),u=np.append(U[i],m))
def tools(S,hs,sg):
    q,k,m,n,x,u=[sg[a] for a in ('q','k','m','n','x','u')]; M=len(S); mS=hs.max(); c=(1-q)/2; z=x-c; a=(1-q)/2; uS1=np.sqrt(np.maximum(a*a-z*z,0)); hullS=1+k
    # P_xi(exit Sigma_1 into (b1,b1+k+q)), interval (-a,a), start z: integral of (1/pi) sqrt(a^2-z^2)/(sqrt(s^2-a^2)(s-z)) over s in (a,a+k+q) = (1/pi)[arccos-type]
    s=a+k+q; om=(1/math.pi)*np.arccos(np.clip((a*a-z*s)/(a*(s-z)),-1,1))       # distribution of exit to (a,s)
    best=dict(A=hullS*mS,E=9.,B=9.,N=9.); Hm=9.
    for i in range(M):
        for j in range(i,M):
            I=S[j][1]-S[i][0]; ins=sum(r-l for l,r in S[i:j+1]); lam=max([0.]+[hs[t] for t in range(M) if t<i or t>j]); g=I-ins; H=I*n+hullS*lam; Hm=min(Hm,H)
            best['E']=min(best['E'],max(((1+g)*u+(q+k+2*np.abs(x-c))*lam).max(),H))
            inn=hs[i:j+1].max(); p=1-ins; best['N']=min(best['N'],max(((1-p)*uS1+hullS*lam+om*I*n).max(),H))
    best['N']=min(best['N'],max((uS1+om*Hm).max(),Hm)); best['B']=max(mS,(1-q)*mS+.5*Hm)
    Y=(2/math.pi)*(.5+k)*math.log(1/math.tan(math.pi*k/(2+4*k))); best['T']=min(.5*Y+.5*(1-2*q)*mS, max(mS,(1-q)*mS+.5*min(q*(.5+1/(4*k)-mS),.5*(Y-mS))),2*(1-q)*mS)
    return best
def rndS(rng):
    M=int(rng.integers(2,6)); p=np.exp(rng.uniform(math.log(1e-5),math.log(.35))); r=rng.dirichlet(np.ones(M-1)*.6)*p; L=np.insert(r,rng.integers(0,M),1-p); L=np.maximum(L,1e-7); L/=L.sum(); g=np.exp(rng.uniform(math.log(1e-4),math.log(4),M)); return L,g
def build(L,g):
    x=0; S=[]
    for i in range(len(L)): S.append((x,x+L[i])); x+=L[i]+g[i]
    return S
def margin(L,g,sg):
    S=build(L,g); hs=heightsS(S); b=tools(S,hs,sg); v=min(b.values()); dS=1-2*hs.max(); dG=1-2*sg['m']; return (1-2*v)/min(dS,dG),b,dS,dG
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); import time; t0=time.time(); W=[]; cnt=0
    SG=[sigma(q,k) for q in (1e-4,1e-3,.003,.01,.02,.04,.07,.1,.14,.2,.27,.35,.43,.5) for k in (1e-5,1e-4,1e-3,.004,.01,.025,.05,.08,.11,.15,.2,.25,.3)]
    while time.time()-t0<float(sys.argv[2])*.6:
        L,g=rndS(rng)
        S=build(L,g); hs=heightsS(S); dS=1-2*hs.max()
        for sg in SG:
            b=tools(S,hs,sg); v=min(b.values()); dG=1-2*sg['m']; cnt+=1; W.append(((1-2*v)/min(dS,dG),L,g,sg['q'],sg['k']))
        if len(W)>20000: W.sort(key=lambda w:w[0]); W=W[:40]
    W.sort(key=lambda w:w[0]); print('checks',cnt,'min margin before descent %.4f'%W[0][0]); res=[]
    # descent in all parameters
    for w in W[:4]:
        m,L,g,q,k=w; th=np.concatenate([np.log(L),np.log(g),[math.log(q),math.log(k)]]); st=.2; n=len(L)
        def ev(th):
            L=np.exp(th[:n]); L=L/L.sum(); q=min(math.exp(th[-2]),.5); k=math.exp(th[-1])
            try: return margin(L,np.exp(th[n:2*n]),sigma(q,k))
            except Exception: return (9,{},0,0)
        cur=ev(th); t1=time.time()
        while time.time()-t1<float(sys.argv[2])*.1:
            y=th+st*rng.normal(size=len(th))*(rng.random(len(th))<.4); c=ev(y)
            if c[0]<cur[0]: th,cur=y,c; st=min(st*1.2,.4)
            else: st=max(st*.97,.003)
        L=np.exp(th[:n]); L/=L.sum(); res.append((cur[0],math.exp(th[-2]),math.exp(th[-1]),cur[2],cur[3],np.round(L,5),np.round(np.exp(th[n:2*n-1]),4),{a:round(float(c),5) for a,c in cur[1].items()}))
    res.sort(key=lambda r:r[0]); [print('  margin %.4f q %.4f k %.4f d(S) %.4f d(Sig) %.4f L %s gaps %s %s'%r) for r in res[:2]]
