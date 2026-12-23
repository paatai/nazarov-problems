# Curated by Paata Ivanisvili
# Slabs c1<=c<=c2, v1<=v0<=v2, o1<=w0/v0^3<=o2: adaptive search (a slab is stored only after the verification with verify3.verify_slab) and exact check of the covering.
#   python3 slabs.py search n dir processes '{"scale":[.05,.12,.1],"cmax":1.46,"near":[[c1,c2,wm],...]}'
#   python3 slabs.py cover n dir cmax wmax     (corner_*.json, strips_n*.txt, slabs_n*.txt in dir)
import sys, os, json, copy, time, glob
os.environ.setdefault('OMP_NUM_THREADS','1')
from multiprocessing import Pool
from fractions import Fraction as Fr
from search5 import *
WMAX={5:3.3,7:4.4,8:4.9,9:5.35,10:5.8,11:6.25,12:6.6,13:6.95}
def empty(n,d):
    c1,c2,v1,v2,o1,o2=d
    return v1>c2**n*(1+1e-12) or qe(n)*c2/v1<.5-1e-12 or qe(n)*c1/v2>gn(n)+1e-12 or o1*v1**3>WMAX[n] or rlo(n,c1,v1,o1*v1**3)>=1
def innear(d,near):
    c1,c2,v1,v2,o1,o2=d; a=c1; w=o2*v2**3
    for p,q,wm in sorted(near):
        if w<=wm and p<=a<q: a=q
        if a>=c2: return True
    return False
def one(a):
    n,d0,scale,near,out,tl,tmin,sets=a; t0=time.time(); todo=[d0]; nd=ns=0; bad=[]
    while todo:
        if time.time()-t0>tl: bad+=todo; break
        d=list(todo.pop()); 
        if empty(n,d) or innear(d,near): continue
        d=tuple(d); wid=[(d[2*i+1]-d[2*i])/scale[i] for i in range(3)]; ok=False
        if max(wid)<=1.01:
            for pw in sets:
                x,m=cut(n,d,'slab',rounds=3,NR=20,NH=7,want=.3,pw=pw)
                if x=='empty': ok=True; break
                if isinstance(x,dict) and x['t']>tmin and m is not None and m<0:
                    r=V3.verify_slab(copy.deepcopy(x),depth=2)
                    if r[0]: ok=True; open(out,'a').write(json.dumps(x)+'\n'); nd+=1; break
                if isinstance(x,dict) and x['t']<-.02: break
        if ok: continue
        j=int(np.argmax(wid)); ns+=1
        if max(wid)<.03: bad.append(d); continue
        m=(d[2*j]+d[2*j+1])/2; p,q=list(d),list(d); p[2*j+1]=m; q[2*j]=m; todo+=[tuple(p),tuple(q)]
    return d0,nd,ns,bad,round(time.time()-t0)
def search(n,dr,P,cfg):
    s=cfg['scale']; cmin,cmax=cfg.get('cmin',1.),cfg['cmax']; T=[]; nc=max(1,round((cmax-cmin)/s[0])); cs=np.linspace(cmin,cmax,nc+1); f=os.path.join(dr,'slabs_n%d.txt'%n); sets=[[n-1,n+2]+list(z) for z in cfg.get('sets',[[-(n-2),int(2.5*n)],[-4]])]; t0=time.time()
    for a,b in zip(cs[:-1],cs[1:]):
        for i in range(60):
            for j in range(80):
                d=(float(a),float(b),1+i*s[1],1+(i+1)*s[1],1+j*s[2],1+(j+1)*s[2])
                if not empty(n,d) and not innear(d,cfg['near']): T.append((n,d,s,cfg['near'],f,cfg.get('tl',900),cfg.get('tmin',4e-4),sets))
    print('initial slabs',len(T),flush=True); op=[]; k=0; tot=0
    with Pool(P) as pool:
        for r in pool.imap_unordered(one,T[::-1]):
            k+=1; op+=r[3]; tot+=r[1]
            if k%5==0 or r[3]: print('%5d s  %d/%d certificates %d, last %s nd %d ns %d open %d %s (%s s)'%(time.time()-t0,k,len(T),tot,[round(z,4) for z in r[0]],r[1],r[2],len(r[3]),r[3][:1],r[4]),flush=True)
    print('finished: certificates',tot,'open',len(op),op[:6],round(time.time()-t0),'s',flush=True); json.dump(op,open(os.path.join(dr,'open_n%d.json'%n),'w'))
if __name__=='__main__':
    n=int(sys.argv[2]); dr=sys.argv[3]; os.makedirs(dr,exist_ok=True)
    if sys.argv[1]=='search': search(n,dr,int(sys.argv[4]),json.loads(sys.argv[5]))
