# Curated by Paata Ivanisvili
# [MC], Proposition 4 and (2.5): obstacle problem Lambda Om >= f, Om >= 0 on a grid; f = M on S (s-g), f = min(s,p)-g off S, p convex in every gap.
# (A) p from the text; (B) adversarial convex p: almost flat just below the threshold p = g, steep only near the ends.
import numpy as np
def lam(n,dx):
    k=np.arange(1,n); row=np.zeros(n); row[1:]=-(1/np.pi)/(dx*k**2.); 
    A=np.zeros((n,n)); i=np.arange(n); A=row[np.abs(i[:,None]-i[None,:])]; A[i,i]=(1/np.pi)*2*(np.pi**2/6)/dx   # full-line sum of 1/k^2: Om=0 outside
    return A
def solve(A,f):
    n=len(f); act=f>0
    for it in range(400):
        Om=np.zeros(n); idx=np.where(act)[0]; Om[idx]=np.linalg.solve(A[np.ix_(idx,idx)],f[idx]); r=A @ Om-f
        new=np.where(act,Om>0,r<-1e-10)
        if (new==act).all(): return Om,act,it
        act=new
    return Om,act,-1
def XS(S,x):
    import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from cor3 import uvals
    gx,gw=np.polynomial.legendre.leggauss(24); o=np.ones_like(x)
    for a,b in S:
        th=np.pi/2*gx; y=(a+b)/2+(b-a)/2*np.sin(th); w=gw*np.pi/2*np.cos(th)*(b-a)/2; u=uvals(S,list(y)); o+=(u*w/(x[:,None]-y[None,:])**2).sum(1)/np.pi
    return o
def comps(z): return int(((z[1:]&~z[:-1]).sum())+z[0])
if __name__=="__main__":
    from cor3 import zeta,ivs,defect
    rng=np.random.default_rng(7); n=1500; bad=0;rat=[];tot=0; fail=0
    for tr in range(160):
        k=rng.integers(1,6); L=rng.dirichlet(np.ones(k)*1.2)+.03; L/=L.sum(); G=10**rng.uniform(-1.3,.2,size=k-1); S=ivs(L,G); half=max(1.,S[-1][1]); M=rng.choice([.05,.2,.5,1.]); D=rng.choice([0,.3,1,4,20.]); g=rng.choice([.1,.3,.8,2.]); X=g*rng.choice([1,1.,1.5])
        V=np.sqrt((X+M+D)/(X+M)); B=half+ (V*(g+M)/g)*.75+.3; dx=2*B/n; x=-B+(np.arange(n)+.5)*dx; inS=np.zeros(n,bool); lab=np.zeros(n,int)
        for a,b in S: inS|=(x>a)&(x<b)
        s=g+M; A=lam(n,dx); kind=tr%2
        if kind==0:
            p=np.full(n,np.inf); off=~inS; p[off]=np.maximum(.5*D*(XS(S,x[off])-1)-(X-g),0)
        else:
            p=np.full(n,0.)     # adversarial: in every gap p = g(1-eta)+steep at the ends, eta tiny; outer gaps: decreasing convex
            eta=10**rng.uniform(-4,-1); edges=[-B]+[e for ab in S for e in ab]+[B]
            for j in range(0,len(edges),2):
                l,r=edges[j],edges[j+1]; m=(x>=l)&(x<=r); w=r-l; c=rng.uniform(.0,1.); q=10**rng.uniform(0,2)
                if j==0: p[m]=g*(1-eta)*np.exp(-(r-x[m])*rng.uniform(.0,1.5))
                elif j==len(edges)-2: p[m]=g*(1-eta)*np.exp(-(x[m]-l)*rng.uniform(.0,1.5))
                else: t=(x[m]-l)/w; p[m]=g*(1-eta)+M*rng.uniform(0,1.5)*(c*np.exp(-q*t)+(1-c)*np.exp(-q*(1-t)))
        f=np.where(inS,s,np.minimum(s,p))-g
        if not (f<0)[[0,-1]].all(): continue
        Om,act,it=solve(A,f); 
        if it<0: fail+=1; continue
        if act[0] or act[-1]: continue
        tot+=1; z=act.copy(); ncS=comps(inS); nc=comps(z)
        # every component must contain a grid component of S
        ch=np.diff(np.r_[0,z.astype(int),0]); st=np.where(ch==1)[0]; en=np.where(ch==-1)[0]; isl=[(x[i],x[j-1]) for i,j in zip(st,en) if not inS[i:j].any()]
        if isl: bad+=1; print('ISLAND?',tr,kind,isl[:3],'max Om there',max(Om[i:j].max() for i,j in zip(st,en) if not inS[i:j].any()))
        if kind==0: rat.append(z.sum()*dx/(zeta(M+D,M,g,X,defect(S) if k>1 else 0.)*(inS.sum()*dx)))
    print('solved',tot,'problems (no convergence:',fail,'), islands:',bad,'; largest |Z|/(zeta_d(S)|S|) for the p of the text: %.3f, median %.3f'%(max(rat),np.median(rat)))
