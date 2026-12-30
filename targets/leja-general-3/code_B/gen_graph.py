# Curated by Paata Ivanisvili
# second report: kernel psi_z with the slack function on the ray of z only; graphs with branch points. Positivity: min over w of psi_z(w) d/P(z,w)
import numpy as np
from gen_check import logint
def mesh_seg(A,B,q,hmin,hmax=0.03):
    Lh=abs(B-A)/2; u=(B-A)/abs(B-A); t=[0.0]
    while t[-1]<Lh: h=min(max(hmin,q*(t[-1]+hmin)),hmax); t.append(min(Lh,t[-1]+h))
    t=np.array(t); a=[A+u*t[i] for i in range(len(t)-1)]+[B-u*t[i] for i in range(len(t)-1,0,-1)]
    b=[A+u*t[i+1] for i in range(len(t)-1)]+[B-u*t[i-1] for i in range(len(t)-1,0,-1)]
    return a,b
def build_graph(segs,q=0.1,hmin=1e-4):
    a=[];b=[];E=[]
    for e,(A,B) in enumerate(segs):
        x,y=mesh_seg(complex(A),complex(B),q,hmin); a+=x;b+=y;E+=[e]*len(x)
    a=np.array(a);b=np.array(b);E=np.array(E);mid=(a+b)/2;L=np.abs(b-a)
    M=logint(mid[:,None],a[None,:],b[None,:]); Mi=np.linalg.inv(M); one=np.ones(len(mid)); mu=Mi @ one; mu/=mu.sum()
    A0=2*np.pi*(Mi-np.outer(Mi @ one,one @ Mi)/(one @ Mi @ one)); P=A0/(L[:,None]*L[None,:])
    return a,b,E,mid,L,mu,A0,P
def Fun(x,m1,p):
    s=np.clip((x-0.5)/1.5,0,1); w=s*s*(3-2*s); return np.exp((1-w)*m1*np.log(np.maximum(x,1e-300))+w*(-p)*np.log(np.maximum(x,1e-300)))
def psi_ratio(G,Vv,z0,m1,p,cst=0.2,c1=0.02):
    a,b,E,mid,L,mu,A0,P=G; i=np.argmin(np.abs(mid-z0)); z=mid[i]; dv=np.abs(z-Vv); d=dv.min(); v=Vv[np.argmin(dv)]; tau=(b[i]-a[i])/L[i]
    r=np.abs(mid-z); r[i]=1e-300; q=np.real(tau**2/np.where(r>1e-200,mid-z,1)**2); same=(E==E[i])
    x=np.clip((r/d-cst/2)/(cst/2),0,1); chi=x*x*x*(10-15*x+6*x*x); chi[~same]=1; chi[i]=0
    S=np.where(same,Fun(np.abs(mid-v)/d,m1,p)/d**2,0)
    az=d*d*np.sum(chi*(q-c1*S)*mu)/np.sum((1-chi)*mu); R=chi*(q-c1*S)-az/d**2*(1-chi)
    psi=(A0 @ R)/(2*np.pi)/L; dm=np.min(np.abs(mid[:,None]-Vv[None,:]),axis=1); far=(dm>20*L.min())&((r>2*cst*d)|(~same)); far[i]=False
    ra=np.where(far&(P[i]>0),psi*d/np.where(P[i]>0,P[i],1),0); j=np.argmin(ra); neg=np.sum((psi<0)&far&(P[i]<=0))
    near=same&(r<cst*d/4)&(np.arange(len(mid))!=i); s0=(A0 @ (chi*S))/L; rs=np.where(far&(P[i]>0),s0*d/np.where(P[i]>0,P[i],1),0)
    return d,az,ra[j],mid[j],(psi[near].min()*d**3 if near.any() else np.nan),np.abs(rs).max(),mid[np.argmax(np.abs(rs))],neg
if __name__=="__main__":
    c=lambda t:np.exp(1j*np.pi*t/180)
    graphs={'T':([(-1,0),(0,1),(0,-1j)],[0,-1,1,-1j],[(-1,'bar'),(-1j,'stem')],5.,5.),
            'Y':([(0,c(90)),(0,c(210)),(0,c(330))],[0,c(90),c(210),c(330)],[(c(90),'ray')],5.,5.),
            'cross':([(0,1),(0,1j),(0,-1),(0,-1j)],[0,1,1j,-1,-1j],[(1,'ray')],5.,5.),
            '6-star':([(0,c(60*k)) for k in range(6)],[0]+[c(60*k) for k in range(6)],[(1,'ray')],6.,6.)}
    for nm,(segs,V,dirs,m1,p) in graphs.items():
        G=build_graph(segs); Vv=np.array(V,complex); print(nm,'panels',len(G[3]))
        for u,lab in dirs:
            for d in (0.3,0.1,0.03,0.01):
                r=psi_ratio(G,Vv,complex(u)*d,m1,p); print('  %s d=%.3f a_z=%.1f  min psi d/P=%.2f at %s  near min psi d^3=%.2f  max|A0 chi S| d/P=%.2f at %s  bad(P<=0,psi<0)=%d'%(lab,r[0],r[1],r[2],np.round(r[3],3),r[4],r[5],np.round(r[6],3),r[7]),flush=True)
