# Curated by Paata Ivanisvili
# Negative tests for the field triv (ball record of n = 57) and for missing input checks.  Every variant is given to both checkers; "expected" = what a correct checker must say.
# usage: PYTHONPATH=<python-flint> python3 neg_triv.py <checker1 folder> <checker2 folder> <folder with n57_certs.jsonl.xz, n57_state.json>
import sys, os, json, lzma, copy, tempfile, io, contextlib
c1,c2,D=sys.argv[1:4]; sys.path[:0]=[c1,c2]
os.environ['BP5_DATA']=tmp=tempfile.mkdtemp(); import check_cover as CC, verify2_cov as V2
L=[json.loads(z) for z in lzma.open(D+'/n57_certs.jsonl.xz','rt')]; k0=next(i for i,c in enumerate(L) if c['type']=='ball'); B0=L[k0]; open(tmp+'/n57_state.json','w').write(open(D+'/n57_state.json').read())
from flint import arb, fmpq
def one(c):
    M=list(L); M[k0]=c; open(tmp+'/n57_certs.jsonl','w').write('\n'.join(map(json.dumps,M)))
    try:
        del CC.LOG[:]
        with contextlib.redirect_stdout(io.StringIO()): a='ACCEPTED' if CC.main(57,k0,k0+1) else 'refused'
        why=' '.join(z for z in CC.LOG if 'FAIL' in z or 'NOT V' in z)[:110]
        if a=='refused' and 'cover False' in ' '.join(CC.LOG): why='cover '+why
    except BaseException as e: a='refused (%s)'%type(e).__name__; why=str(e)[:80]
    try: V2.ball_record(c); b='ACCEPTED'; w2=''
    except V2.Fail as e: b='refused'; w2=str(e)[:80]
    except BaseException as e: b='refused (%s)'%type(e).__name__; w2=str(e)[:60]
    return a,why,b,w2
T=[]
def var(name,exp,f): c=copy.deepcopy(B0); r=f(c); T.append((name,exp,r or c))
P=lambda c: c['passes'][0]
var('original','accept',lambda c: None)
def f(c): del c['triv']
var('triv removed (radii of the first pass without reason)','refuse',f)
def f(c): c['triv']=0
var('triv = 0','refuse',f)
def f(c): P(c)['ax'][0]='0.86'
var('ax: B = .86 instead of .8047','refuse',f)
def f(c): P(c)['ax'][0]='0.82'; P(c)['rR'][1]='1.2197'
var('ax: B = .82, radius R improved accordingly','refuse',f)
def f(c): P(c)['ax'][1]='0.70'; P(c)['rR'][0]='0.70'
var('ax: Lr = .70, radius r improved accordingly','refuse',f)
def f(c): P(c)['rR'][1]='1.2420'
var('rR: R smaller than 1/(il B)','refuse',f)
def f(c): P(c)['rR'][0]='0.6355'
var('rR: r larger than Lr','refuse',f)
def f(c):
    b=['0.9995','1.0005','0.9995','1.0005']; c['box']=b; P(c)['box']=b
var('ten times larger box, same numbers','refuse',f)
def f(c): P(c)['gm']=0
var('variance mode with triv','refuse',f)
def f(c): P(c)['box']=['0.99999','1.00001','0.99999','1.00001']
var('pass proved on a smaller box','refuse',f)
def f(c): P(c)['lx'][0]='0.97'
var('lx: B = .97 instead of .9565','refuse',f)
def f(c): P(c)['a']='-0.00001'
var('a = -1e-5 (better bound than proved)','refuse',f)
def f(c): P(c)['q']='9'
var('q = 9 (ten times better bound)','refuse',f)
def f(c): c['passes']=[]
var('no pass at all','refuse',f)
def f(c): P(c)['ax']=['1.1','0.635',-100,2000]; P(c)['rR']=['0.635','0.9092']
var('moment order kB = -100 with B = 1.1 in ax (false: B < 1 always)','refuse',f)
def f(c): P(c)['lx']=['1.02','0.85',-400,2000]
var('moment order kB = -400 with B = 1.02 in lx','refuse',f)
def f(c): P(c)['lat'][0][2]='1.01'; P(c)['lat'][0][3]='0.000001'
var('latitude xi = 1.01 (no latitude), small weight','refuse',f)
def f(c): P(c)['cap'].append([1,'4.7124','0.001'])
var('cap with b1 = 4.7124 > pi','refuse',f)
print('n=57, ball record, line',k0)
for n_,e,c in T:
    a,w,b,w2=one(c); bad=[z for z,s in (('checker 1',a),('checker 2',b)) if (s=='ACCEPTED')!=(e=='accept')]
    print('%-68s expected %-7s| checker 1: %-24s| checker 2: %-24s%s'%(n_,e,a,b,'   <-- WRONG: '+', '.join(bad) if bad else ''),flush=True)
    if '-v' in sys.argv: print('      ',w,'|',w2)
