# Curated by Paata Ivanisvili
"""Numerical test (evidence only) for constructor_A_part5.md. V = first intrinsic volume (segment: length; plane: half the perimeter), o = 0, R = 1, p_j contact points,
N = sum l_j p_j (x) p_j, 1-eta = largest eigenvalue, p eigenvector, f(de) = sqrt(2(1-eta)de+eta^2)-de-eta, G = (d+1)|g|/(d-1), y = G-1, v = g/|g|, s = |<p,v>|.
(1) d = 3, random contact sets: V(conv P) >= 2+min(f(eta/(1+eta)),f(1))/2 if eta <= 1/4 ; V(conv P) >= half perimeter of the ellipse with half axes sqrt(1-e), sqrt(e), e = min(eta,1/2)
(2) d = 3, random bodies: V(K) >= (1-eta)(1+1/d)+(d-1)/(2d)*(|(1-eta)p-Gv|+|(1-eta)p+Gv|), and sqrt(1-s) >= sqrt((d-1)y)-sqrt(eta) if y > 0; |g| <= V(K)/4 (conjecture for d = 3)
(3) the inequalities for functions of one or two variables used in the text (d >= 20, and (*) for two antipodal points, d >= 4)."""
import sys, time, numpy as np
from scipy.spatial import ConvexHull
from scipy.special import ellipe
from check_circumcentre_width import contacts
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def V3(P):       # first intrinsic volume of conv P in R^3: (1/2 pi) sum length*exterior angle; planar sets: half the perimeter
    Q=P-P.mean(0); sv=np.linalg.svd(Q)
    if sv[1][1]<1e-9: t=Q@sv[2][0]; return t.max()-t.min()
    if len(P)<4 or sv[1][2]<1e-9: X=Q@sv[2][:2].T; H=ConvexHull(X); X=X[H.vertices]; return np.linalg.norm(np.roll(X,-1,0)-X,axis=1).sum()/2
    H=ConvexHull(P); N=H.equations[:,:3]; s=0.
    for i,t in enumerate(H.simplices):
        for j in range(3):
            q=H.neighbors[i,j]
            if q>i: e=np.delete(t,j); s+=np.linalg.norm(P[e[0]]-P[e[1]])*np.arccos(np.clip(N[i]@N[q],-1,1))
    return s/(2*np.pi)
def eig(C,l): w,U=np.linalg.eigh((C.T*l)@C); return 1-w[-1],U[:,-1]
f=lambda eta,de: np.sqrt(np.maximum(0,2*(1-eta)*de+eta**2))-de-eta
def ell(eta): e=min(eta,.5); a=np.sqrt(1-e); return 2*a*ellipe(1-e/(1-e))
def near(d):      # contact sets near an antipodal pair
    while True:
        k=int(rng.integers(3,6)); P=rng.normal(size=(k,d))*rng.choice([.05,.15,.4]); P[:,0]=rng.choice([-1,1],k)
        P/=np.linalg.norm(P,axis=1)[:,None]; l=rng.dirichlet(np.ones(k))
        if abs(P[:,0].sum())==k: continue
        for _ in range(3000):
            P-=l@P; P/=np.linalg.norm(P,axis=1)[:,None]
            if np.linalg.norm(l@P)<1e-12: return P,l
