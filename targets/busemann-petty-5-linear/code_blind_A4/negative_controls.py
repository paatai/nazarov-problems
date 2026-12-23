# Curated by Paata Ivanisvili
# Negative controls: changed certificates must be rejected, and an incomplete list must leave uncovered cells.
#   python3 negative_controls.py      (from code_blind_A4)
import sys, os, json, copy, random
sys.argv=[sys.argv[0]]; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','code_blind_A3'))
import bands as B, verify3 as V3
from fractions import Fraction as Fr
random.seed(5)
X=[json.loads(z) for z in open(os.path.join(H,'n12','bands_n12.txt'))]; Y=[x for x in X if x['band'][0]>1.02]; S=random.sample(Y,12); res={}
def test(name,f):
    k=0
    for x in S:
        y=copy.deepcopy(x); f(y); k+=not V3.verify_band(y,depth=1,big=60000)[0]
    res[name]=k; print('%-50s rejected %d of %d'%(name,k,len(S)),flush=True)
test('unchanged',lambda y:None)
def f(y): y['band'][3]*=1.1; y['band'][2]*=.95
test('R larger by 10 %, r smaller by 5 %',f)
def f(y): y['gam']=-y['gam']*.02
test('|gamma| replaced by 2 % (sign kept)',lambda y:y.update(gam=y['gam']*.02,th2=False))
test('B replaced by -B',lambda y:y.update(B=[[-z for z in r] for r in y['B']]))
test('m0 larger by 0.05',lambda y:y.update(m0=y['m0']+.05))
test('d replaced by -d',lambda y:y.update(d=[-z for z in y['d']]))
It=B.items(12,os.path.join(H,'n12')); e=Fr(1,2000)
for name,cond,c,v in (('nothing',lambda t:False,Fr('1.005'),Fr(1)),('the corner and the strip',lambda t:t[0]=='near',Fr('1.005'),Fr(1)),('nothing',lambda t:False,Fr('1.2'),Fr('1.2')),('the bands that contain c = 1.2',lambda t:t[0]=='band' and t[1]<=Fr('1.2')<=t[2],Fr('1.2'),Fr('1.2'))):
    J=[t for t in It if not cond(t)]; G=B.gaps(12,J,c,c+e,v,v+e,Fr('6.6')); print('removed %-32s (%d items): uncovered o at c = %.3f, v0 = %.3f: %s'%(name,len(It)-len(J),c,v,[(round(float(a),4),round(float(b),4)) for a,b in G]),flush=True)
