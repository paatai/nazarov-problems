# Curated by Paata Ivanisvili
# test of the Markov strategy on a polygon: total cost of the nodes for arbitrary orders of a delta-grid
import numpy as np, sys
from gen_check import logint
def grid(V,m,closed=True):
    a=[];b=[];n=len(V)
    for e in range(n if closed else n-1):
        A,B=V[e],V[(e+1)%n]; k=int(round(abs(B-A)*m)); u=(B-A)/k
        for i in range(k): a.append(A+u*i); b.append(A+u*(i+1))
    return np.array(a),np.array(b)
def generator(V,m,eps,closed=True,p=3.0,cst=0.5,c1=0.05):
    a,b=grid(V,m,closed); mid=(a+b)/2; L=np.abs(b-a); n=len(mid); Vv=np.array(V)
    M=logint(mid[:,None],a[None,:],b[None,:]); Mi=np.linalg.inv(M); one=np.ones(n); mu=Mi @ one; mu/=mu.sum()
    A=2*np.pi*(Mi-np.outer(Mi @ one,one @ Mi)/(one @ Mi @ one))      # (A R)_j = integral over panel j of A_0 R
    A0=A/L[:,None]                                            # (A0 f)(z_i)
    Q=A0.copy(); d=np.min(np.abs(mid[:,None]-Vv[None,:]),axis=1); h=L[0]
    for i in range(n):
        z=mid[i]; tau=(b[i]-a[i])/L[i]; r=np.abs(mid-z); r[i]=1; q=np.real(tau**2/np.where(np.arange(n)==i,1,mid-z)**2)
        x=np.clip((r/d[i]-cst/2)/(cst/2),0,1); chi=x*x*x*(10-15*x+6*x*x); chi[i]=0
        S=np.minimum(1/r**2,d[i]**(p-2)/r**p); den=np.sum((1-chi)*mu)
        az=d[i]**2*np.sum(chi*(q-c1*S)*mu)/den; R=chi*(q-c1*S)-az/d[i]**2*(1-chi)
        bz=eps*d[i]; Q[i]+=bz*(A @ R)/(2*np.pi)
        for j in (i-1,i+1):
            j%=n
            if abs(abs(mid[j]-z)-h)<1e-9*1 and abs(abs((mid[j]-z)/tau)-h)<1e-9 and d[i]>0.6*h or (abs(((mid[j]-z)/tau).imag)<1e-9 and abs(mid[j]-z)<1.01*h): Q[i,j]+=bz/h**2; Q[i,i]-=bz/h**2
    off=Q-np.diag(np.diag(Q)); return mid,Q,off.min(),d
def total_cost(mid,Q,y,seq):
    # seq = order of the nodes x_{j+1},...,x_N (indices); returns sum of costs, sum of positive costs
    n=len(mid); last=seq[-1]; keep=np.ones(n,bool); keep[last]=False
    Gm=np.zeros((n,n)); Gm[np.ix_(keep,keep)]=np.linalg.inv(-Q[np.ix_(keep,keep)])
    H={last:np.ones(n)}; Hm=np.zeros((n,len(seq))); Hm[:,0]=1; nodes=[last]; tot=0; pos=0; P=0; X=mid
    for k,x in enumerate(seq[-2::-1]):
        pi=Hm[y,:k+1]; lx=np.log(np.abs(X[nodes]-X[x])); c=pi @ lx-np.log(abs(X[y]-X[x])); tot+=c; pos+=max(c,0)
        gx=Gm[x,x]; hz=Gm[:,x]/gx; P+=hz[y]
        Hx=Hm[x,:k+1].copy(); Hm[:,:k+1]-=np.outer(hz,Hx); Hm[:,k+1]=hz; Hm[x,:]=0; Hm[x,k+1]=1
        Gm-=np.outer(hz,Gm[x,:]); nodes.append(x)
    return tot,pos,P
if __name__=="__main__":
    Lsh=[0,1,1-1j,-1-1j,-1+1j,1j]; eps=float(sys.argv[1]) if len(sys.argv)>1 else 0.1
    for m in (8,16,32,64):
        mid,Q,mn,d=generator(Lsh,m,eps); n=len(mid); rng=np.random.default_rng(0)
        y0=np.argmin(np.abs(mid-0.5/m)); y1=np.argmin(np.abs(mid-0.25)); res=[]
        for y in (y0,y1):
            oth=np.array([i for i in range(n) if i!=y]); r=np.abs(mid[oth]-mid[y]); out=[]
            orders={'random':rng.permutation(oth),'near first':oth[np.argsort(r)],'far first':oth[np.argsort(-r)]}
            # one side dense last / first: nodes on the edge of y last, other edges first and conversely
            on=np.abs((mid[oth]-mid[y]).imag)<1e-9; s1=np.concatenate([oth[on][np.argsort(-r[on])],oth[~on]]); s2=np.concatenate([oth[~on],oth[on][np.argsort(-r[on])]])
            orders['edge first']=s1; orders['edge last']=s2
            # dyadic (van der Corput type) order along the curve
            kk=np.array([int(bin(i+n)[:2:-1].ljust(12,'0'),2) for i in range(len(oth))]); orders['bit reversal']=oth[np.argsort(kk)]
            for nm,s in orders.items():
                t=total_cost(mid,Q,y,list(s)); out.append('%s %.2f/%.2f/%.1f'%(nm,*t))
            print('m=%d n=%d log(1/delta)=%.2f min offdiag %.2e y=%s | %s'%(m,n,np.log(m),mn,np.round(mid[y],3),'; '.join(out)),flush=True)
