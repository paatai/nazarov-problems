# Curated by Paata Ivanisvili
# Coordinates (c,v,o), v=v0, o=w0/v0^3>=1.  For fixed (c,v): r^2=o*A(c,v), R^2=o*B(c,v); A and B increase in c and in v (Section 3 of the report).
# Items: near [c1,c2,wm] (all v, w0<=wm), slab [c1,c2,v1,v2,o1,o2], band [c1,c2,r,R] with wl (all v0>=1, w0>=wl, r(c,v0,w0)>=r, R(c,v0,w0)<=R).
#   python3 bands.py search n dir processes '{"c":[c0,c1],"dc":0.02,"f":1.08,"sets":[[[-4,6,30],100,2],[[-8,4,20],100,2]]}'    greedy filling of the gaps; every band is stored only after its rigorous verification
#   python3 bands.py cover n dir cmax wmax [nochord]                                                       exact check of the covering
#   python3 bands.py verify n dir processes                                                                rigorous verification of all stored certificates
import sys, os, json, copy, time, glob
os.environ.setdefault('OMP_NUM_THREADS','1')
from multiprocessing import Pool
from fractions import Fraction as Fr
from functools import lru_cache
import verify3 as V3
V=V3.V; TOL=Fr(1,10**9); CHORD=not 'nochord' in sys.argv; MOMENT=not 'nomoment' in sys.argv      # nochord: the covering is checked without the moment inequality for w0
@lru_cache(maxsize=None)
def Alo(n,c,v): return v*v/((n+2)*V.Tmax_up(n,V.qstar(n)[0]*c/v))          # lower bound for r^2/o on [c,..)x[v,..)
@lru_cache(maxsize=None)
def Bhi(n,c,v): v=min(v,2*V.qstar(n)[1]*c); return v*v/((n+2)*V.Tmin_lo(n,min(V.qstar(n)[1]*c/v,V.gmax(n))))    # upper bound for R^2/o on (..,c]x(..,v]; v0<=2q*c always
def chord(n,ca,cb,va,vb):
    """w0<=(R^2+Rr+r^2)v0-Rr(R+r): convexity of rho^3 on [r,R] and the probability measure rho^(n-1)dsigma with the mean v0.  With r^2>=o a^2, R^2<=o b^2 this is an upper bound for o"""
    a,b=V.isq(Alo(n,ca,va)),V.isq(Bhi(n,cb,vb),True); return max(Fr(0),((a*a+a*b+b*b)*vb-va**3)/(a*b*(a+b)))**2
def wmax_num(n,v,R):
    """largest E rho^(n+2) for numbers 0<rho<=R with E rho^(n-1)=1, E rho^n=v: two values x and R (numerical)"""
    m=n-1
    if v<=1: return 1.,1.
    f=lambda x:((R**m-1)*x**n+(1-x**m)*R**n)/(R**m-x**m)-v; lo,hi=0.,1.
    if f(0.)<=0: return R**3,0.
    for _ in range(60):
        x=(lo+hi)/2
        if f(x)>0: lo=x
        else: hi=x
    p=(1-x**m)/(R**m-x**m); return (1-p)*x**(n+2)+p*R**(n+2),x
def wmax_up(n,v,R,x):
    """exact upper bound: F=al+be rho^m+ga rho^(m+1)-rho^(m+3), m=n-1, with a double zero at x and a zero at R.  F has 4 terms, so by Descartes' rule at most 3 positive zeros; F<0 for large rho, hence F>=0 on (0,R], and w0<=al+be+ga v0"""
    m=n-1; x=Fr(round(x*2**30),2**30); R=Fr(int(R*2**40)+1,2**40); assert 0<x<R; X,Y=x**m,R**m
    ga=(Y*R**3-X*x**3-(m+3)*x**3*(Y-X)/m)/((Y*R-X*x)-(m+1)*x*(Y-X)/m); be=((m+3)*x**3-ga*(m+1)*x)/m; al=X*x**3-be*X-ga*X*x; assert ga>0; return al+be+ga*v