if __name__=="__main__":
    print('Curated by Paata Ivanisvili'); t0=time.time(); m=[9.]*5; n=[0]*5
    while time.time()-t0<40:
        P,l=near(3) if rng.random()<.6 else contacts(3); eta,p=eig(P,l)
        try: v=V3(P)
        except Exception: continue
        if eta<=.25: m[0]=min(m[0],v-2-.5*min(f(eta,eta/(1+eta)),f(eta,1.))); n[0]+=1
        m[1]=min(m[1],v-ell(eta)); n[1]+=1
        k=int(rng.integers(1,8)); X=rng.normal(size=(k,3)); X/=np.linalg.norm(X,axis=1)[:,None]; X*=rng.random((k,1))**rng.choice([.05,.3])
        if rng.random()<.7: X=X*rng.choice([.03,.2,1])+(1-rng.random()*.2)*p*rng.choice([.9,.97,1]); X/=np.maximum(1,np.linalg.norm(X,axis=1))[:,None]
        if rng.random()<.5:      # thin bodies near the extremal ones for |g|: caps orthogonal to p, thickness proportional to the height
            v0=np.cross(p,rng.normal(size=3)); v0/=np.linalg.norm(v0); b0=np.cross(p,v0); ph=rng.uniform(-.75,.75,12); X=np.sin(ph)[:,None]*p+np.cos(ph)[:,None]*v0; X=np.vstack([X+.02*np.cos(ph)[:,None]*b0,X-.02*np.cos(ph)[:,None]*b0]); X/=np.linalg.norm(X,axis=1)[:,None]
        K=np.vstack([P,X])
        try: H=ConvexHull(K); vK=V3(K)
        except Exception: continue
        c=K[H.vertices].mean(0); S=K[H.simplices]; W=np.abs(np.linalg.det(S-c)); g=(W[:,None]*(S.sum(1)+c)/4).sum(0)/W.sum(); r=np.linalg.norm(g); G=2*r; vv=g/r; a=1-eta; s=abs(p@vv); sg=np.sign(p@vv) or 1.; q=sg*p
        m[2]=min(m[2],vK-a*4/3-(np.linalg.norm(a*q-G*vv)+np.linalg.norm(a*q+G*vv))/3); n[2]+=1; m[3]=min(m[3],vK/4-r); n[3]+=1
        if G>1: m[4]=min(m[4],np.sqrt(max(0.,1-s))-np.sqrt(2*(G-1))+np.sqrt(max(0.,eta))); n[4]+=1
    print('d=3: smallest slack (>= 0 up to rounding) and number of tests: contact lemma %.2e (%d), ellipse lemma %.2e (%d), trapezoid bound %.2e (%d), V/4-|g| %.2e (%d), tilt bound %.2e (%d)'%(m[0],n[0],m[1],n[1],m[2],n[2],m[3],n[3],m[4],n[4]))
    e=np.linspace(.055,.12,2001); print('eta in [.055,.12]: min of f(eta/(1+eta)), f(1): %.5f (>= 4/19 = %.5f)'%(min(f(e,e/(1+e)).min(),f(e,1.).min()),4/19)); print('half perimeter at eta=.12: %.5f (> 2+2/19 = %.5f)'%(ell(.12),2+2/19))
    e=np.linspace(1e-6,.055,20001); print('min of f(eta/(1+eta))/sqrt(eta) on (0,.055]: %.5f (>= .9)'%(f(e,e/(1+e))/np.sqrt(e)).min())
    w=9.
    for d in (20,21,25,40,100,1000):
        t=np.linspace(1e-3,1,400)[:,None]; y=t**2/(d-1); eta=(np.linspace(0,1,400)[None,:]*.234*t**2)**2; G=1+y; a=1-eta; s=1-(t-np.sqrt(eta))**2; q=a*a+G*G; S=np.sqrt(2*q+2*np.sqrt((G*G-a*a)**2+4*a*a*G*G*(1-s*s))); w=min(w,((a*(1+1/d)+(d-1)/(2*d)*S-2*G)/t).min())
    print('case (iii), d = 20,...,1000: min of (trapezoid bound - 2G)/t: %.4f (> 0)'%w)
    from check_rays_ode import consts
    for d in (4,5,6,7,10,20,50):
        ymax=min(np.sqrt((d+1)/(d-1)),(d+1)/(d-1)*d*consts(d)[0]/(d+1))-1; y=np.linspace(1e-4,ymax,4000); L=d*(2+y)*(4-(d-2)*y*(2+y)); Rr=y*((6*d+2)/(d-1)+y*(7*d*d+2*d-1)/(d-1)**2)**2; print('(*) d=%d: min of left/right on (0,y_max]: %.3f (> 1)'%(d,(L/Rr).min()),end='; ')
    print()
    from flint import arb          # the constants of the text in ball arithmetic
    q=lambda x: arb(x); r=lambda x: x.sqrt(); ph=lambda e: r(2*(1-e)*e/(1+e)+e*e)-e/(1+e)-e; f1=lambda e: r(1+(1-e)**2)-1-e; pi=arb.pi(); al,be=r(q('.88')),r(q('.12')); X=[(al*(pi*k/8).cos(),be*(pi*k/8).sin()) for k in range(17)]; per=sum((r((X[k][0]-X[k+1][0])**2+(X[k][1]-X[k+1][1])**2) for k in range(16)),arb(0))/2
    e=q('.055'); E=q('.12'); dph=(2*(-1+2/(1+e)**2)+2*e)/(2*r(2*(1-e)*e/(1+e)+e*e))-1/(1+e)**2-1
    C={'16-gon':per>q('2.112'),'phi(.055)':ph(e)>q('.2115') and ph(e)<q('.212'),'phi(.12)':ph(E)>q('.223'),'f1(.12)':f1(E)>q('.212'),'f1(.055)':f1(e)>q('.212'),'phi/sqrt':ph(e)/r(e)>q('.902'),'phi\'(.055)>0':dph>0,'psi':r(2*(1-E)*E/(1+E)+E*E)<q('.451') and 2-8/(1+E)**3<q('-3.6') and q('-3.6')/(2*q('.451'))<q('-3.9'),
       '.2115/2':q('.2115')/2>q(2)/19,'.45*.234':q('.45')*q('.234')>q(2)/19,'a':1-q('.234')**2>q('.945') and q('.945')/(1+q(1)/19)>q('.897') and q('.897')/q('1.897')**2>q('.249') and 4*q('.766')*q('.249')>q('.76') and r(q('1.76'))>q('1.326'),'iv':q('.326')*q('.475')*q('1.945')>q('.30') and q('1.525')*q('.1075')<q('.17') and q(1)/19+q('.0548')<q('.1075') and q('.234')**2<q('.0548'),
       'd=5':q('1.2')+r(q('1.6'))>q('2.4649') and 2*r(q('1.5'))<q('2.4495'),'d>=6':1+r(q(2))>q('2.414') and 2*r(q('1.4'))<q('2.367'),'d=4':q(5)/3*q('.68965')-1<q('.1495') and 4*(2+q('.1495'))*(4-2*q('.1495')*(2+q('.1495')))>q('28.8') and q('.1495')*(q(26)/3+q('.1495')*q(119)/9)**2<17}
    print('constants of the text (ball arithmetic):',{k:bool(v) for k,v in C.items()}); print('all true:',all(map(bool,C.values())))
