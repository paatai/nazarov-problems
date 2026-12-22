# Curated by Paata Ivanisvili
# Two-stage covering of the parameters by cells (floating point, grid only; not a proof).  usage: run_cover.py n stage lo hi seconds out.jsonl Lambda0 [e_min,e_max]
# stage 1: isotropic position (x0 = infinity), lo <= lambda <= hi;  stage 2: position with x0 = 1.3, bodies with isotropic value <= Lambda0.
import sys,time,json
from p8_transport import *
n,stage,lo,hi,tmax,out=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
L0=float(sys.argv[7]) if len(sys.argv)>7 else 1.2; ER=tuple(float(t) for t in sys.argv[8].split(',')) if len(sys.argv)>8 else (.6,1.); x0=1.3 if stage==2 else 50.; G,S,fk=Geo(n),Sph(n),FK(n); t0=time.time(); c0=.004; sc=np.array([.03,.8,.010,.016])
def width(b): (l,T,m,e)=b; return np.array([l[1]-l[0],np.log((T[1]+c0)/(T[0]+c0)),m[1]-m[0],e[1]-e[0]])/sc
def split(b,i):
    A=[tuple(t) for t in b]; B=list(A); a,c=A[i]; mid=(a+c)/2 if i!=1 else np.sqrt((a+c0)*(c+c0))-c0; A[i]=(a,mid); B[i]=(mid,c); return [A,B]
Tmax=lambda l: (L0**n*l**(1.-n)-l)/n
def excluded(b):
    l,T,m,e=b
    if m[1]<(l[1]+T[1])**-.5: return 'hoelder'
    if stage==2 and T[0]>Tmax(l[0]): return 'covariance'
    if l[1]<(1-n/(n+2)*x0**-2*T[1])**((n+2)/n): return 'hoelder2'
    return None
f=open(out,'a'); pool=[]; tot=dict(closed=0,lp=0,fail=0,free=0)
def log(d): f.write(json.dumps(d)+'\n'); f.flush()
edges=np.arange(lo,hi-1e-9,.02 if (stage==2 or hi<1.3) else .06); edges=np.r_[edges,hi][::-1]
for l2,l1 in zip(edges[:-1],edges[1:]):
    root=[(l1,l2),(0.,max(Tmax(l1),.01) if stage==2 else 0.),((l2+(Tmax(l1) if stage==2 else 0))**-.5,1.),ER]; st=[root]; ts=time.time(); cnt=dict(closed=0,lp=0,fail=0,free=0)
    while st:
        if time.time()-t0>tmax: log(dict(timeout=[l1,l2],left=len(st),cnt=cnt)); print('TIMEOUT in slab',l1,l2,cnt,'left',len(st)); sys.exit()
        b=st.pop()
        if excluded(b): cnt['free']+=1; continue
        w=width(b)
        if stage==1: w[1]=0
        if w.max()>(6 if stage==2 else 12): st+=split(b,int(np.argmax(w))); continue
        q=CellH(G,S,fk,*b,x0=x0,NG=24,NA=22,eps=(.12,.5)); r=q.solve(iters=50,cuts=pool,tl=5.); cnt['lp']+=1
        if r is not None and r>0:
            cnt['closed']+=1; log(dict(cell=[list(map(float,t)) for t in b],tau=None if r is None else float(q.tau)))
            if r: pool=[c for c,y in zip(q.cuts,q.y[-len(q.cuts):]) if y>1e-7][:8]
            continue
        if w.max()<.35: cnt['fail']+=1; log(dict(fail=[list(map(float,t)) for t in b])); print('  FAIL',[tuple(np.round(t,4)) for t in b],flush=True); continue
        st+=split(b,int(np.argmax(w)))
    for k in tot: tot[k]+=cnt[k]
    print('n',n,'stage',stage,'slab [%.3f,%.3f]'%(l1,l2),cnt,'%.0fs'%(time.time()-ts),flush=True); log(dict(slab=[float(l1),float(l2)],cnt=cnt))
print('done',tot,'%.0fs'%(time.time()-t0))
