# Curated by Paata Ivanisvili
# Test of the inequality  Q(K) = int per_K * C^{-1}(||.||_K) dsigma - 4 avg(||.||_K) avg(per_K) >= 0  for smooth symmetric convex bodies K in R^3.
import numpy as np
from scipy.special import eval_legendre
L=48
x,wx=np.polynomial.legendre.leggauss(L+2); nph=2*(L+2); ph=np.arange(nph)*2*np.pi/nph
X,PH=np.meshgrid(x,ph,indexing='ij'); S=np.sqrt(1-X**2)
U=np.stack([S*np.cos(PH),S*np.sin(PH),X],-1).reshape(-1,3); W=(wx[:,None]*np.ones(nph)*2*np.pi/nph).ravel()
def alp(L,x):
    P=np.zeros((L+1,L+1,len(x))); s=np.sqrt(1-x**2); P[0,0]=np.sqrt(1/(4*np.pi))
    for m in range(1,L+1): P[m,m]=-np.sqrt((2*m+1)/(2*m))*s*P[m-1,m-1]
    for m in range(L): P[m+1,m]=np.sqrt(2*m+3)*x*P[m,m]
    for m in range(L+1):
        for l in range(m+2,L+1):
            a=np.sqrt((4*l*l-1)/(l*l-m*m)); b=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)); P[l,m]=a*(x*P[l-1,m]-b*P[l-2,m])
    return P
PL=alp(L,x)
def sht(f):
    F=np.fft.fft(f.reshape(L+2,nph),axis=1)*2*np.pi/nph
    c=np.zeros((L+1,2*L+1),complex)
    for m in range(-L,L+1):
        am=abs(m); c[am:,m+L]=PL[am:,am]@(F[:,m%nph]*wx)
    return c
pk0=np.array([eval_legendre(k,0.0) for k in range(L+1)])
ck=np.array([2*np.pi*pk0[k]/(2-k*(k+1)) if k%2==0 else np.inf for k in range(L+1)])
NT=256; tt=np.arange(NT)*2*np.pi/NT
def frames(U):
    a=np.where(np.abs(U[:,[2]])<0.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); e1=np.cross(a,U); e1/=np.linalg.norm(e1,axis=1,keepdims=True); return e1,np.cross(U,e1)
E1,E2=frames(U)
TH=np.cos(tt)[None,:,None]*E1[:,None,:]+np.sin(tt)[None,:,None]*E2[:,None,:]; TA=-np.sin(tt)[None,:,None]*E1[:,None,:]+np.cos(tt)[None,:,None]*E2[:,None,:]
def Q(norm):
    p,g=norm(TH); pt=(g*TA).sum(-1); per=(np.sqrt(p**2+pt**2)/p**2).mean(1)*2*np.pi
    p0,_=norm(U); cp=sht(p0); cP=sht(per)
    T=np.array([(cP[k]*np.conj(cp[k])).sum().real for k in range(L+1)])
    ev=np.arange(2,L+1,2); q=(T[ev]/ck[ev])
    ratio=q.sum()/(np.array([(abs(cp[k])**2).sum() for k in ev]).sum()*4)
    osc=per.std()/per.mean()
    return q.sum()/(np.pi*4),ratio,osc,p0.max()/p0.min(),q[-4:].sum()/q.sum(),q[:4]
def Lq(V,q,eps=0.0):
    V=np.array(V,float)
    def norm(x):
        s=x@V.T; a=(np.abs(s)**q); r=np.linalg.norm(x,axis=-1); T=a.sum(-1)+eps*r**q; p=T**(1/q)
        g=((np.sign(s)*np.abs(s)**(q-1))@V+eps*(r**(q-2))[...,None]*x)*(p**(1-q))[...,None]
        return p,g
    return norm
if __name__=="__main__":
    rng=np.random.default_rng(0); I=np.eye(3)
    tests=[("ellipsoid 1,1,2",Lq(np.diag([1,1,.5]),2)),("ellipsoid 1,1,1/2",Lq(np.diag([1,1,2.]),2)),("ellipsoid 1,1.5,3",Lq(np.diag([1,1/1.5,1/3.]),2)),
     ("l4 ball",Lq(I,4)),("l8 ball",Lq(I,8)),("l_1.5 ball",Lq(I,1.5)),("octahedron-like q=8",Lq([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1]],8)),
     ("cuboctahedron-like",Lq([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]],8)),("prism",Lq([[1,0,0],[.5,.8660254,0],[-.5,.8660254,0],[0,0,1]],8)),("flat box 1,1,.4",Lq(np.diag([1,1,2.5]),8)),("long box 1,1,2.5",Lq(np.diag([1,1,.4]),8))]
    for n,f in tests:
        r=Q(f); print(f"{n:24s} Q={r[0]:.5f} ratio={r[1]:.3f} rms osc per={r[2]:.4f} pmax/pmin={r[3]:.3f} tail={r[4]:.1e} q_k={np.round(r[5],4)}",flush=True)
    for i in range(12):
        m=rng.integers(3,9); V=rng.normal(size=(m,3)); V/=np.linalg.norm(V,axis=1,keepdims=True); V*=rng.uniform(.6,1.2,size=(m,1)); q=rng.choice([4,6,8])
        r=Q(Lq(V,q,0.02)); print(f"random m={m} q={q}            Q={r[0]:.5f} ratio={r[1]:.3f} rms osc per={r[2]:.4f} pmax/pmin={r[3]:.3f} tail={r[4]:.1e}",flush=True)
