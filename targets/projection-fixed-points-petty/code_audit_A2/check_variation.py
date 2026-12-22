# Audit A2, own program (evidence only): the final estimate of Section 9 for random zonotopes near the cube with the structure forced by Lemma 5:
# a3,b1,c2 ~ eps, a2,b3,c1 ~ eps^2, large vectors of mass ~ eps in every E_i with smallest component ~ eps^2.  All 6-tuples are summed exactly.
# Tested: E = (W' - int over {v5,v6 small, regions 2 and 3} m)/W >= -small.  Terms with m = 0 (they are >= 0 in (1.4)) are dropped.
import numpy as np
exec(open('check_tables.py').read().split("e1=0\n")[0])          # norm, field, sig, chi, m4
rng=np.random.default_rng(5); E3=np.array([[[ (a-b)*(b-c)*(c-a)/2 for c in range(3)] for b in range(3)] for a in range(3)])
def run(eps,law,mass):
    P=[];w=[]
    for r in range(3):
        for _ in range(2):
            g=(rng.normal(size=3) if law=='gauss' else rng.choice([-1,1],3)*1. if law=='two' else rng.choice([-1,1],3)*10**rng.uniform(-1,.5,3)); s=np.array([[0,eps**2,eps],[eps,0,eps**2],[eps**2,eps,0]])[r]; v=g*s; v[r]=1; P.append(v); w.append(rng.uniform(.4,.6))
    if mass:
        for i in range(3):
            r=(i+rng.integers(1,3))%3; v=np.zeros(3); v[r]=1; v[3-i-r]=rng.choice([-1,1])*10**rng.uniform(-2.5,0); v[i]=eps**2*rng.normal()
            if i==2 and law=='coinc': b=[q for q in P if q[1]==1][0]; a=[q for q in P if q[0]==1][0]; v[2]=(v[1]*b[2] if rng.random()<.5 else v[0]*a[2])*(1+1e-3*rng.normal())
            P.append(v); w.append(mass*eps*rng.uniform(.3,1))
    P=np.array(P); w=np.array(w); a3=np.abs(P[:,2]); A=lambda s: sum(w[k]*min(s,a3[k]) for k in range(2)); B=lambda s: sum(w[k]*min(s,a3[k]) for k in (2,3)); V,r,x0,rho,ty=field(P,True); x1=field(P,False)[2]
    xi=np.array([x0[k] if ty[k]!=3 or A(abs(P[k,2]))<=B(abs(P[k,2])) else x1[k] for k in range(len(P))])
    D=np.einsum('ia,jb,kc,abc->ijk',P,P,P,E3); Dd=np.einsum('ia,jb,kc,abc->ijk',xi,P,P,E3)+np.einsum('ia,jb,kc,abc->ijk',P,xi,P,E3)+np.einsum('ia,jb,kc,abc->ijk',P,P,xi,E3)
    pr=lambda A,B: np.stack([np.einsum('jkl,iab->ijklab',A,B),-np.einsum('ikl,jab->ijklab',A,B),np.einsum('ijl,kab->ijklab',A,B),-np.einsum('ijk,lab->ijklab',A,B)])
    q=pr(D,D); q[np.abs(q)<1e-15]=0; qd=pr(Dd,D)+pr(D,Dd); m=m4(q); mp=np.where(m>0,np.where(np.abs(q)<=m*(1+1e-9),np.sign(q)*qd,np.inf).min(0),0); sh=lambda u,a: u.reshape([-1 if a==b else 1 for b in range(6)])
    wt=1.
    for a in range(6): wt=wt*sh(w,a)
    R=sum(sh(rho,a) for a in range(6)); W=(m*wt).sum(); Wd=((mp+m*R)*wt).sum(); s2=((r==1)&(ty==0))*1.; s3=((r==2)&(ty==0))*1.; C=(m*wt*(sh(s2,4)*sh(s3,5)+sh(s3,4)*sh(s2,5))).sum(); return Wd/W,(Wd-C)/W,C/W,W
for eps in (1e-4,1e-5):
    for law,mass in (('gauss',0),('gauss',1),('two',1),('scales',1),('coinc',1),('gauss',10)):
        X=np.array([run(eps,law,mass) for _ in range(12)]); print("eps=%.0e %-6s large mass %2d*eps: W'/W from %.3f to %.3f;  (W'-int_(2,3) m)/W >= %+.4f;  share of the regions (2,3): %.3f to %.3f"%(eps,law,mass,X[:,0].min(),X[:,0].max(),X[:,1].min(),X[:,2].min(),X[:,2].max()),flush=True)
