# Curated by Paata Ivanisvili
# Signs of B and L_r in the ball record (fields ax, lx), n = 57, both programs WITH the patch P1-P5.
import sys, os, json, lzma, copy, tempfile, io, contextlib
c1,c2,D=sys.argv[1:4]; sys.path[:0]=[c1,c2]; os.environ['BP5_DATA']=tmp=tempfile.mkdtemp()
import check_cover as CC, verify2_cov as V2
L=[json.loads(z) for z in lzma.open(D+'/n57_certs.jsonl.xz','rt')]; k0=next(i for i,c in enumerate(L) if c['type']=='ball'); open(tmp+'/n57_state.json','w').write(open(D+'/n57_state.json').read())
def one(c):
    M=list(L); M[k0]=c; open(tmp+'/n57_certs.jsonl','w').write('\n'.join(map(json.dumps,M)))
    try:
        with contextlib.redirect_stdout(io.StringIO()): a='ACCEPTED' if CC.main(57,k0,k0+1) else 'refused'
    except BaseException as e: a='refused (%s)'%type(e).__name__
    try: V2.ball_record(c); b='ACCEPTED'
    except BaseException as e: b='refused (%s: %s)'%(type(e).__name__,str(e)[:50])
    return a,b
def t(name,f): c=copy.deepcopy(L[k0]); f(c['passes'][0]); print('%-86s'%name,*['| %s: %s'%z for z in zip(('checker 1','checker 2'),one(c))],flush=True)
def f(p): p['lx'][1]='-0.5'
t('lx: L_r = -.5 (trivial bound, criterion not proved)',f)
def f(p): p['a']='-0.0045'; p['lx']=['0.80','-0.5',250,2000]
t('weak certificate H_f <= .005 (honest criterion fails), lx: B = .80, L_r = -.5',f)
def f(p): p['a']='-0.5'; p['lx']=['0.6','-0.5',60,2000]
t('useless certificate H_f <= .56, lx: B = .6, L_r = -.5',f)
def f(p): p['lx'][0]='-0.9565'
t('lx: B = -.9565',f)
def f(p): p['ax'][0]='-0.8047'
t('ax: B = -.8047 (then every R is "justified"), same radii',f)
def f(p): p['ax'][0]='-0.8047'; p['rR'][1]='1.2420'
t('ax: B = -.8047, R = 1.2420 < 1/(il B) = 1.2428 (not proved)',f)
