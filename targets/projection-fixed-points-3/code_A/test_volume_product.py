# Curated by Paata Ivanisvili
import numpy as np, itertools
nt,nph=240,480; t,wt=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*(np.arange(nph)+.5)/nph
X=np.stack([np.outer(np.sqrt(1-t*t),np.cos(ph)),np.outer(np.sqrt(1-t*t),np.sin(ph)),np.outer(t,np.ones(nph))],-1).reshape(-1,3); W=np.repeat(wt,nph)*2*np.pi/nph
Q=np.linalg.qr(np.random.default_rng(3).normal(size=(3,3)))[0]; X=X @ Q
def red(z):
    out=[]
    for v in z:
        for w in out:
            if np.linalg.norm(np.cross(v,w[0]))<1e-9*np.linalg.norm(v)*np.linalg.norm(w[0]): w[0]=w[0]*(1+np.linalg.norm(v)/np.linalg.norm(w[0])); break
        else: out.append([v.copy()])
    return np.array([w[0] for w in out])
def cr(z):
    i,j=np.triu_indices(len(z),1); c=np.cross(z[i],z[j]); return red(c[np.linalg.norm(c,axis=1)>1e-12])
def sup(z):
    h=np.zeros(len(X)); 
    for v in z: h+=np.abs(X @ v)
    return h
def info(z):
    b=4*cr(z); vK=8/3*np.abs(cr(z) @ z.T).sum()*1.0; vN=8/3*np.abs(cr(b) @ b.T).sum(); IK=W @ sup(z)**-3./3; IN=W @ sup(b)**-3./3
    return vN/vK**2, vK*IK, vN*IN, vN*IN/(vK*IK)-1
# note: cr() merges parallel products, |K| = 8 sum_{i<j<k}|det| = (8/3) sum_{pairs} |c.z|
ph5=(1+5**.5)/2
c3=[np.array(v,float) for v in [(1,0,0),(0,1,0),(0,0,1)]]; d4=[np.array(v,float) for v in [(1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)]]; f6=[np.array(v,float) for v in [(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]]
i6=[np.array(v) for v in [(0,1,ph5),(0,1,-ph5),(1,ph5,0),(1,-ph5,0),(ph5,0,1),(-ph5,0,1)]]
i10=d4+[np.array(v) for v in [(0,1/ph5,ph5),(0,1/ph5,-ph5),(1/ph5,ph5,0),(1/ph5,-ph5,0),(ph5,0,1/ph5),(-ph5,0,1/ph5)]]
S={'3':c3,'4':d4,'6':f6,'3+4':c3+d4,'3+6':c3+f6,'4+6':d4+f6,'3+4+6':c3+d4+f6,'ico6':i6,'ico10':i10,'ico6+10':i6+i10}
for k,z in S.items(): print(k,'P %.5f VP(K) %.6f VP(PiK) %.6f  rel %.3e'%info(np.array(z)))
for s in (.1,.3,.6,1.5,3): print('3+%.1f*6'%s,'P %.5f VP(K) %.6f VP(PiK) %.6f  rel %.3e'%info(np.array(c3+[s*v for v in f6])))
for s in (.1,.3,.6,1.5,3): print('4+%.1f*6'%s,'P %.5f VP(K) %.6f VP(PiK) %.6f  rel %.3e'%info(np.array(d4+[s*v for v in f6])))
