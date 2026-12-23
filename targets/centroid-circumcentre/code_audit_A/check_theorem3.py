# Curated by Paata Ivanisvili
"""Hostile audit A: independent checks for Theorem 3, Lemma C, Lemma D, Propositions 5 and 6.
 1. c_d from (Def) with an own root finder; comparison with d=2 (Dutkevich/Scott equation); bounds of Lemma C;
 2. inequality (7.3) for random polytopes in R^3 (sections computed exactly);
 3. the scalar inequality of Step 3 for all sigma on a grid, without the simplifications of the text;
 4. adversarial ascent for <g-o,v>/c_d with contact points at height -sigma, d = 2, 3, 4;
 5. the extremal sequence of Theorem 3 (exact weighted integrals) and Proposition 6.
Evidence only. Usage: nice -n 10 python3 check_theorem3.py"""
import math, time, numpy as np
from mpmath import mp, mpf, quad, sqrt, acos, findroot
from scipy.spatial import ConvexHull
from check_bounds import body
mp.dps=25
def Xi(d,g):
    h=(d+1)*g/d; return quad(lambda t:(t-g)*t**(d-2)*sqrt(1-t*t),[h,(1+h)/2,1])-h**d/((d-1)*d*(d+1))
def cd(d):
    lo,hi=mpf(0),mpf(d)/(d+1)
    for _ in range(80):
        m=(lo+hi)/2; lo,hi=(m,hi) if Xi(d,m)>0 else (lo,m)
    return lo
