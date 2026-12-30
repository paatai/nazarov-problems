# Curated by Paata Ivanisvili
# A ball record that is NOT proved but accepted by checker 1: the certificate gives only <f log f> <= .005/iota (a = -.0045), which is too weak for the local criterion with honest moment orders kB, kL >= 1;
# with kB = -400 the "axis bound" c/R > 1.02 (false even for the ball) is accepted and the local criterion passes.
import sys, os, json, lzma, copy, tempfile, io, contextlib
c1,c2,D=sys.argv[1:4]; sys.path[:0]=[c1,c2]; os.environ['BP5_DATA']=tmp=tempfile.mkdtemp()
import check_cover as CC, verify2_cov as V2, local as LC, rig
from rig import Q; from flint import arb, fmpq
L=[json.loads(z) for z in lzma.open(D+'/n57_certs.jsonl.xz','rt')]; k0=next(i for i,c in enumerate(L) if c['type']=='ball'); c=copy.deepcopy(L[k0]); p=c['passes'][0]; n=57; m=56
p['a']='-0.0045'; L_,H,u,v=[Q(z) for z in c['box']]; il=1/(H*v); H0=-Q(p['a'])/Q(p['q'])/il; cm=rig.rup(arb(1/il)**fmpq(n,m)); print('entropy bound of the weak certificate: %.5f'%float(arb(H0)))
best=9
for kB in LC.KSET:                                   # honest orders: all pairs (kB,kL) and Lr on a grid
    em,_=LC.eps_entropy(n,H0,kB); w=(1-em)*(arb(2*kB-1)/(n+2*kB-2)).sqrt()
    if not w>arb(fmpq(1,2)): continue
    B=rig.rdown(w,10**4)-fmpq(1,10**4)
    for q in range(995,300,-5):
        if any(LC.axes_entropy(n,H0,B,fmpq(q,1000),kB,kL) for kL in LC.KSET):
            i={}; ok=LC.local_ok_entropy(n,H0,cm,B,fmpq(q,1000),kB,next(kL for kL in LC.KSET if LC.axes_entropy(n,H0,B,fmpq(q,1000),kB,kL)),i); best=min(best,i.get('ratio',9)); break
print('best honest local ratio (must be < 1): %.3f'%best)
found=None
for q in range(995,300,-5):
    for kL in LC.KSET:
        i={}
        if LC.axes_entropy(n,H0,Q('1.02'),fmpq(q,1000),-400,kL) and LC.local_ok_entropy(n,H0,cm,Q('1.02'),fmpq(q,1000),-400,kL,i): found=(q,kL,i['ratio']); break
    if found: break

if not found: print('kB=-400: no pair (Lr,kL) is accepted by checker 1: the hole is closed'); sys.exit(0)
print('with kB=-400, B=1.02: Lr=%s/1000, kL=%s, "ratio" %.3f'%found); p['lx']=['1.02',str(found[0]/1000),-400,found[1]]
M=list(L); M[k0]=c; open(tmp+'/n57_certs.jsonl','w').write('\n'.join(map(json.dumps,M))); open(tmp+'/n57_state.json','w').write(open(D+'/n57_state.json').read())
with contextlib.redirect_stdout(io.StringIO()): r=CC.main(57,k0,k0+1)
print('checker 1:','ACCEPTED' if r else 'refused')
try: V2.ball_record(c); print('checker 2: ACCEPTED')
except Exception as e: print('checker 2: refused (%s: %s)'%(type(e).__name__,e))
