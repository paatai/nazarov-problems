# Curated by Paata Ivanisvili
# DO3 near region, step N3 in the frame (e,v',w): all triangles of contact points with the constraints of N1,N2
import numpy as np, sys
from math import *
from scipy.optimize import minimize
from n2 import seg, kap, c, C1, C2, C4
def evalB(P,v):
    p1,p2,p3=P
    # line R v meets the plane of the triangle at s v : solve l1 p1+l2 p2+l3 p3 = s v, sum l =1
    M=np.array([[p1[0],p2[0],p3[0],-v[0]],[p1[1],p2[1],p3[1],-v[1]],[p1[2],p2[2],p3[2],-v[2]],[1,1,1,0]])
    try: l1,l2,l3,s=np.linalg.solve(M,[0,0,0,1])
    except np.linalg.LinAlgError: return None
    if min(l1,l2,l3)<0 or s>0: return None
    q0=s*v; q=(l2*p2+l3*p3)/(l2+l3); L=np.linalg.norm(p1-q); f=(p1-q)/L; n=q-(q @ f)*f; nu=np.linalg.norm(n); ell=sqrt(1-nu*nu)
    d2,d3=np.linalg.norm(p2-q),np.linalg.norm(p3-q); eps=d2*d3/L; a=f @ v; b=sqrt(1-a*a); vh=(v-a*f)/b; wh=np.cross(f,vh)
    R0=1+nu; X=2-(2*ell-eps)/R0; PB=c+C1*X+C2*abs(a)*eps/R0-C4*a*a; lam0=b*c-.62*abs(a); E0=0
    for p in (p2,p3):
        o=p-n; w=abs(o @ wh); D=hypot(o @ vh,o @ wh); E0=max(E0,.5*w*w*kap(D/R0)/R0**2)
    Bax=-b*nu+R0*PB-ell*lam0*E0-c
    if 1-(ell-eps)/R0>.25 or eps/R0>.17 or abs(a)>.3: Bax=9.
    r=[Bax]
    for p in (p2,p3):
        B,e=seg(p1,p,v); r.append(B if abs(e[0])<=.3 and e[1]<=.25 and e[2]<=.17 else 9.)
    return min(r)/eps,r,eps,(d2,d3,a,nu)
def pts(z):
    a0,h1,w1,h2,w2,h3,w3=z
    v=np.array([a0,sqrt(1-a0*a0),0]); P=[]
    for i,(h,w) in enumerate(((h1,w1),(h2,w2),(h3,w3))):
        D=hypot(h,w)
        if D>1 or h<-.025 or w*w*kap(D)>.00582: return None
        s=sqrt(1-D*D); P.append(np.array([s if i==0 else -s,h,w]))
    return P,v
def F(z):
    if abs(z[0])>.1021: return -9
    q=pts(z)
    if q is None: return -9
    r=evalB(*q); return -9 if r is None else r[0]
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); best=[]; cnt=0
    for it in range(60000):
        s=10**rng.uniform(-2.5,0); g=lambda t: rng.uniform(-1,1)*t*s
        z=[rng.uniform(-.1021,.1021),max(g(.05),-.025),g(.3),max(g(.05),-.025) if rng.uniform()<.6 else rng.uniform(0,1),g(.4),max(g(.05),-.025),g(.4)]
        b=F(z)
        if b>-9: cnt+=1; best.append((b,z))
    best.sort(key=lambda t:-t[0]); out=[]
    for b,z in best[:25]:
        sc=np.maximum(np.abs(z),1e-4); r=minimize(lambda q:-F(q*sc),np.array(z)/sc,method='Nelder-Mead',options=dict(maxiter=900,xatol=1e-7,fatol=1e-10)); out.append((-r.fun,(r.x*sc)))
    out.sort(key=lambda t:-t[0]); print('accepted',cnt,'random',[round(float(b[0]),4) for b in best[:3]],'optimised',[(round(float(o[0]),5),np.round(o[1],4).tolist()) for o in out[:2]],flush=True)
