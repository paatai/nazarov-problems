# Curated by Paata Ivanisvili
# Differential test: random changes of single fields of a real record; both checkers against the independent own program (own_check.py, own_ball.py, written from the text).
# Reported: every changed record that a checker accepts and the own program refuses.   usage: PYTHONPATH=<flint> python3 fuzz.py checker1 checker2 certs.jsonl.xz line number_of_changes(0 = complete list for the short fields) seed [processes]
import sys, os, json, lzma, copy, random, io, contextlib, tempfile, multiprocessing as mp, collections
c1,c2,FILE,LINE,NUM,SEED=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); PR=int(sys.argv[7]) if len(sys.argv)>7 else 7
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),c1,c2]; sys.argv=['x',FILE,'0']
import verify_cov as V1, check_cover as CC, verify2_cov as V2, own_check as OC
from flint import fmpq
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'own_ball.py')).read().split("c=lines(sys.argv[1])")[0]; ns={}; exec(src,ns)
L=[json.loads(z) for z in lzma.open(FILE,'rt')]; C0=L[LINE]; n=C0['n']; BALL=C0['type']=='ball'
def paths(o,p=()):
    if isinstance(o,dict):
        for k in o: yield from paths(o[k],p+(k,))
    elif isinstance(o,list):
        if o and p: yield p+('*',)
        for i,z in enumerate(o): yield from paths(z,p+(i,))
    else: yield p
PA=[p for p in paths(C0) if p[0] not in ('n','type','local','id')]
def group(p): return tuple(z for z in p if not isinstance(z,int))[:3]
G=collections.defaultdict(list)
for p in PA: G[group(p)].append(p)
def change(rng):
    c=copy.deepcopy(C0); g=rng.choice(sorted(G,key=str)); p=rng.choice(G[g]); o=c
    for k in p[:-1]: o=o[k]
    k=p[-1]
    if k=='*':
        i=rng.randrange(len(o)); w=rng.choice(['drop','double','swap'])
        if w=='drop': del o[i]
        elif w=='double': o.insert(i,copy.deepcopy(o[i]))
        else: j=rng.randrange(len(o)); o[i],o[j]=o[j],o[i]
        return c,p[:-1]+(w,i)
    v=o[k]
    if isinstance(v,bool) or v is None: o[k]=not v; return c,p+('not',)
    if isinstance(v,int): o[k]=rng.choice([-v,0,v+1,v-1,-v-7,10*v+3,1]); return c,p+(v,o[k])
    try: x=fmpq(*map(int,v.split('/'))) if '/' in v else V1.Q(v)
    except Exception: o[k]=rng.choice(['f','g','D','gr','fR','Dr','gR','e0','r0','1','k-','k+','g-','g+','D-','D+','a-','a+','s']); return c,p+(v,o[k])
    f=rng.choice([-1,0,'1.01','0.99','1.1','0.9','2','0.5','10','0.1','-10','1.0001','0.9999','eps']); y=x+fmpq(rng.choice([-1,1]),rng.choice([10,100,10**4])) if f=='eps' else x*V1.Q(str(f)); o[k]='%d/%d'%(int(y.p),int(y.q)) if p[-2:-1] and 'tr' in p and p[-1]==0 else dec(y); return c,p+(v[:14],str(f))
def dec(y):
    s='-' if y<0 else ''; y=abs(y); z=int((y*10**40+fmpq(1,2)).floor()); t='%d.%040d'%(z//10**40,z%10**40); return s+(t.rstrip('0').rstrip('.') or '0')
def sync(c):
    if BALL:                                               # the box is written twice
        return c
    return c
def r1(c):
    try:
        if not BALL: r=V1.verify(c,fmpq(1)); return r[0]=='ok' and r[1]>0 and r[2]>=0 and 'rR' not in c
        T=tempfile.mkdtemp(); CC.DATA=T; open(T+'/n%d_certs.jsonl'%n,'w').write(json.dumps(c)); open(T+'/n%d_state.json'%n,'w').write('{"root":["0.735","1.35","0.99","2.23"]}')
        with contextlib.redirect_stdout(io.StringIO()): CC.LOG.clear(); CC.main(n)
        os.system('rm -rf '+T); return not any('NOT VERIFIED' in z for z in CC.LOG if 'line' in z) and any("'ball': 1" in z for z in CC.LOG)
    except BaseException: return False
def r2(c):
    try:
        if BALL: V2.ball_record(c); return True
        r=V2.verify(c); return r[0]=='ok' and r[1]>0 and r[2]>=0 and 'rR' not in c
    except BaseException: return False
def r3(c):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            if BALL: ns['ball'](c); return True,''
            a,q,_=OC.check(c); return a>0 and q>=0 and 'rR' not in c,'a,q'
    except OC.Bad as e: return False,str(e)
    except BaseException as e: return False,type(e).__name__+' '+str(e)
FAC=[-1,0,'1.01','0.99','1.1','0.9','2','0.5','10','0.1','-10','1.0001','0.9999','-0.5']
def small():
    """complete list: every scalar of every field with at most 12 scalars (not inside the long lists of multipliers), every change"""
    J=[]
    for g,P in G.items():
        P=[p for p in P if p[-1]!='*']
        if len(P)>12: continue
        for p in P:
            o=C0
            for k in p: o=o[k]
            if isinstance(o,bool) or o is None: J.append((p,not o))
            elif isinstance(o,int): J+=[(p,v) for v in sorted({-o,0,o+1,o-1,-o-7,-10*o-400,10*o+3,1,-1}-{o})]
            else:
                try: x=fmpq(*map(int,o.split('/'))) if '/' in o else V1.Q(o)
                except Exception: continue
                for f in FAC: y=x*V1.Q(str(f)); J.append((p,'%d/%d'%(int(y.p),int(y.q)) if '/' in o else dec(y)))
    return J
def put(p,v):
    c=copy.deepcopy(C0); o=c
    for k in p[:-1]: o=o[k]
    w=o[p[-1]]; o[p[-1]]=v; return c,p+(str(w)[:14],str(v)[:16])
def job(s):
    c,p=put(*SM[s]) if NUM==0 else change(random.Random(SEED*10**6+s)); a,b=r1(c),r2(c); o,w=r3(c) if a or b else (None,''); return p,a,b,o,w
SM=small() if NUM==0 else []
if __name__=='__main__':
    with mp.Pool(PR) as P_: R=P_.map(job,range(NUM or len(SM)),chunksize=2)
    t=collections.Counter((a,b,o) for _,a,b,o,_ in R); print('record',LINE,C0['type'],C0['box'],'changes',NUM or len(SM),'| (checker 1, checker 2, own):',{str(k):v for k,v in t.items()},flush=True)
    if os.environ.get('SHOW'):
        for p,a,b,o,w in R:
            if (a or b) and not any(z in ('p','xm','BE','kap') for z in p): print('   accepted',p,a,b,o)
    for p,a,b,o,w in R:
        if (a or b) and not o: print('   LOOK',p,'checker 1',a,'checker 2',b,'own:',w[:90])
