# Curated by Paata Ivanisvili
# PLANAR_LOWER.md, Section 7: direct maximization of F_lambda over convex arcs with free vertices (class K of Section 3), compared with the upper bound of lower.cpp for the same (rho0,R,r*)
# usage: g++ -O3 -march=native -ffp-contract=off -DNLAM=32 -DMUSTAR=0.56 -o lowerT lower_test.cpp; python3 direct_maximization.py seed number 0.56 [box rho0-,rho0+,R-,R+,r*-,r*+]
import numpy as np, subprocess, sys
from scipy.spatial import ConvexHull
rng=np.random.default_rng(int(sys.argv[1])); NS=int(sys.argv[2]); MU=float(sys.argv[3]); M=np.sqrt(np.pi**2/4-1); lam=.4+4*np.arange(32)/31
def beta(v):
    b=np.sqrt(max(np.pi**2/4-v*v,1)); K=np.pi/2*(1-1/b)
    if K>=np.pi/2-1: return MU
    lo,hi=0,np.pi/2
    for _ in range(60):
        m=(lo+hi)/2
        if m-np.sin(m)<K: lo=m
        else: hi=m
    return max(MU,b*np.cos(hi))
def I(a,b):
    d=b[0]-a[0]; c=a[1]*b[0]-a[0]*b[1]
    return c*(1/a[0] if abs(d)<1e-9 else np.log(b[0]/a[0])/d)
def arc(pts):
    # upper right hull from A0 to -A0: monotone in angle, convex (clockwise)
    P=sorted(pts,key=lambda p:np.arctan2(p[0],p[1])); st=[]
    for p in P:
        while len(st)>=2 and (st[-1][0]-st[-2][0])*(p[1]-st[-1][1])-(st[-1][1]-st[-2][1])*(p[0]-st[-1][0])>=-1e-15: st.pop()
        st.append(p)
    return st
def F(pts,r0,l):
    c=arc(pts); L=0; a=0
    if len(c)<3: return -99
    for x,y in zip(c,c[1:]): L+=np.hypot(x[0]-y[0],x[1]-y[1])
    a=r0*np.log(c[1][0]/(2*r0))+r0*np.log(c[-2][0]/(2*r0))+sum(I(x,y) for x,y in zip(c[1:-1],c[2:-1]))
    return l*L-a
B=[MU,M,1,M,0,90] if len(sys.argv)<5 else [float(x) for x in sys.argv[4].split(',')]      # box for rho0, R, r* (degrees)
samp=[]
while len(samp)<NS:
    r0=rng.uniform(B[0],B[1]); R=rng.uniform(max(1,r0,B[2]),B[3]); rs=np.pi/180*rng.uniform(B[4],B[5]); be=beta(R); tm=np.sqrt(max(0,r0*r0/MU/MU-1))
    if R*np.cos(rs)-r0>tm*R*np.sin(rs) or 1/r0>np.sin(rs)/be+np.cos(rs)/R: continue
    samp.append((r0,R,rs,be,tm))
out=subprocess.run(['./lowerT','T','0.0105'],input='\n'.join('%.12f %.12f %.12f'%s[:3] for s in samp),capture_output=True,text=True).stdout.strip().split('\n')
mind=9; ds=[]
for (r0,R,rs,be,tm),o in zip(samp,out):
    o=[float(x) for x in o.split()]
    if o[0]: continue
    V=(R*np.sin(rs),R*np.cos(rs)); P=(be*np.cos(rs),-be*np.sin(rs)); fix=[(0.,r0),(0.,-r0),V,P]
    def clip(p):
        z,s=max(p[0],1e-6),p[1]; s=min(max(s,-r0-z),r0+tm*z); n=np.hypot(z,s)
        if n>R: z,s=z*R/n,s*R/n
        return (z,s)
    ok=lambda p: p[1]>=-r0-p[0]-1e-12 and p[1]<=r0+tm*p[0]+1e-12 and np.hypot(*p)<=R+1e-12
    for li in rng.choice(32,3,replace=False):
        l=lam[li]; best=F(fix,r0,l)
        for st in range(6):
            k=rng.integers(1,5); q=[]
            while len(q)<k:
                a=rng.uniform(0,np.pi); x=R*(1 if rng.random()<.7 else rng.uniform(.5,1)); p=(x*np.sin(a),x*np.cos(a))
                if ok(p): q.append(p)
            f=F(fix+q,r0,l); h=.2
            while h>1e-4:
                imp=False
                for _ in range(12):
                    i=rng.integers(k); p=(q[i][0]+h*rng.normal(),q[i][1]+h*rng.normal()); p=clip(p)
                    if not ok(p): continue
                    q2=q[:i]+[p]+q[i+1:]; g=F(fix+q2,r0,l)
                    if g>f: f,q,imp=g,q2,True
                if not imp: h/=2
            best=max(best,f)
        d=o[2+li]-best; ds.append(d)
        if d<mind: mind=d; arg=(r0,R,rs*180/np.pi,l,best,o[2+li])
ds=np.array(ds); print(len(ds),'cases; bound - found: min %.5f, median %.5f, 90%% %.5f'%(mind,np.median(ds),np.quantile(ds,.9)),'at rho0=%.4f R=%.4f r*=%.2f lam=%.2f found %.5f bound %.5f'%arg)
