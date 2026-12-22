# For the record: the 14 certificates of constructor_A.md (numbers beta(u,v)) are converted to monomial forms and verified with the program of the blind reconstruction, code_blind_A/verify.py (exact rational arithmetic).
# The criterion there (Sections 2 and 7 of blind_reconstruction_A.md) was derived independently of constructor_A.md.  usage: aud8_convert.py [s,d ...]
import json, sys, os, time, tempfile
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path.insert(0,HERE+'/../code_blind_A'); import verify as V; TMP=tempfile.mkdtemp()
C=json.load(open(HERE+'/../code_A/certificates_fd.json'))
def forms(s,beta):
    H=(s+1)//2; L={}; B={}
    def add(D,k,v): D[k]=D.get(k,F(0))+v
    for (u,v),b in beta.items(): add(L,(u-H,v-H,1-u-v),b); add(L,(v-H,u-H,1-u-v),-b)
    for (a,b,c),k in L.items(): add(B,(a,b,c),k*(a-b)); add(B,(a+1,b,c-1),k*c); add(B,(a,b+1,c-1),-k*c)
    B={k:v for k,v in B.items() if v!=0}; out={}
    for (a,b,c),k in B.items():
        assert B[(b,a,c)]==k
        if a<=b: out[(a,b,c)]=(2*k if a<b else k)/(2*(s-1))
    return out
want=set(sys.argv[1:])
for r in C:
    s,d=int(r['s']),int(r['d'])
    if want and f'{s},{d}' not in want: continue
    it=r['beta'].items() if isinstance(r['beta'],dict) else [((b[0],b[1]),b[2]) for b in r['beta']]
    beta={(tuple(map(int,k.split(','))) if isinstance(k,str) else tuple(k)):F(v) for k,v in it}
    f=forms(s,beta); lo=min(min(k) for k in f); up=max(max(k) for k in f); t0=time.time()
    for l0 in (8,16,24,32,48,64):
        fn=f'{TMP}/c_{s}_{d}.json'; json.dump(dict(s=s,lo=lo,up=up,d=d,l0=l0,forms=[list(k) for k in f],c=[str(v) for v in f.values()]),open(fn,'w'))
        try: print(f'({s},{d}): '+V.verify(fn)+f'  [{time.time()-t0:.0f}s]',flush=True); break
        except AssertionError as e: print(f'   ({s},{d}) l0={l0}: {e}',flush=True)
