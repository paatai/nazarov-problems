# Curated by Paata Ivanisvili
# Floating-point sanity check (not used in the proofs).
import numpy as np, sys
from lib3 import *
rng=np.random.default_rng(int(sys.argv[1])); target=int(sys.argv[2])
bad=0; cnt=0; tot=0; badT=0
def inT(x,A):
    s=np.sign(np.linalg.det(np.array(A)))
    return all(s*np.linalg.det(np.array([A[i],A[(i+1)%3],x]))>0 for i in range(3))
def flow_end(x,A):
    # integrate -grad U (normalised) to a point of A
    h=0.01
    for it in range(20000):
        f=lambda y:(lambda v:v/np.linalg.norm(v))(X(unit(y),A))
        dmin=min(np.linalg.norm(x-a) for a in A)
        if dmin<0.03: return int(np.argmin([np.linalg.norm(x-a) for a in A]))
        k1=f(x);k2=f(x+h/2*k1);k3=f(x+h/2*k2);k4=f(x+h*k3)
        x=unit(x+h/6*(k1+2*k2+2*k3+k4))
    return -1
endbad=0; ends=0
while cnt<target:
    A=[unit(rng.normal(size=3)) for _ in range(3)]
    if rng.random()<0.5: A=[unit(a-rng.uniform(0.3,1)*sum(A)/3) for a in A]
    cr=crit(A,30); cnt+=1
    for p,w,V in cr:
        sad=w[1]>0; t=inT(p,A); 
        if sad and not t: badT+=1
        if not t: continue
        dist=[np.arccos(np.clip(p@a,-1,1)) for a in A]
        for k in range(3):
            a=A[k]; b,c=[i for i in range(3) if i!=k]
            far,near=(b,c) if dist[b]>dist[c] else (c,b)
            n=unit(np.cross(p,a)); n=n*np.sign(n@A[far])     # n points to the far side
            e=unit(a-(a@p)*p)
            for t1 in np.linspace(0.02,0.98,25)*dist[k]:
                tot+=1; x=p*np.cos(t1)+e*np.sin(t1)
                if n@X(x,A)<=0: bad+=1
            # opposite ray up to the side bc
            m=np.cross(A[b],A[c]); m*=np.sign(m@p)
            ts=np.linspace(0,np.pi,2000)[1:]; xs=np.outer(np.cos(ts),p)-np.outer(np.sin(ts),e)
            i=np.argmax(xs@m<0); tq=ts[i]
            for t1 in np.linspace(0.02,0.98,25)*tq:
                tot+=1; x=p*np.cos(t1)-e*np.sin(t1)
                if n@X(x,A)>=0: bad+=1
        if sad and cnt<=40:
            o=np.argsort(dist)[:2]
            ed=V[:,0]          # most negative eigenvalue: descending direction
            r={flow_end(unit(p+1e-3*sg*ed),A) for sg in (1,-1)}; ends+=1
            if r!=set(int(i) for i in o): endbad+=1; print('end mismatch',r,o)
print('configs',cnt,'sign tests',tot,'violations',bad,'saddles outside T',badT,'separatrix tests',ends,'mismatch',endbad)