@lru_cache(maxsize=200000)
def mend(n,cb,va,vb,end):
    """number e<=end such that no solution has c<=cb, va<=v0<=vb, e<=o<=end (o=w0/v0^3), because w0>=o va^3 is larger than the bound wmax_up(vb,R), R^2<=o B"""
    B=Bhi(n,cb,vb); Bf,a3,vf,E=float(B),float(va)**3,float(vb),float(end); D=lambda o,q:o*a3-wmax_num(n,vf,(q*Bf)**.5)[0]
    if end<=1 or D(E,E)<=0: return end
    lo,hi=1.,E
    if D(lo,lo)>0: hi=1.
    else:
        for _ in range(40):
            z=(lo+hi)/2
            if D(z,z)>0: hi=z
            else: lo=z
    e=min(E,hi+max(1e-3,.02*(E-hi))); o=e; k=0; e1=Fr(e)
    while o<E:
        p,q=o,E
        if D(o,E)<=1e-9:
            for _ in range(30):
                z=(p+q)/2
                if D(o,z)>1e-6: p=z
                else: q=z
        else: p=E
        k+=1
        if p-o<1e-6 or k>200: return end
        P=end if p>=E else Fr(p); R=float(V.isq(P*B,True))*(1+1e-13); x=wmax_num(n,vf,R)[1]
        if not wmax_up(n,vb,R,min(max(x,1e-3),.999999))<Fr(o)*va**3: return end
        o=p
    return min(end,e1)
def items(n,dr):
    out=[]
    for f in sorted(glob.glob(os.path.join(dr,'corner_n%d*.json'%n))): x=json.load(open(f)); out.append(('near',Fr(1),Fr(x['c0']),Fr(x['wm'])))
    rd=lambda s:[json.loads(z) for z in open(os.path.join(dr,s))] if os.path.exists(os.path.join(dr,s)) else []
    for x in rd('strips_n%d.txt'%n): out.append(('near',Fr(x['c1']),Fr(x['c0']),Fr(x['wm'])))
    for x in rd('slabs_n%d.txt'%n): out.append(('slab',)+tuple(Fr(z) for z in x['slab']))
    for x in rd('bands_n%d.txt'%n): out.append(('band',)+tuple(Fr(z) for z in x['band'])+(Fr(x['wl']),))
    return out
def ointervals(n,It,ca,cb,va,vb):
    J=[]
    for t in It:
        if t[1]>ca+TOL or t[2]<cb-TOL: continue
        if t[0]=='near': J.append((Fr(0),t[3]/vb**3))
        elif t[0]=='slab':
            if t[3]-TOL<=va and t[4]+TOL>=vb: J.append((t[5]-TOL,t[6]+TOL))
        else: a=max(t[3]**2/Alo(n,ca,va),t[5]/va**3); b=t[4]**2/Bhi(n,cb,vb); J.append((a,b))
    return sorted(J)
def gaps(n,It,ca,cb,va,vb,wmax):
    """uncovered o-intervals over the cell"""
    if va>cb**n or va>=2*V.qstar(n)[1]*cb or vb<V.qstar(n)[0]*ca/V.gmax(n): return []
    end=min(1/Alo(n,ca,va),Fr(wmax)/va**3); x=Fr(1); G=[]
    if CHORD: end=min(end,chord(n,ca,cb,va,vb))
    if MOMENT: end=mend(n,cb,va,vb,end)
    if end<=1: return []
    for a,b in ointervals(n,It,ca,cb,va,vb):
        if a>x: G.append((x,min(a,end)))
        x=max(x,b)
        if x>=end: break
    if x<end: G.append((x,end))
    return [g for g in G if g[1]>g[0]]
def vgrid(n,ca,cb,st):
    v=Fr(1); out=[]
    while v<=cb**n and v<2*V.qstar(n)[1]*cb and Alo(n,ca,v)<1: w=v+st; out.append((v,w)); v=w
    return out
