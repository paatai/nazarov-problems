# Curated by Paata Ivanisvili
# Sanity test (floating point, not part of the proof): every certificate used in 7.2 versus the primal conic program (package cvxpy)
import sys,math,statistics
import numpy as np, cvxpy as cp
import prog_D
from prog_D import *
from multiprocessing import Pool
def primal(k,mu,d,h,N=60):
    s,c=math.sin(d),math.cos(d); obj=2/3*s*s*c-2*mu; cons=[]; tops=[]
    for y0 in (s,-s):
        y=y0+(h-y0)*(1-np.cos(np.linspace(0,math.pi,N+1)))/2; x=cp.Variable(N+1); dy=np.diff(y)
        cons+= [x[0]==c, x<=np.sqrt(np.maximum(1-y*y,0))]
        sl=cp.multiply(cp.diff(x),1/dy); cons.append(cp.diff(sl)<=0)
        ln=cp.sum(cp.norm(cp.vstack([dy,cp.diff(x)]),axis=0))
        # exact moment of piecewise linear x: int (y-k)x
        a,b=y[:-1]-k,y[1:]-k; w0=dy*(2*a+b)/6; w1=dy*(a+2*b)/6
        obj=obj-mu*ln+w0 @ x[:-1]+w1 @ x[1:]; tops.append(x[N])
    w=tops[0]+tops[1]; cons.append(w>=0); obj=obj-mu*w
    p=cp.Problem(cp.Maximize(obj),cons); p.solve(solver=cp.CLARABEL); return p.value
REC=[]
_v=prog_D.verify
def rec(k,mu,d,hm,data):
    v=_v(k,mu,d,hm,data); REC.append((k,mu,d,hm,float(v.upper()))); return v
prog_D.verify=rec
def one(r):
    k,mu,d,hm,V=r; best=-9
    for u in (0,0.15,0.3,0.45,0.6,0.75,0.9,1.0):
        h=hm+(1-hm)*u
        try: p=primal(k,mu,d,h,40)
        except Exception as e: p=None
        if p is not None and p>best: best=p; bh=h
    return V-best,V,best,bh,k,mu,d
if __name__=="__main__":
    runs=[("0.0838715",0.1,1.165,0.02),("0.0838715",0.05,0.1,0.005),("0.0838715",0.03,0.05,0.003),("0.0838715",0.02,0.03,0.0015),("0.08388",0.0,0.02,0.002)]
    for r,d0,d1,D in runs:
        ratio=float(r); m=max(1,math.ceil((d1-d0)/(2*D)-1e-9)); D2=(d1-d0)/(2*m)*1.0000001
        js=[(ratio,d0+(2*i+1)*(d1-d0)/(2*m),D2) for i in range(m)]
        if d0==0.0: js=[(ratio,0.0,D2)]+[(ratio,(2*i)*(d1-d0)/(2*m),D2) for i in range(1,m+1)]
        for j in js: assert cover(j)[4]>0
    print("certificates recorded",len(REC),flush=True)
    with Pool(8) as p: out=p.map(one,REC,chunksize=8)
    out.sort(); print("min gap",out[0]); print("max gap",out[-1]); print("median gap",statistics.median(x[0] for x in out)); print("negative gaps",sum(x[0]<0 for x in out))
