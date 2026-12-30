# Curated by Paata Ivanisvili
# second report: total cost of the strategy on graphs with branch points, uniform grid delta = 1/m
import numpy as np, sys
from gen_check import logint
from gen_graph import Fun
from strategy_test import total_cost
def generator(segs,V,m,eps,m1,p,cst=0.4,c1=0.02):
    a=[];b=[];E=[]
    for e,(A,B) in enumerate(segs):
        k=int(round(abs(complex(B)-complex(A))*m)); u=(complex(B)-complex(A))/k
        for i in range(k): a.append(complex(A)+u*i); b.append(complex(A)+u*(i+1)); E.append(e)
    a=np.array(a);b=np.array(b);E=np.array(E);mid=(a+b)/2;L=np.abs(b-a);n=len(mid);Vv=np.array(V,complex);h=L[0]
    M=logint(mid[:,None],a[None,:],b[None,:]); Mi=np.linalg.inv(M); one=np.ones(n); mu=Mi @ one; mu/=mu.sum()
    A0=2*np.pi*(Mi-np.outer(Mi @ one,one @ Mi)/(one @ Mi @ one)); Q=A0/L[:,None]; D=np.abs(mid[:,None]-Vv[None,:]); d=D.min(axis=1)
    for i in range(n):
        z=mid[i]; v=Vv[np.argmin(D[i])]; tau=(b[i]-a[i])/L[i]; r=np.abs(mid-z); r[i]=1; same=E==E[i]
        q=np.real(tau**2/np.where(np.arange(n)==i,1,mid-z)**2); x=np.clip((r/d[i]-cst/2)/(cst/2),0,1); chi=x*x*x*(10-15*x+6*x*x); chi[~same]=1; chi[i]=0
        S=np.where(same,Fun(np.abs(mid-v)/d[i],m1,p)/d[i]**2,0); az=d[i]**2*np.sum(chi*(q-c1*S)*mu)/np.sum((1-chi)*mu); R=chi*(q-c1*S)-az/d[i]**2*(1-chi)
        bz=eps*d[i] if d[i]>8*h else 0.0; Q[i]+=bz*(A0 @ R)/(2*np.pi)
        for j in (i-1,i+1):
            if 0<=j<n and E[j]==E[i]: Q[i,j]+=bz/h**2; Q[i,i]-=bz/h**2
    off=Q-np.diag(np.diag(Q)); neg=off.min()
    # tiny negative rates (discretisation noise between rays without common sector) are removed and reported
    bad=(off<0); s=off[bad].sum() if bad.any() else 0.0; Q[bad]=0; Q[np.arange(n),np.arange(n)]=0; Q[np.arange(n),np.arange(n)]=-Q.sum(axis=1)
    return mid,E,Q,neg,s,d
if __name__=="__main__":
    c=lambda t:np.exp(1j*np.pi*t/180)
    G={'T stem':([(-1,0),(0,1),(0,-1j)],[0,-1,1,-1j],-1j),'T bar':([(-1,0),(0,1),(0,-1j)],[0,-1,1,-1j],1),'cross':([(0,1),(0,1j),(0,-1),(0,-1j)],[0,1,1j,-1,-1j],1)}
    for nm,(segs,V,u) in G.items():
        for m in (16,32,64):
            mid,E,Q,neg,s,d=generator(segs,V,m,0.08,5.,5.); n=len(mid); rng=np.random.default_rng(1); y=np.argmin(np.abs(mid-u*0.5/m)); oth=np.array([i for i in range(n) if i!=y]); r=np.abs(mid[oth]-mid[y]); out=[]
            on=E[oth]==E[y]; kk=np.array([int(bin(i+n)[:2:-1].ljust(12,'0'),2) for i in range(len(oth))])
            orders={'random':rng.permutation(oth),'near first':oth[np.argsort(r)],'far first':oth[np.argsort(-r)],'own ray last':np.concatenate([oth[~on][np.argsort(-r[~on])],oth[on][np.argsort(-r[on])]]),
                    'own ray first':np.concatenate([oth[on][np.argsort(-r[on])],oth[~on][np.argsort(-r[~on])]]),'bit reversal':oth[np.argsort(kk)],'other rays bitrev, own far first':np.concatenate([oth[~on][np.argsort(kk[~on])],oth[on][np.argsort(-r[on])]])}
            for k,sq in orders.items(): t=total_cost(mid,Q,y,list(sq)); out.append('%s %.2f/%.2f'%(k,t[0],t[1]))
            print('%s m=%d n=%d min rate %.1e (sum of removed negative rates %.1e) | %s'%(nm,m,n,neg,s,'; '.join(out)),flush=True)