def worker(a):
    from search5 import cut,rlo,Rhi
    n,c1,c2,f0,sets,base,wmax,out,tl=a; t0=time.time(); todo=[(c1,c2)]; new=[]; ns=0; bad=[]; f=f0; order=list(range(len(sets))); st=Fr(1,100); log=[]
    while todo:
        ca,cb=todo.pop(); Ca,Cb=Fr(ca),Fr(cb); It=[t for t in base+new if t[1]<=Cb and t[2]>=Ca]; fail=False
        vs=V.qstar(n)[0]*Cb/V.gmax(n); gr=vgrid(n,Ca,Cb,st); k0=max([i for i,z in enumerate(gr) if z[0]<=vs]+[0]); gr=gr[k0:]+gr[:k0][::-1]      # start where q=g_n at the right end
        for va,vb in gr:
            while True:
                if time.time()-t0>tl: bad.append((ca,cb,float(va))); fail='time'; break
                G=gaps(n,It,Ca,Cb,va,vb,wmax)
                if not G: break
                g1,g2=G[0]; ok=False
                while True:
                    ff=min(f,max(float(g2/g1)*1.0005,1.08))
                    r=float(V.isq(g1*Alo(n,Ca,va)))*(1-1e-13); R=float(V.isq(g1*Fr(ff)*Bhi(n,Cb,vb),True))*(1+1e-13); wl=max(1.,float(g1*va**3)*(1-1e-13)); d=(ca,cb,r,R,wl,0.)
                    for i in list(order):
                        x,m=cut(n,d,'band',rounds=3,NR=22,NH=8,want=.3,pw=[n-1,n+2]+list(sets[i][0]),th2=True,TH=sets[i][1],smax=sets[i][2]); ns+=1
                        if isinstance(x,dict) and x['t']>1e-5 and m is not None and m<0:
                            q=V3.verify_band(copy.deepcopy(x),big=120000)
                            if q[0]: ok=True; order=[i]+[j for j in order if j!=i]; break
                    if ok: break
                    f=1+(ff-1)*.6
                    if f<1.012: break
                if not ok: fail=True; break
                open(out,'a').write(json.dumps(x)+'\n'); t=('band',)+tuple(Fr(z) for z in x['band'])+(Fr(x['wl']),); new.append(t); It.append(t); f=min(1.6,1+(ff-1)*1.25) if ff>=f*.999 else f
            if fail: break
        if fail=='time': bad+=todo; break
        if fail:
            f=1.05
            if cb-ca<1e-4: bad.append((ca,cb,float(va),float(g1))); continue
            m=(ca+cb)/2; todo+=[(ca,m),(m,cb)]
    return (c1,c2),len(new),ns,bad,round(time.time()-t0)
def search(n,dr,P,cfg):
    from slabs import WMAX
    It=items(n,dr); c0,c1=cfg['c']; k=max(1,round((c1-c0)/cfg['dc'])); cs=[c0+(c1-c0)*i/k for i in range(k+1)]; cs=sorted(set(cs)|{z for z in cfg.get('cuts',[]) if c0<z<c1}); T=[(n,a,b,cfg.get('f',1.08),cfg['sets'],It,WMAX[n],os.path.join(dr,'bands_n%d.txt'%n),cfg.get('tl',900)) for a,b in zip(cs,cs[1:])]; t0=time.time(); tot=0; op=[]
    with Pool(P) as pool:
        for r in pool.imap_unordered(worker,T): tot+=r[1]; op+=r[3]; print('%5d s'%(time.time()-t0),'c in [%.4f,%.4f] bands %d solves %d open %s (%d s)'%(*r[0],r[1],r[2],r[3],r[4]),flush=True)
    print('finished: bands',tot,'open',op,round(time.time()-t0),'s',flush=True)