C={d:cd(d) for d in (2,3,4,5,10,50)}
def main():
    print('c_d',{d:mp.nstr(c,8) for d,c in C.items()})
    z=findroot(lambda z:2*z*acos(z)+z*z-2*sqrt(1-z*z),.64); print('d=2: c_2 - (2/3)z =',mp.nstr(C[2]-2*z/3,5),'; Lemma C (ii) d(1-h):',{d:mp.nstr(d*(1-(d+1)*c/d),5) for d,c in C.items()})
    # 3. bracket of Step 3 without simplification
    worst=mpf(-9)
    for d in (2,3,4,5,10,50):
        g=C[d]; h=(d+1)*g/d
        for k in range(0,41):
            s=mpf(k)/40*d*(1-h)*mpf('.999999')
            b=quad(lambda t:(t-g)*(t+s)**(d-2)*sqrt(1-t*t),[h+s/d,1])-sqrt(1-s*s)*(h+s+s/d)**d/((d-1)*d*(d+1)); b/=(h+s)**d/((d-1)*d*(d+1)); worst=max(worst,b) if k>0 else worst
            if k==0: assert abs(b)<mpf(10)**-15
    print('Step 3: largest normalized bracket for sigma>0:',mp.nstr(worst,6),'(must be < 0; it is 0 at sigma=0)')
    # 2. (7.3) in R^3
    rng=np.random.default_rng(4)
    def section_area(H,V,t):   # area of the section {x_3=t} of the polytope with vertices V
        pts=[]; 
        for s in H.simplices:
            for i in range(3):
                a,b=H.points[s[i]],H.points[s[(i+1)%3]]
                if (a[2]-t)*(b[2]-t)<0: pts.append(a+(t-a[2])/(b[2]-a[2])*(b-a))
        if len(pts)<3: return 0.
        P=np.array(pts)[:,:2]
        try: return ConvexHull(P).volume
        except Exception: return 0.
    def contact(d,s,rng,m=None):
        """points p_j=-s v+a_j, |a_j|=sqrt(1-s^2), 0 in conv{a_j}, a_j in v^perp=R^{d-1}; v=e_d"""
        n=d-1; R=math.sqrt(1-s*s)
        if n==1: A=np.array([[1.],[-1.]])
        else:
            m=m or int(rng.integers(2,n+2)); k=m-1              # 0 is in the relative interior of a simplex of dimension k
            while True:
                Z=rng.normal(size=(m,k)); Z/=np.linalg.norm(Z,axis=1)[:,None]; G=np.vstack([Z.T,np.ones(m)])
                if abs(np.linalg.det(G))>1e-9 and (np.linalg.solve(G,np.r_[np.zeros(k),1])>1e-6).all(): break
            E=np.linalg.qr(rng.normal(size=(n,k)))[0]; A=Z@E.T
        return np.hstack([A*R,-s*np.ones((len(A),1))])
    bad=0; slack=9; cnt=0
    for _ in range(500):
        s=rng.uniform(0,.8); P=contact(3,s,rng); X=rng.normal(size=(int(rng.integers(3,10)),3)); X/=np.maximum(1,np.linalg.norm(X,axis=1))[:,None]; X[0]=[rng.uniform(-.2,.2),rng.uniform(-.2,.2),rng.uniform(.3,.95)]
        H=ConvexHull(np.vstack([P,X]),qhull_options='QJ'); l0=1/(1+s); Rp=math.sqrt(1-s*s); top=H.points[:,2].max()
        Vf=lambda l:l*l*section_area(H,None,-s+1/l); sf=lambda l:math.sqrt(max(0,(1-s*s)*l*l+2*s*l-1))
        for _ in range(12):
            lm=1/(top+s); mu,l,lp=np.sort(lm*(1+rng.exponential(1,3))); 
            lhs=Vf(lp)-Vf(l)-(lp-l)*Rp*Vf(mu)/sf(mu); cnt+=1; slack=min(slack,lhs/(1e-12+Vf(lp))); bad+=lhs<-1e-7*(1+Vf(lp))
    print('(7.3): tests',cnt,'violations',bad,'smallest relative slack %.2e'%slack)
    # 4. adversarial ascent
    def height(P,X):
        Y=X/np.maximum(1,np.linalg.norm(X,axis=1))[:,None]
        try: return body(np.vstack([P,Y]))[2][-1]
        except Exception: return -9
    for d in (2,3,4):
        c=float(C[d])
        for s in (0,.05,.2,.5):
            top=-9; t0=time.time()
            while time.time()-t0<(15 if s==0 else 8):
                P=contact(d,s,rng,m=2 if rng.random()<.7 else None); k=int(rng.integers(3,14)); X=rng.normal(size=(k,d))*np.r_[np.ones(d-1)*rng.choice([.05,.3,1.]),1]; X[:,-1]=np.abs(X[:,-1])+.3
                if rng.random()<.5 and d>2: dirn=P[0,:d-1]/np.linalg.norm(P[0,:d-1]); X[:,:d-1]=X[:,:d-1]*.1+np.outer(rng.uniform(-1,1,k),dirn)
                cur=height(P,X); st=.3; f=0
                while f<60 and time.time()-t0<(15 if s==0 else 8):
                    Q=X+rng.normal(size=X.shape)*st*(rng.random(size=(k,1))<.4); v=height(P,Q)
                    if v>cur: X,cur=Q,v; f=0
                    else: f+=1; st*=.95
                top=max(top,cur)
            print('d=%d sigma=%.2f: best <g,v>=%.5f  c_d=%.5f  ratio %.4f'%(d,s,top,c,top/c),'' if top<=c+1e-9 else 'VIOLATION',flush=True)
    # 5. model figure, sequence of Theorem 3, Proposition 6
    for d in (2,3,4,10):
        g=C[d]; h=(d+1)*g/d; b=(1-sqrt(1-h*h))/h; W=lambda y:2*(1-b*y) if y<h else 2*sqrt(1-y*y); n=quad(lambda y:y**(d-1)*W(y),[0,h,1]); m=quad(lambda y:y**(d-2)*W(y),[0,h,1]); print('d=%d: height of M_h minus c_d = %s'%(d,mp.nstr(n/m-g,4)))
    def Lh(d,h):   # centroid height of conv({+-p} u cap) in R^d by exact sections: (1-s)[-p,p]+s rho B^{d-1}
        r=sqrt(1-h*h); k=lambda n:mp.pi**(mpf(n)/2)/mp.gamma(mpf(n)/2+1); A=lambda s:k(d-1)*(s*r)**(d-1)+2*(1-s)*k(d-2)*(s*r)**(d-2); T=lambda t:k(d-1)*(1-t*t)**(mpf(d-1)/2)
        return (quad(lambda s:h*h*s*A(s),[0,1])+quad(lambda t:t*T(t),[h,1]))/(quad(lambda s:h*A(s),[0,1])+quad(T,[h,1]))
    for d in (2,3,4,5,10):
        v=max((Lh(d,mpf(k)/200),k) for k in range(1,200)); print('d=%d: max_h |g(L_h)| = %s at h=%.3f, c_d = %s, limit h->1: (d-1)/(d+1) = %.5f, L_h(.9999)=%s'%(d,mp.nstr(v[0],7),v[1]/200,mp.nstr(C[d] if d in C else cd(d),7),(d-1)/(d+1),mp.nstr(Lh(d,mpf('.99999')),7)))

if __name__=='__main__':
    main()
