# Curated by Paata Ivanisvili
# Search for all certificates of one dimension (every certificate is stored only after its rigorous verification with verify3.py).
#   python3 drive5.py n outdir processes [parts]     parts: corner,strips,boxes
import sys, os, json, copy, time
os.environ.setdefault('OMP_NUM_THREADS','1')
from multiprocessing import Pool
from search5 import *
WMAX={5:3.3,7:4.4,8:4.9,9:5.35,10:5.8,11:6.25,12:6.6,13:6.95}; CMAX={5:1.31,7:1.40,8:1.43,9:1.455,10:1.48,11:1.505,12:1.525,13:1.54}
def dom1(n,c1,c2,wm): return (c1,c2,1.,min(c2**n,wm**(1/3)),1.,wm)
def corner(a):
    n,c2,wm=a; kw=dict(a0=2e-3,mm=3e-4,kap=.1) if n==5 else dict(tcap=1.); x,m=cut(n,dom1(n,1.,c2,wm),'corner',rounds=7 if n==5 else 3,**kw)
    if not isinstance(x,dict) or m is None or m>=0: return a,None,'search'
    for x0,D0 in ((.003,.0003),(.002,1e-4),(.001,3e-5)):
        r=V3.verify_cornerg(copy.deepcopy(x),x0,D0,x['sig0'])
        if r[0]: x['x0'],x['D0']=x0,D0; return a,x,r[1]
        if not str(r[1]).startswith(('Hess','Y near','c near')): break
    return a,None,r[1]
def strip(a):
    n,c1,c2,wm=a; x,m=cut(n,dom1(n,c1,c2,wm),'strip',rounds=6 if n==5 else 3,**({} if n==5 else dict(tcap=1.)))
    if not isinstance(x,dict) or m is None or m>=0: return a,None,'search t=%s m=%s'%(x['t'] if isinstance(x,dict) else x,m)
    r=V3.verify_stripg(copy.deepcopy(x)); return a,(x if r[0] else None),r[1]
def boxes(a):
    n,c0,c1,w0,w1,scale,maxw,tmin,out,tl=a; t0=time.time(); todo=[(c0,c1,1.,3.,w0,w1)]; nd=ns=0; q0,G=qe(n),gn(n); bad=[]; tried=0
    while todo:
        if time.time()-t0>tl: bad+=todo; break
        c1_,c2_,v1,v2,w1_,w2_=todo.pop(); v1=max(v1,1.,q0*c1_/G); v2=min(v2,c2_**n,w2_**(1/3)); w1_=max(w1_,v1**3)
        if v1>v2 or w1_>w2_ or rlo(n,c1_,v2,w1_)>=1: continue
        d=(c1_,c2_,v1,v2,w1_,w2_); wid=((c2_-c1_)/scale[0],(v2-v1)/scale[1],(w2_-w1_)/scale[2]); ok=False
        if max(wid)<=maxw:
            tried+=1; x,m=cut(n,d,'box',rounds=3,NR=20,NH=7,want=.3)
            if x=='empty': continue
            if isinstance(x,dict) and m is not None and x['t']>tmin and m<0:
                r=V3.verify_box(x,depth=1); ok=r[0]
                if ok: open(out,'a').write(json.dumps(x)+'\n'); nd+=1; continue
        j=int(np.argmax(wid)); ns+=1
        if wid[j]<.02: bad.append(d); continue
        lo,hi=((c1_,c2_),(v1,v2),(w1_,w2_))[j]; m=(lo+hi)/2; p,q=list(d),list(d); p[2*j+1]=m; q[2*j]=m; todo+=[tuple(p),tuple(q)]
    return a[1:5],nd,ns,tried,bad,round(time.time()-t0)
if __name__=='__main__':
    n=int(sys.argv[1]); d=sys.argv[2]; P=int(sys.argv[3]); parts=sys.argv[4].split(',') if len(sys.argv)>4 else ['corner','strips','boxes']; os.makedirs(d,exist_ok=True); f=lambda s:os.path.join(d,s); t0=time.time(); say=lambda *z:print('%5d s'%(time.time()-t0),*z,flush=True)
    cfg=json.loads(sys.argv[5]) if len(sys.argv)>5 else {}
    with Pool(P) as pool:
        if 'corner' in parts:
            for a,x,msg in pool.imap(corner,[(n,c,w) for c,w in cfg['corner']]):
                say('corner',a,None if x is None else 't %.5f'%x['t'],msg)
                if x: open(f('corner_n%d_%g_%g.json'%a),'w').write(json.dumps(x))
        if 'strips' in parts:
            for a,x,msg in pool.imap(strip,[(n,)+tuple(z) for z in cfg['strips']]):
                say('strip',a,None if x is None else 't %.5f'%x['t'],msg)
                if x: open(f('strips_n%d.txt'%n),'a').write(json.dumps(x)+'\n')
        if 'boxes' in parts:
            tl=cfg.get('tl',1500); T=[(n,)+tuple(z)+(cfg['scale'],cfg['maxw'],cfg['tmin'],f('boxes_n%d.txt'%n),tl) for z in cfg['boxes']]; op=[]
            for r in pool.imap_unordered(boxes,T): say('boxes',*r[:4],'open',len(r[4]),r[4][:2],r[5],'s'); op+=r[4]
            say('all boxes done, open',len(op),op[:5]); json.dump(op,open(f('open_n%d.json'%n),'w'))
