# Curated by Paata Ivanisvili
# Negative controls: changed certificates must be rejected, and an incomplete list must leave uncovered intervals.
import sys, os, json, copy, random
sys.argv=[sys.argv[0]]; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import bands as B, verify3 as V3
from fractions import Fraction as Fr
random.seed(5)
X=[json.loads(z) for z in open(os.path.join(H,'n13','bands_n13.txt'))]; S=random.sample([x for x in X if x['band'][0]>1.02],10)
def test(name,f):
    k=0
    for x in S:
        y=copy.deepcopy(x); f(y); k+=not V3.verify_band(y,big=60000)[0]
    print('%-50s rejected %d of %d'%(name,k,len(S)),flush=True)
test('unchanged',lambda y:None)
def f(y): y['band'][3]*=1.1; y['band'][2]*=.95
test('R larger by 10 %, r smaller by 5 %',f)
test('B replaced by -B',lambda y:y.update(B=[[-z for z in r] for r in y['B']]))
test('d replaced by -d',lambda y:y.update(d=[-z for z in y['d']]))
test('terms of Lemma 1 and e replaced by 0',lambda y:y.update(e=[0.]*len(y['e']),w=[0.]*len(y['w'])))
def f(y): y['gam']*=.02; y['th2']=True; y['TH']=1e-9
test('|gamma| replaced by 2 %, theta = 0',f)
It=B.items(13,os.path.join(H,'n13')); e=Fr(1,2000)
for name,cond,c,v in (('nothing',lambda t:False,Fr('1.005'),Fr(1)),('the corner and the strip',lambda t:t[0]=='near',Fr('1.005'),Fr(1)),('nothing',lambda t:False,Fr('1.2'),Fr('1.15')),('the bands that contain c = 1.2',lambda t:t[0]=='band' and t[1]<=Fr('1.2')<=t[2],Fr('1.2'),Fr('1.15'))):
    J=[t for t in It if not cond(t)]; G=B.gaps(13,J,c,c+e,v,v+e,Fr('6.95')); print('removed %-32s (%d items): uncovered o at c = %.3f, v0 = %.3f: %s'%(name,len(It)-len(J),c,v,[(round(float(a),4),round(float(b),4)) for a,b in G]),flush=True)
B.MOMENT=False; G=B.gaps(13,It,Fr('1.2'),Fr('1.2')+e,Fr('1.03'),Fr('1.03')+e,Fr('6.95')); print('without (2.1): uncovered o at c = 1.200, v0 = 1.030:',[(round(float(a),4),round(float(b),4)) for a,b in G])