def cover(n,dr,cmax,wmax,vst=Fr(1,100)):
    """every admissible (c,v,o) with c<=cmax, w0<=wmax lies in an item or has r>=1"""
    It=items(n,dr); C=sorted({t[1] for t in It}|{t[2] for t in It}|{Fr(1),Fr(cmax)}); C=[c for c in C if 1<=c<=Fr(cmax)]; bad=[]; cells=0
    def rec(ca,cb,va,vb,It_,dep):
        nonlocal cells
        cells+=1; G=gaps(n,It_,ca,cb,va,vb,wmax)
        if not G: return
        if dep>=10: bad.append(tuple(float(z) for z in (ca,cb,va,vb)+G[0])); return
        if dep%3==2: m=(ca+cb)/2; rec(ca,m,va,vb,It_,dep+1); rec(m,cb,va,vb,It_,dep+1)
        else: m=(va+vb)/2; rec(ca,cb,va,m,It_,dep+1); rec(ca,cb,m,vb,It_,dep+1)
    for ca,cb in zip(C,C[1:]):
        It_=[t for t in It if t[1]-TOL<=ca and t[2]+TOL>=cb]; Vb=sorted({t[k] for t in It_ if t[0]=='slab' for k in (3,4)}); g=vgrid(n,ca,cb,vst); P=sorted({a for a,b in g}|{b for a,b in g}|{z for z in Vb if g and z<g[-1][1]})
        if g and cb**n>g[-1][1] and Alo(n,ca,g[-1][1])<1 and g[-1][1]<2*V.qstar(n)[1]*cb: bad.append(('v-grid',float(ca)))
        for va,vb in zip(P,P[1:]): rec(ca,cb,va,vb,It_,0)
    return cells,bad
def vone(a):
    k,x,f=a; s=[]
    if k=='corner': r=V3.verify_cornerg(x,x['x0'],x['D0'],x['sig0'])
    elif k=='strip': r=V3.verify_stripg(x)
    elif k=='slab': r=V3.verify_slab(x,depth=3,stat=s)
    else: r=V3.verify_band(x,depth=3,stat=s)
    return k,r,sum(s),f
def verify(n,dr,P):
    L=[('corner',json.load(open(f)),f) for f in sorted(glob.glob(os.path.join(dr,'corner_n%d*.json'%n)))]
    for k,s in (('strip','strips'),('slab','slabs'),('band','bands')):
        f=os.path.join(dr,'%s_n%d.txt'%(s,n))
        if os.path.exists(f): L+=[(k,json.loads(z),i) for i,z in enumerate(open(f))]
    t0=time.time(); N={}; bad=[]; tot={}
    assert all(x['n']==n for _,x,_ in L)
    with Pool(P) as pool:
        for k,r,s,f in pool.imap_unordered(vone,L):
            N[k]=N.get(k,0)+1; tot[k]=tot.get(k,0)+s
            if k in ('corner','strip'): print(k,f if k=='strip' else os.path.basename(f),r,flush=True)
            if not r[0]: bad.append((k,f,r[1]))
    print('n = %d: checked %s, cells %s, not verified: %s, %d s'%(n,N,tot,bad,time.time()-t0),flush=True)
if __name__=='__main__':
    n=int(sys.argv[2]); dr=sys.argv[3]
    if sys.argv[1]=='search': search(n,dr,int(sys.argv[4]),json.loads(sys.argv[5]))
    elif sys.argv[1]=='verify': verify(n,dr,int(sys.argv[4]))
    else:
        import cover as CV
        cmax,wmax=sys.argv[4],sys.argv[5]; t0=time.time(); print('n = %d: ranges c < %s, w0 < %s: %s'%(n,cmax,wmax,CV.ranges(n,cmax,wmax))); q=V.qstar(n)[0]; print('q >= 1/2 on all slabs:',all(2*q*t[1]>=t[4] for t in items(n,dr) if t[0]=='slab')); k,b=cover(n,dr,Fr(cmax),Fr(wmax)); print('items',{z:sum(t[0]==z for t in items(n,dr)) for z in ('near','slab','band')},'cells',k,'uncovered',len(b),b[:5],'%d s'%(time.time()-t0))
